import json
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SERVIDOR = RAIZ / "servidor_mcp" / "servidor_catalogo.py"


def conversar(*mensagens: dict) -> list[dict]:
    entrada = "\n".join(json.dumps(m) for m in mensagens) + "\n"
    r = subprocess.run([sys.executable, str(SERVIDOR)], input=entrada, capture_output=True,
                       text=True, timeout=30, check=True)
    return [json.loads(linha) for linha in r.stdout.splitlines()]


class TestServidorMCP(unittest.TestCase):
    def test_handshake_e_lista(self):
        saida = conversar(
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        )
        self.assertEqual(len(saida), 2)  # a notificação não gera resposta
        self.assertEqual(saida[0]["result"]["serverInfo"]["name"], "catalogo-agentes")
        nomes = {t["name"] for t in saida[1]["result"]["tools"]}
        self.assertIn("buscar_catalogo", nomes)
        self.assertIn("inputSchema", saida[1]["result"]["tools"][0])

    def test_chamada_de_ferramenta(self):
        saida = conversar({"jsonrpc": "2.0", "id": 7, "method": "tools/call",
                           "params": {"name": "calcular", "arguments": {"expressao": "6 * 7"}}})
        self.assertEqual(saida[0]["result"]["content"][0]["text"], "42")
        self.assertFalse(saida[0]["result"]["isError"])

    def test_erros(self):
        saida = conversar(
            {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "nada"}},
            {"jsonrpc": "2.0", "id": 2, "method": "xyz"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
             "params": {"name": "calcular", "arguments": {"expressao": "1/0"}}},
        )
        self.assertEqual(saida[0]["error"]["code"], -32602)
        self.assertEqual(saida[1]["error"]["code"], -32601)
        self.assertTrue(saida[2]["result"]["isError"])


if __name__ == "__main__":
    unittest.main()
