import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
sys.path.insert(0, str(RAIZ / "exemplos"))

import gerar_readme  # noqa: E402
from agente_minimo import Agente, ModeloSimulado, calcular  # noqa: E402


class TestCatalogo(unittest.TestCase):
    def test_catalogo_valido(self):
        self.assertEqual(gerar_readme.validar(gerar_readme.carregar()), [])

    def test_detecta_repeticao_e_formato(self):
        dados = {"categorias": [{"id": "a", "titulo": "A", "intro": "x", "itens": [
            {"repo": "a/b", "descricao": "ok"},
            {"repo": "A/B", "descricao": "repetido"},
            {"repo": "sem-barra", "descricao": "ruim"},
            {"repo": "c/d", "descricao": " "},
        ]}]}
        problemas = gerar_readme.validar(dados)
        self.assertEqual(len(problemas), 3)

    def test_readme_em_dia(self):
        dados = gerar_readme.carregar()
        atual = (RAIZ / "README.md").read_text(encoding="utf-8")
        novo = gerar_readme.aplicar(atual, gerar_readme.renderizar(dados), gerar_readme.total_itens(dados))
        self.assertEqual(atual, novo)

    def test_marca_arquivado(self):
        dados = {"categorias": [{"id": "a", "titulo": "A", "intro": "x", "itens": [
            {"repo": "a/b", "descricao": "d", "arquivado": True}]}]}
        self.assertIn("*(arquivado)*", gerar_readme.renderizar(dados))


class TestAgente(unittest.TestCase):
    def test_calculadora(self):
        self.assertEqual(calcular("12 * (3 + 4)"), "84")
        self.assertEqual(calcular("10 / 4"), "2.5")
        self.assertEqual(calcular("2 ** 10"), "1024")

    def test_calculadora_bloqueia_codigo(self):
        self.assertTrue(calcular("__import__('os').system('echo oi')").startswith("erro"))
        self.assertTrue(calcular("1 / 0").startswith("erro"))

    def test_agente_resolve_conta(self):
        agente = Agente(ModeloSimulado(), {"calcular": calcular})
        self.assertEqual(agente.executar("quanto é 12 * (3 + 4)?"), "O resultado é 84.")

    def test_agente_sem_conta(self):
        agente = Agente(ModeloSimulado(), {"calcular": calcular})
        self.assertIn("Não encontrei", agente.executar("olá"))

    def test_limite_de_passos(self):
        class Teimoso:
            def decidir(self, _):
                from agente_minimo import Passo
                return Passo(ferramenta="calcular", argumento="1+1")

        agente = Agente(Teimoso(), {"calcular": calcular}, limite_passos=3)
        self.assertEqual(agente.executar("x"), "Limite de passos atingido.")


if __name__ == "__main__":
    unittest.main()
