#!/usr/bin/env python3
"""Confere se todos os repositórios do catálogo ainda existem no GitHub.

Usa só a biblioteca padrão. Para evitar limite de requisições, defina GITHUB_TOKEN.
Códigos de saída: 0 = tudo certo, 1 = algum repositório sumiu ou foi arquivado sem aviso.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

from gerar_readme import carregar


def consultar(repo: str) -> dict | None:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "verificar-links"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def main() -> int:
    erros = 0
    for cat in carregar()["categorias"]:
        for item in cat["itens"]:
            info = consultar(item["repo"])
            if info is None:
                print(f"SUMIU      {item['repo']}")
                erros += 1
            elif info["archived"] and not item.get("arquivado"):
                print(f"ARQUIVADO  {item['repo']} (marque \"arquivado\": true)")
                erros += 1
            elif info["full_name"].lower() != item["repo"].lower():
                print(f"RENOMEADO  {item['repo']} -> {info['full_name']}")
                erros += 1
            else:
                print(f"ok         {item['repo']}")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
