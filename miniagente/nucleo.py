"""Núcleo: registro de ferramentas, mensagens e o laço do agente."""
from __future__ import annotations

import inspect
import json
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Protocol

TIPOS_JSON = {str: "string", int: "integer", float: "number", bool: "boolean"}


@dataclass
class Chamada:
    """Pedido do modelo para executar uma ferramenta."""

    id: str
    nome: str
    argumentos: dict[str, Any]


@dataclass
class Resposta:
    """O que o modelo devolve: texto final, chamadas de ferramenta, ou os dois."""

    texto: str | None = None
    chamadas: list[Chamada] = field(default_factory=list)


class Provedor(Protocol):
    def decidir(self, mensagens: list[dict], ferramentas: "Ferramentas") -> Resposta: ...


class Ferramentas:
    """Registro de ferramentas. O esquema JSON sai das anotações de tipo da função."""

    def __init__(self) -> None:
        self._funcoes: dict[str, Callable[..., str]] = {}

    def registrar(self, funcao: Callable[..., Any]) -> Callable[..., Any]:
        """Use como decorador: @ferramentas.registrar"""
        self._funcoes[funcao.__name__] = funcao
        return funcao

    def nomes(self) -> list[str]:
        return sorted(self._funcoes)

    def esquemas(self) -> list[dict]:
        """Descrição das ferramentas no formato comum aos provedores."""
        saida = []
        for nome, funcao in sorted(self._funcoes.items()):
            props, obrigatorios = {}, []
            for pnome, p in inspect.signature(funcao).parameters.items():
                tipo = TIPOS_JSON.get(p.annotation, "string")
                props[pnome] = {"type": tipo}
                if p.default is inspect.Parameter.empty:
                    obrigatorios.append(pnome)
            doc = (inspect.getdoc(funcao) or nome).splitlines()[0]
            saida.append({
                "name": nome,
                "description": doc,
                "parameters": {"type": "object", "properties": props, "required": obrigatorios},
            })
        return saida

    def executar(self, chamada: Chamada) -> str:
        funcao = self._funcoes.get(chamada.nome)
        if funcao is None:
            return f"erro: ferramenta desconhecida '{chamada.nome}'"
        try:
            return str(funcao(**chamada.argumentos))
        except TypeError as erro:
            return f"erro: argumentos inválidos ({erro})"
        except Exception as erro:  # a ferramenta não pode derrubar o agente
            return f"erro: {type(erro).__name__}: {erro}"


@dataclass
class Evento:
    """Um passo do rastreamento: o que o agente fez e quanto demorou."""

    tipo: str  # "ferramenta" ou "resposta"
    detalhe: str
    segundos: float


class Agente:
    """Laço clássico: o modelo decide, as ferramentas executam, o resultado volta."""

    def __init__(self, provedor: Provedor, ferramentas: Ferramentas, limite_passos: int = 8,
                 ao_evento: Callable[[Evento], None] | None = None) -> None:
        self.provedor = provedor
        self.ferramentas = ferramentas
        self.limite_passos = limite_passos
        self.ao_evento = ao_evento or (lambda _e: None)
        self.mensagens: list[dict] = []
        self.eventos: list[Evento] = []

    def _registrar(self, evento: Evento) -> None:
        self.eventos.append(evento)
        self.ao_evento(evento)

    def perguntar(self, pergunta: str) -> str:
        """Responde mantendo a conversa: perguntas seguintes enxergam as anteriores."""
        self.mensagens.append({"papel": "usuario", "conteudo": pergunta})
        for _ in range(self.limite_passos):
            inicio = time.perf_counter()
            resposta = self.provedor.decidir(self.mensagens, self.ferramentas)
            self.mensagens.append({"papel": "assistente", "conteudo": resposta.texto or "",
                                   "chamadas": resposta.chamadas})
            if not resposta.chamadas:
                texto = resposta.texto or ""
                self._registrar(Evento("resposta", texto, time.perf_counter() - inicio))
                return texto
            for chamada in resposta.chamadas:
                t0 = time.perf_counter()
                resultado = self.ferramentas.executar(chamada)
                args = json.dumps(chamada.argumentos, ensure_ascii=False)
                self._registrar(Evento("ferramenta", f"{chamada.nome}({args}) -> {resultado[:120]}",
                                       time.perf_counter() - t0))
                self.mensagens.append({"papel": "ferramenta", "id": chamada.id,
                                       "nome": chamada.nome, "conteudo": resultado})
        return "Limite de passos atingido."
