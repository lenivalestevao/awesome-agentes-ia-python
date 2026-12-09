#!/usr/bin/env python3
"""Agente mínimo com laço de ferramentas, sem dependências e sem chave de API.

Mostra a ideia central de todo agente: o modelo decide, uma ferramenta executa,
o resultado volta para o modelo, até haver uma resposta final.
O "modelo" aqui é um simulador (ModeloSimulado), para você rodar offline e
trocar depois por uma chamada real (Claude, OpenAI, Ollama...).

    python exemplos/agente_minimo.py "quanto é 12 * (3 + 4)?"
"""
from __future__ import annotations

import ast
import operator
import re
import sys
from dataclasses import dataclass, field
from typing import Callable

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def calcular(expressao: str) -> str:
    """Calculadora segura: aceita só números e operadores aritméticos."""

    def avaliar(no: ast.AST) -> float:
        if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
            return no.value
        if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES:
            return OPERADORES[type(no.op)](avaliar(no.left), avaliar(no.right))
        if isinstance(no, ast.UnaryOp) and type(no.op) in OPERADORES:
            return OPERADORES[type(no.op)](avaliar(no.operand))
        raise ValueError("expressão não permitida")

    try:
        valor = avaliar(ast.parse(expressao, mode="eval").body)
    except (SyntaxError, ValueError, ZeroDivisionError) as erro:
        return f"erro: {erro}"
    return str(int(valor)) if float(valor).is_integer() else str(round(valor, 6))


@dataclass
class Passo:
    """Decisão do modelo: chamar uma ferramenta ou responder."""

    ferramenta: str | None = None
    argumento: str = ""
    resposta: str | None = None


class ModeloSimulado:
    """Imita um modelo: pede a calculadora quando vê uma conta, e depois responde."""

    def decidir(self, mensagens: list[dict]) -> Passo:
        ultima = mensagens[-1]
        if ultima["papel"] == "ferramenta":
            return Passo(resposta=f"O resultado é {ultima['conteudo']}.")
        conta = re.findall(r"[\d\s+\-*/().^]+", ultima["conteudo"])
        expressao = max(conta, key=len).strip().replace("^", "**") if conta else ""
        if re.search(r"\d", expressao):
            return Passo(ferramenta="calcular", argumento=expressao)
        return Passo(resposta="Não encontrei nenhuma conta para fazer.")


@dataclass
class Agente:
    modelo: ModeloSimulado
    ferramentas: dict[str, Callable[[str], str]]
    limite_passos: int = 5
    historico: list[dict] = field(default_factory=list)

    def executar(self, pergunta: str) -> str:
        self.historico = [{"papel": "usuario", "conteudo": pergunta}]
        for _ in range(self.limite_passos):
            passo = self.modelo.decidir(self.historico)
            if passo.resposta is not None:
                return passo.resposta
            funcao = self.ferramentas.get(passo.ferramenta or "")
            if funcao is None:
                return f"Ferramenta desconhecida: {passo.ferramenta}"
            resultado = funcao(passo.argumento)
            self.historico.append({"papel": "ferramenta", "conteudo": resultado})
        return "Limite de passos atingido."


def main(argv: list[str]) -> int:
    pergunta = " ".join(argv) or "quanto é 12 * (3 + 4)?"
    agente = Agente(ModeloSimulado(), {"calcular": calcular})
    print(agente.executar(pergunta))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
