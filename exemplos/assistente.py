#!/usr/bin/env python3
"""Assistente do catálogo: pergunte sobre os projetos, faça contas, leia arquivos.

    python exemplos/assistente.py "quais projetos de MCP existem? e quanto é 12 * (3 + 4)?"
    python exemplos/assistente.py                      # modo conversa (digite 'sair' para encerrar)
    python exemplos/assistente.py --provedor claude    # usa a API da Anthropic (ANTHROPIC_API_KEY)
    python exemplos/assistente.py --provedor ollama    # usa um modelo local no Ollama
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from miniagente import Agente  # noqa: E402
from miniagente.ferramentas_padrao import criar as criar_ferramentas  # noqa: E402
from miniagente.provedores import criar as criar_provedor  # noqa: E402


def mostrar(evento) -> None:
    marca = "🔧" if evento.tipo == "ferramenta" else "💬"
    print(f"  {marca} {evento.detalhe.splitlines()[0] if evento.detalhe else ''} ({evento.segundos:.2f}s)",
          file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pergunta", nargs="*", help="pergunta única; sem ela, abre o modo conversa")
    ap.add_argument("--provedor", default="simulado", choices=["simulado", "claude", "ollama"])
    ap.add_argument("--quieto", action="store_true", help="não mostra os passos das ferramentas")
    args = ap.parse_args(argv)

    agente = Agente(criar_provedor(args.provedor), criar_ferramentas(),
                    ao_evento=None if args.quieto else mostrar)
    if args.pergunta:
        print(agente.perguntar(" ".join(args.pergunta)))
        return 0
    print(f"Assistente do catálogo ({args.provedor}). Ferramentas: {', '.join(agente.ferramentas.nomes())}")
    while True:
        try:
            pergunta = input("você> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if pergunta.lower() in {"sair", "exit", "quit"}:
            return 0
        if pergunta:
            print(agente.perguntar(pergunta))


if __name__ == "__main__":
    raise SystemExit(main())
