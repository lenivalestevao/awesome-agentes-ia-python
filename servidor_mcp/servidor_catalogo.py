#!/usr/bin/env python3
"""Servidor MCP (Model Context Protocol) do catálogo, em Python puro.

Fala JSON-RPC 2.0 por stdin/stdout (transporte "stdio") e expõe as ferramentas do
miniagente como ferramentas MCP, para qualquer cliente: Claude Code, Claude Desktop etc.

Registrar no Claude Code:
    claude mcp add catalogo-agentes -- python /caminho/servidor_mcp/servidor_catalogo.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from miniagente.ferramentas_padrao import criar  # noqa: E402
from miniagente.nucleo import Chamada  # noqa: E402

VERSAO_PROTOCOLO = "2025-06-18"
INFO = {"name": "catalogo-agentes", "version": "1.0.0"}
FERRAMENTAS = criar()


def _erro(id_: Any, codigo: int, mensagem: str) -> dict:
    return {"jsonrpc": "2.0", "id": id_, "error": {"code": codigo, "message": mensagem}}


def _ok(id_: Any, resultado: dict) -> dict:
    return {"jsonrpc": "2.0", "id": id_, "result": resultado}


def listar_ferramentas() -> list[dict]:
    return [{"name": e["name"], "description": e["description"], "inputSchema": e["parameters"]}
            for e in FERRAMENTAS.esquemas()]


def tratar(msg: dict) -> dict | None:
    """Trata uma mensagem JSON-RPC. Notificações (sem id) não têm resposta."""
    metodo, id_ = msg.get("method"), msg.get("id")
    if id_ is None:
        return None  # ex.: notifications/initialized
    if metodo == "initialize":
        return _ok(id_, {"protocolVersion": VERSAO_PROTOCOLO, "capabilities": {"tools": {}},
                         "serverInfo": INFO})
    if metodo == "ping":
        return _ok(id_, {})
    if metodo == "tools/list":
        return _ok(id_, {"tools": listar_ferramentas()})
    if metodo == "tools/call":
        params = msg.get("params", {})
        nome = params.get("name", "")
        if nome not in FERRAMENTAS.nomes():
            return _erro(id_, -32602, f"ferramenta desconhecida: {nome}")
        texto = FERRAMENTAS.executar(Chamada(str(id_), nome, params.get("arguments", {})))
        return _ok(id_, {"content": [{"type": "text", "text": texto}], "isError": texto.startswith("erro:")})
    return _erro(id_, -32601, f"método não suportado: {metodo}")


def main() -> int:
    for linha in sys.stdin:
        linha = linha.strip()
        if not linha:
            continue
        try:
            msg = json.loads(linha)
        except json.JSONDecodeError:
            resposta = _erro(None, -32700, "JSON inválido")
        else:
            resposta = tratar(msg) if isinstance(msg, dict) else _erro(None, -32600, "requisição inválida")
        if resposta is not None:
            sys.stdout.write(json.dumps(resposta, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
