---
name: documentar-modulo
description: Escreve ou atualiza a documentação de um módulo ou projeto (README, docstrings, exemplos que funcionam). Use quando o usuário pedir para documentar código ou melhorar um README.
---

# Documentar um módulo

## Passos

1. **Descubra o público.** Quem vai ler: quem usa a biblioteca, quem a mantém, ou quem está chegando? Escreva para um.
2. **Leia e **execute** o código.** Rode os exemplos. Documentação com exemplo quebrado é pior que nenhuma.
3. **Estruture o README nesta ordem:**
   1. O que é, em uma frase.
   2. Para quem serve e para quem não serve.
   3. **Começo rápido**: instalar e rodar em menos de 5 linhas.
   4. Exemplos de uso reais, do mais simples ao mais completo.
   5. Referência (funções, parâmetros, erros).
   6. Como contribuir e como rodar os testes.
   7. Licença.
4. **Docstrings.** Primeira linha: o que a função faz, no imperativo. Depois: parâmetros, retorno e exceções, **só se não forem óbvios** pelos tipos.
5. **Confira.** Copie cada comando do texto, execute-o e veja se a saída bate com o que está escrito.

## Estilo

- Frases curtas, voz ativa, exemplos antes de teoria.
- Um termo para cada conceito. Não alterne entre “ferramenta”, “função” e “comando” para a mesma coisa.
- Diga o que **não** é suportado. Evita issues repetidas.

## Regras

- Não documente o que o código faz linha a linha. Documente o **porquê** e o **como usar**.
- Não prometa o que o código não entrega.
- Se encontrar comportamento estranho enquanto documenta, registre-o como dúvida ou bug, e não o descreva como se fosse intencional.
