import json
import sys
import unittest
from pathlib import Path
from unittest import mock

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from miniagente import Agente, Chamada, Ferramentas, Resposta  # noqa: E402
from miniagente import provedores  # noqa: E402
from miniagente.ferramentas_padrao import criar  # noqa: E402


class TestFerramentas(unittest.TestCase):
    def setUp(self):
        self.f = criar()

    def test_esquema_vem_da_assinatura(self):
        esquemas = {e["name"]: e for e in self.f.esquemas()}
        self.assertEqual(esquemas["calcular"]["parameters"]["required"], ["expressao"])
        self.assertEqual(esquemas["agora"]["parameters"]["properties"], {})

    def test_calcular(self):
        self.assertEqual(self.f.executar(Chamada("1", "calcular", {"expressao": "12 * (3 + 4)"})), "84")
        r = self.f.executar(Chamada("1", "calcular", {"expressao": "__import__('os')"}))
        self.assertTrue(r.startswith("erro"))

    def test_busca_catalogo(self):
        r = self.f.executar(Chamada("1", "buscar_catalogo", {"termo": "fastmcp"}))
        self.assertIn("PrefectHQ/fastmcp", r)
        self.assertEqual(self.f.executar(Chamada("1", "buscar_catalogo", {"termo": "zzzz"})),
                         "nenhum projeto encontrado")

    def test_leitura_presa_ao_projeto(self):
        r = self.f.executar(Chamada("1", "ler_arquivo", {"caminho": "../../etc/passwd"}))
        self.assertIn("fora do projeto", r)
        self.assertIn("AGENTS", self.f.executar(Chamada("1", "ler_arquivo", {"caminho": "AGENTS.md"})))

    def test_erros_nao_derrubam(self):
        f = Ferramentas()

        @f.registrar
        def quebra() -> str:
            raise RuntimeError("boom")

        self.assertIn("RuntimeError", f.executar(Chamada("1", "quebra", {})))
        self.assertIn("desconhecida", f.executar(Chamada("1", "nada", {})))
        self.assertIn("inválidos", f.executar(Chamada("1", "quebra", {"x": 1})))


class TestAgenteComSimulado(unittest.TestCase):
    def agente(self):
        return Agente(provedores.Simulado(), criar())

    def test_varias_ferramentas_em_sequencia(self):
        a = self.agente()
        r = a.perguntar("quais projetos de MCP existem? e quanto é 12 * (3 + 4)?")
        self.assertIn("84", r)
        self.assertIn("fastmcp", r)
        self.assertEqual([e.tipo for e in a.eventos], ["ferramenta", "ferramenta", "resposta"])

    def test_sem_ferramenta_aplicavel(self):
        self.assertIn("Não sei", self.agente().perguntar("oi"))

    def test_conversa_mantem_historico(self):
        a = self.agente()
        a.perguntar("quanto é 2 + 2?")
        a.perguntar("quanto é 3 * 3?")
        self.assertEqual(sum(1 for m in a.mensagens if m["papel"] == "usuario"), 2)

    def test_limite_de_passos(self):
        class Teimoso:
            def decidir(self, mensagens, ferramentas):
                return Resposta(chamadas=[Chamada("x", "agora", {})])

        a = Agente(Teimoso(), criar(), limite_passos=3)
        self.assertEqual(a.perguntar("x"), "Limite de passos atingido.")


class TestProvedoresDeRede(unittest.TestCase):
    """Sem rede: troca a função de envio por uma resposta pronta."""

    def historico(self):
        c = Chamada("t1", "calcular", {"expressao": "1+1"})
        return [{"papel": "usuario", "conteudo": "quanto é 1+1?"},
                {"papel": "assistente", "conteudo": "", "chamadas": [c]},
                {"papel": "ferramenta", "id": "t1", "nome": "calcular", "conteudo": "2"}]

    def test_claude_converte_e_le_resposta(self):
        msgs = provedores.Claude.converter(self.historico())
        self.assertEqual(msgs[1]["content"][0]["type"], "tool_use")
        self.assertEqual(msgs[2]["content"][0]["tool_use_id"], "t1")
        falso = {"content": [{"type": "text", "text": "Dá 2."},
                             {"type": "tool_use", "id": "t2", "name": "agora", "input": {}}]}
        with mock.patch.object(provedores, "_post", return_value=falso) as post:
            r = provedores.Claude(chave="k").decidir(self.historico(), criar())
        self.assertEqual(r.texto, "Dá 2.")
        self.assertEqual(r.chamadas[0].nome, "agora")
        corpo = post.call_args.args[1]
        self.assertEqual({t["name"] for t in corpo["tools"]}, set(criar().nomes()))

    def test_ollama_converte_e_le_resposta(self):
        msgs = provedores.Ollama.converter(self.historico())
        self.assertEqual(msgs[1]["tool_calls"][0]["function"]["name"], "calcular")
        self.assertEqual(msgs[2]["role"], "tool")
        falso = {"message": {"content": "", "tool_calls": [
            {"function": {"name": "calcular", "arguments": {"expressao": "2*2"}}}]}}
        with mock.patch.object(provedores, "_post", return_value=falso):
            r = provedores.Ollama().decidir(self.historico(), criar())
        self.assertEqual(r.chamadas[0].argumentos, {"expressao": "2*2"})
        self.assertIsNone(r.texto)

    def test_claude_exige_chave(self):
        with mock.patch.dict("os.environ", {}, clear=True), self.assertRaises(SystemExit):
            provedores.Claude()


if __name__ == "__main__":
    unittest.main()
