"""Provedores de modelo: Simulado (offline), Claude (API da Anthropic) e Ollama (local).

Todos usam só a biblioteca padrão (urllib). O Simulado serve para testar e aprender
sem rede; os outros dois conversam com modelos de verdade.
"""
from __future__ import annotations

import json
import os
import re
import urllib.request
from typing import Any

from .nucleo import Chamada, Ferramentas, Resposta

PALAVRAS_BUSCA = ("mcp", "rag", "memória", "memoria", "framework", "curso", "claude", "ollama",
                  "observabilidade", "navegador", "modelo", "agente", "skill", "lista")


class Simulado:
    """Modelo de mentira, mas com planejamento: escolhe várias ferramentas em sequência."""

    def __init__(self) -> None:
        self._fila: list[Chamada] = []
        self._n = 0

    def _novo(self, nome: str, **args: Any) -> Chamada:
        self._n += 1
        return Chamada(f"sim_{self._n}", nome, args)

    def _planejar(self, pergunta: str) -> list[Chamada]:
        plano: list[Chamada] = []
        contas = [c.rstrip(" .") for c in re.findall(r"\(*\d[\d\s+\-*/().^]*", pergunta)]
        if contas and re.search(r"[+\-*/^]", max(contas, key=len)):
            plano.append(self._novo("calcular", expressao=max(contas, key=len).strip().replace("^", "**")))
        if re.search(r"\b(hora|horas|data|hoje)\b", pergunta.lower()):
            plano.append(self._novo("agora"))
        for palavra in PALAVRAS_BUSCA:
            if palavra in pergunta.lower():
                plano.append(self._novo("buscar_catalogo", termo=palavra))
                break
        arquivo = re.search(r"([\w./-]+\.(?:md|py|json|yml))", pergunta)
        if arquivo:
            plano.append(self._novo("ler_arquivo", caminho=arquivo.group(1)))
        return plano

    def decidir(self, mensagens: list[dict], ferramentas: Ferramentas) -> Resposta:
        ultima = mensagens[-1]
        if ultima["papel"] == "usuario":
            self._fila = self._planejar(ultima["conteudo"])
        if self._fila:
            return Resposta(chamadas=[self._fila.pop(0)])
        observacoes = []
        for m in reversed(mensagens):
            if m["papel"] == "usuario":
                break
            if m["papel"] == "ferramenta":
                observacoes.append(m)
        if not observacoes:
            return Resposta(texto="Não sei responder a isso com as ferramentas que tenho. "
                                  f"Posso usar: {', '.join(ferramentas.nomes())}.")
        partes = [f"[{m['nome']}] {m['conteudo']}" for m in reversed(observacoes)]
        return Resposta(texto="Resultado:\n" + "\n".join(partes))


def _post(url: str, corpo: dict, cabecalhos: dict[str, str], tempo: int = 120) -> dict:
    req = urllib.request.Request(url, data=json.dumps(corpo).encode("utf-8"),
                                 headers={"Content-Type": "application/json", **cabecalhos})
    with urllib.request.urlopen(req, timeout=tempo) as r:
        return json.load(r)


class Claude:
    """API de mensagens da Anthropic com uso de ferramentas. Exige ANTHROPIC_API_KEY."""

    URL = "https://api.anthropic.com/v1/messages"

    def __init__(self, modelo: str | None = None, chave: str | None = None) -> None:
        self.modelo = modelo or os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5")
        self.chave = chave or os.environ.get("ANTHROPIC_API_KEY", "")
        if not self.chave:
            raise SystemExit("Defina ANTHROPIC_API_KEY para usar o provedor Claude.")

    @staticmethod
    def converter(mensagens: list[dict]) -> list[dict]:
        saida: list[dict] = []
        for m in mensagens:
            if m["papel"] == "usuario":
                saida.append({"role": "user", "content": m["conteudo"]})
            elif m["papel"] == "assistente":
                blocos: list[dict] = []
                if m["conteudo"]:
                    blocos.append({"type": "text", "text": m["conteudo"]})
                for c in m.get("chamadas", []):
                    blocos.append({"type": "tool_use", "id": c.id, "name": c.nome, "input": c.argumentos})
                saida.append({"role": "assistant", "content": blocos})
            else:  # resultados de ferramenta voltam como mensagem do usuário
                bloco = {"type": "tool_result", "tool_use_id": m["id"], "content": m["conteudo"]}
                if saida and saida[-1]["role"] == "user" and isinstance(saida[-1]["content"], list):
                    saida[-1]["content"].append(bloco)
                else:
                    saida.append({"role": "user", "content": [bloco]})
        return saida

    def decidir(self, mensagens: list[dict], ferramentas: Ferramentas) -> Resposta:
        corpo = {
            "model": self.modelo,
            "max_tokens": 1024,
            "system": "Você é um assistente que responde em português e usa as ferramentas quando ajudam.",
            "tools": [{"name": e["name"], "description": e["description"], "input_schema": e["parameters"]}
                      for e in ferramentas.esquemas()],
            "messages": self.converter(mensagens),
        }
        dados = _post(self.URL, corpo, {"x-api-key": self.chave, "anthropic-version": "2023-06-01"})
        texto, chamadas = [], []
        for bloco in dados.get("content", []):
            if bloco["type"] == "text":
                texto.append(bloco["text"])
            elif bloco["type"] == "tool_use":
                chamadas.append(Chamada(bloco["id"], bloco["name"], bloco["input"]))
        return Resposta(texto="".join(texto) or None, chamadas=chamadas)


class Ollama:
    """Modelo local via Ollama (http://localhost:11434). Use um modelo com suporte a ferramentas."""

    def __init__(self, modelo: str | None = None, url: str | None = None) -> None:
        self.modelo = modelo or os.environ.get("OLLAMA_MODEL", "llama3.1")
        self.url = (url or os.environ.get("OLLAMA_URL", "http://localhost:11434")) + "/api/chat"

    @staticmethod
    def converter(mensagens: list[dict]) -> list[dict]:
        saida = []
        for m in mensagens:
            if m["papel"] == "usuario":
                saida.append({"role": "user", "content": m["conteudo"]})
            elif m["papel"] == "assistente":
                item: dict = {"role": "assistant", "content": m["conteudo"]}
                if m.get("chamadas"):
                    item["tool_calls"] = [{"function": {"name": c.nome, "arguments": c.argumentos}}
                                          for c in m["chamadas"]]
                saida.append(item)
            else:
                saida.append({"role": "tool", "content": m["conteudo"], "tool_name": m["nome"]})
        return saida

    def decidir(self, mensagens: list[dict], ferramentas: Ferramentas) -> Resposta:
        corpo = {
            "model": self.modelo,
            "stream": False,
            "tools": [{"type": "function", "function": e} for e in ferramentas.esquemas()],
            "messages": self.converter(mensagens),
        }
        msg = _post(self.url, corpo, {}).get("message", {})
        chamadas = [Chamada(f"ollama_{i}", c["function"]["name"], c["function"].get("arguments", {}))
                    for i, c in enumerate(msg.get("tool_calls", []))]
        return Resposta(texto=msg.get("content") or None, chamadas=chamadas)


def criar(nome: str):
    """Fábrica usada pela linha de comando."""
    nome = nome.lower()
    if nome == "simulado":
        return Simulado()
    if nome == "claude":
        return Claude()
    if nome == "ollama":
        return Ollama()
    raise SystemExit(f"provedor desconhecido: {nome} (use simulado, claude ou ollama)")
