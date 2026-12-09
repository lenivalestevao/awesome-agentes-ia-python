---
name: escrever-testes-python
description: Escreve testes automatizados em Python (unittest ou pytest) para uma função ou módulo, cobrindo caminho feliz, bordas e erros. Use quando o usuário pedir testes, cobertura ou “como testo isto”.
---

# Escrever testes em Python

## Passos

1. **Descubra o ambiente.** Veja se o projeto usa `unittest` ou `pytest` (procure `pyproject.toml`, `tests/`, `conftest.py`). Siga o que já existe.
2. **Leia o código.** Entenda entradas, saídas, efeitos colaterais e exceções.
3. **Liste os casos antes de escrever.** Use esta grade:
   - caminho feliz (entrada típica);
   - bordas (vazio, zero, um elemento, limite máximo);
   - entradas inválidas (tipo errado, valor fora do intervalo);
   - erros esperados (a exceção correta, com mensagem);
   - efeitos colaterais (arquivo criado, chamada feita).
4. **Escreva um teste por comportamento**, com nome que descreve o que se espera: `test_calcular_recusa_expressao_com_import`.
5. **Isole o que é externo.** Rede, horário e aleatório devem ser substituídos (`unittest.mock`, parâmetros). Teste nunca depende da internet.
6. **Rode.** Execute a suíte e mostre o resultado. Se um teste novo passou de primeira, **quebre o código de propósito** (ou imagine isso) para confirmar que ele falharia.

## Modelo

```python
import unittest
from meu_modulo import dividir

class TestDividir(unittest.TestCase):
    def test_divisao_normal(self):
        self.assertEqual(dividir(10, 4), 2.5)

    def test_divisao_por_zero_levanta_erro(self):
        with self.assertRaises(ZeroDivisionError):
            dividir(1, 0)

if __name__ == "__main__":
    unittest.main()
```

## Regras

- Teste **comportamento**, não a implementação interna.
- Sem lógica complicada dentro do teste (sem `if` nem laços longos).
- Não apague nem enfraqueça um teste existente para fazer passar. Se ele estiver errado, explique por quê.
- Se achar um bug, **reporte**, e não o esconda no teste.
