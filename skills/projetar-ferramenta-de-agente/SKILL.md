---
name: projetar-ferramenta-de-agente
description: Projeta ou revisa ferramentas (tools) para agentes de IA: nome, descrição, argumentos, erros e limites. Use quando o usuário for criar uma ferramenta para um modelo ou quando o agente escolher a ferramenta errada.
---

# Projetar uma ferramenta para agente

O modelo só conhece a ferramenta pelo **nome**, pela **descrição** e pelo **esquema**. Projete esses três com cuidado.

## Passos

1. **Uma ferramenta, um propósito.** Se a descrição precisa de “e também”, divida em duas.
2. **Nome:** verbo + objeto, minúsculas com sublinhado (`buscar_pedido`). Evite `processar`, `fazer`, `dados`.
3. **Descrição em três partes:** o que faz; **quando usar** (e quando não); o que devolve.
4. **Argumentos:** poucos, tipos simples, nomes autoexplicativos. Use listas fechadas para valores conhecidos. Evite argumentos que dependem uns dos outros.
5. **Resultado:** texto curto e útil. Inclua o que o modelo precisa para o próximo passo. Corte o resto.
6. **Erros que orientam:** em vez de “falhou”, diga o que estava errado e como corrigir (“pedido não encontrado; peça o número ao cliente”).
7. **Limites:** tamanho máximo de saída, tempo máximo, alcance de arquivos e domínios.
8. **Efeitos colaterais:** deixe claro se a ferramenta altera algo. Ações irreversíveis exigem aprovação humana.
9. **Teste sem o modelo** (é uma função comum) e **com o modelo**, em 10 pedidos variados. Veja se ele escolhe e usa corretamente.

## Diagnóstico: o modelo usa errado?

| Sintoma | Causa provável | Ajuste |
|---|---|---|
| Escolhe a ferramenta errada | Descrições parecidas ou vagas | Diferenciar “quando usar” |
| Manda argumento inválido | Esquema solto | Tipos, listas fechadas, exemplo na descrição |
| Repete a mesma chamada | Resultado não diz que deu certo | Resultado claro de sucesso |
| Nunca usa a ferramenta | Descrição não diz quando | Acrescentar os gatilhos |
| Estoura o contexto | Saída grande demais | Limitar, resumir, paginar |

## Regras

- Não crie ferramentas “faz-tudo” com um argumento de comando livre.
- Não devolva segredos nem dados além do necessário.
- Registre cada chamada para depuração.
