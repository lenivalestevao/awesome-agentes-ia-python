#!/usr/bin/env python3
"""Gera a seção de catálogo do README a partir de catalogo/catalogo.json.

Uso:
    python scripts/gerar_readme.py            # reescreve o README.md
    python scripts/gerar_readme.py --check    # falha se o README estiver desatualizado
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CATALOGO = RAIZ / "catalogo" / "catalogo.json"
README = RAIZ / "README.md"
INICIO = "<!-- CATALOGO:INICIO -->"
FIM = "<!-- CATALOGO:FIM -->"


def carregar(caminho: Path = CATALOGO) -> dict:
    with caminho.open(encoding="utf-8") as f:
        return json.load(f)


def validar(dados: dict) -> list[str]:
    """Devolve a lista de problemas encontrados no catálogo."""
    problemas: list[str] = []
    vistos: set[str] = set()
    ids: set[str] = set()
    for cat in dados.get("categorias", []):
        if cat.get("id") in ids:
            problemas.append(f"categoria repetida: {cat.get('id')}")
        ids.add(cat.get("id"))
        for item in cat.get("itens", []):
            repo = item.get("repo", "")
            if repo.count("/") != 1 or " " in repo:
                problemas.append(f"repositório inválido: {repo!r}")
            if repo.lower() in vistos:
                problemas.append(f"repositório repetido: {repo}")
            vistos.add(repo.lower())
            if not item.get("descricao", "").strip():
                problemas.append(f"sem descrição: {repo}")
    return problemas


def total_itens(dados: dict) -> int:
    return sum(len(c["itens"]) for c in dados["categorias"])


def renderizar(dados: dict) -> str:
    linhas: list[str] = []
    for cat in dados["categorias"]:
        linhas.append(f"### {cat['titulo']}")
        linhas.append("")
        linhas.append(cat["intro"])
        linhas.append("")
        for item in cat["itens"]:
            repo = item["repo"]
            nota = " *(arquivado)*" if item.get("arquivado") else ""
            linhas.append(f"- [{repo}](https://github.com/{repo}){nota}: {item['descricao']}")
        linhas.append("")
    return "\n".join(linhas).rstrip() + "\n"


def aplicar(readme: str, bloco: str, total: int) -> str:
    if INICIO not in readme or FIM not in readme:
        raise SystemExit("README sem os marcadores do catálogo")
    antes, resto = readme.split(INICIO, 1)
    _, depois = resto.split(FIM, 1)
    novo = f"{INICIO}\n\n{bloco}\n{FIM}"
    texto = antes + novo + depois
    return re.sub(r"<!-- TOTAL -->\d*<!-- /TOTAL -->", f"<!-- TOTAL -->{total}<!-- /TOTAL -->", texto)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    dados = carregar()
    problemas = validar(dados)
    if problemas:
        print("\n".join(problemas), file=sys.stderr)
        return 1

    atual = README.read_text(encoding="utf-8")
    novo = aplicar(atual, renderizar(dados), total_itens(dados))
    if args.check:
        if novo != atual:
            print("README desatualizado: rode python scripts/gerar_readme.py", file=sys.stderr)
            return 1
        print("README em dia")
        return 0
    README.write_text(novo, encoding="utf-8")
    print(f"README atualizado com {total_itens(dados)} projetos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
