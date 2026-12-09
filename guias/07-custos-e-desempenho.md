# Custos e desempenho

Agentes gastam mais que chamadas simples porque **repetem o histórico a cada volta**. Entender de onde vem o custo permite cortar sem perder qualidade.

## De onde vem o custo

O preço de um modelo costuma ser cobrado por **tokens de entrada** e **tokens de saída** (a saída custa mais por token). Em um agente:

```text
custo ≈ Σ (histórico enviado em cada volta) × preço de entrada + Σ (texto gerado) × preço de saída
```

Como o histórico cresce, uma tarefa de 10 voltas custa bem mais que 10 vezes uma volta. Consulte sempre a tabela de preços atual do provedor, porque ela muda.

## Alavancas, da mais fácil à mais trabalhosa

1. **Limite de passos e de saída.** Impede acidentes caros. No miniagente: `limite_passos`.
2. **Resultados de ferramenta menores.** Devolva só o necessário. Um `ler_arquivo` de 6 mil caracteres custa muito menos que o arquivo inteiro.
3. **Cache de prompt.** Muitos provedores cobram bem menos por trechos repetidos no início do prompt (instruções, ferramentas, documentos fixos). Coloque o conteúdo estável **antes** do que muda.
4. **Modelo certo para cada etapa.** Use um modelo menor e rápido para classificar e extrair, e o maior só para raciocinar. É comum ter um “roteador” barato na frente.
5. **Resumir o histórico.** Troque as voltas antigas por um resumo curto.
6. **Processamento em lote.** Se não precisa de resposta imediata, APIs em lote costumam ser mais baratas.
7. **Modelo local.** Para tarefas simples e dados sensíveis, **ollama** ou **vllm** tiram o custo por token (e trazem custo de hardware).

## Latência

Cada volta soma o tempo do modelo e o da ferramenta. Para reduzir:

- execute chamadas **independentes em paralelo**;
- use **streaming** para mostrar a resposta enquanto ela chega;
- reduza o número de voltas com ferramentas mais completas (uma ferramenta que devolve o que o modelo precisaria de três chamadas);
- guarde em cache os resultados de ferramentas lentas e repetidas.

## Meça antes de otimizar

O rastreamento do miniagente já mede o tempo de cada passo:

```bash
python exemplos/assistente.py "quais projetos de MCP existem? e quanto é 12 * (3 + 4)?"
```

Saída no stderr, uma linha por passo, com os segundos. Para custo real, registre os tokens que a API devolve em cada resposta (os campos de uso vêm no corpo da resposta) e some por tarefa.

## Um painel simples

Por tarefa, grave: modelo, número de voltas, tokens de entrada e saída, tempo total, sucesso ou falha. Com isso você responde as perguntas que importam:

- Qual o custo médio por tarefa resolvida?
- Quais tarefas explodem em número de voltas?
- Trocar de modelo melhorou a taxa de sucesso por real gasto?

## Regra prática

Primeiro faça funcionar com o modelo melhor, com avaliação ([guia 5](05-avaliacao-de-agentes.md)). Depois tente cada alavanca acima **uma por vez**, rodando os mesmos casos. Fique com a que baixa o custo sem derrubar a taxa de sucesso.

Continue em [Padrões de arquitetura](08-padroes-de-arquitetura.md).
