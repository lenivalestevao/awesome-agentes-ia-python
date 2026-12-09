"""Ferramentas prontas: calculadora, relógio, busca no catálogo e leitura segura de arquivos."""
from __future__ import annotations

import ast
import json
import operator
from datetime import datetime
from pathlib import Path

from .nucleo import Ferramentas

RAIZ = Path(__file__).resolve().parent.parent
OPERADORES = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
              ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg}
LIMITE_ARQUIVO = 6000


def _avaliar(no: ast.AST) -> float:
    if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
        return no.value
    if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES:
        return OPERADORES[type(no.op)](_avaliar(no.left), _avaliar(no.right))
    if isinstance(no, ast.UnaryOp) and type(no.op) in OPERADORES:
        return OPERADORES[type(no.op)](_avaliar(no.operand))
    raise ValueError("expressão não permitida")


def criar(raiz: Path = RAIZ) -> Ferramentas:
    """Monta o conjunto padrão. A leitura de arquivos fica presa a `raiz`."""
    f = Ferramentas()

    @f.registrar
    def calcular(expressao: str) -> str:
        """Calcula uma expressão aritmética (+ - * / **) sem executar código."""
        try:
            valor = _avaliar(ast.parse(expressao, mode="eval").body)
        except (SyntaxError, ValueError, ZeroDivisionError) as erro:
            return f"erro: {erro}"
        return str(int(valor)) if float(valor).is_integer() else str(round(valor, 6))

    @f.registrar
    def agora() -> str:
        """Devolve a data e a hora locais."""
        return datetime.now().strftime("%d/%m/%Y %H:%M")

    @f.registrar
    def buscar_catalogo(termo: str) -> str:
        """Busca projetos no catálogo por palavra (nome, descrição ou categoria)."""
        dados = json.loads((raiz / "catalogo" / "catalogo.json").read_text(encoding="utf-8"))
        alvo = termo.lower().strip()
        achados = []
        for cat in dados["categorias"]:
            for item in cat["itens"]:
                texto = f"{item['repo']} {item['descricao']} {cat['titulo']}".lower()
                if alvo and alvo in texto:
                    achados.append(f"{item['repo']} [{cat['titulo']}]: {item['descricao']}")
        if not achados:
            return "nenhum projeto encontrado"
        return "\n".join(achados[:8]) + (f"\n(+{len(achados) - 8} resultados)" if len(achados) > 8 else "")

    @f.registrar
    def ler_arquivo(caminho: str) -> str:
        """Lê um arquivo de texto do repositório (somente dentro da pasta do projeto)."""
        alvo = (raiz / caminho).resolve()
        if raiz.resolve() not in alvo.parents:
            return "erro: caminho fora do projeto"
        if not alvo.is_file():
            return "erro: arquivo não encontrado"
        return alvo.read_text(encoding="utf-8", errors="replace")[:LIMITE_ARQUIVO]

    return f
