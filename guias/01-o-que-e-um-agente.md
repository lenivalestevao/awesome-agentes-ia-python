# O que é um agente de IA

Um **agente** é um programa em que um modelo de linguagem decide, passo a passo, o que fazer para atingir um objetivo, usando ferramentas e olhando o resultado de cada ação. A diferença para um chatbot comum é o laço: o chatbot responde uma vez; o agente age, observa e age de novo.

## Os quatro componentes

| Componente | Pergunta que responde | Exemplo |
|---|---|---|
| **Modelo** | Quem decide o próximo passo? | Claude, GPT, Llama via Ollama |
| **Ferramentas** | O que ele consegue fazer no mundo? | Ler arquivo, buscar na web, rodar teste |
| **Memória** | O que ele sabe sobre a conversa e o passado? | Histórico, notas, banco vetorial |
| **Laço de controle** | Quando para? | Limite de passos, resposta final, erro |

Se você entende esses quatro itens, entende qualquer framework. LangGraph, CrewAI e o Claude Agent SDK são formas diferentes de organizá-los.

## Workflow ou agente?

Nem todo problema precisa de agente. Use esta regra:

- **Workflow**: você conhece os passos de antemão. O código chama o modelo em pontos fixos. É mais barato, mais previsível e mais fácil de testar.
- **Agente**: o número e a ordem dos passos dependem do que aparece no caminho. É mais flexível, porém mais caro e menos previsível.

Comece pelo workflow. Só promova a agente quando perceber que está escrevendo muitos `if` para cobrir casos que o modelo resolveria sozinho.

## Anatomia de uma volta do laço

```text
1. O código envia ao modelo: objetivo + histórico + lista de ferramentas
2. O modelo responde com TEXTO FINAL ou com um PEDIDO de ferramenta
3. Se for pedido: o código executa a ferramenta e devolve o resultado
4. Volta ao passo 1, até haver texto final ou estourar o limite
```

Você pode ver isso em menos de 120 linhas em [exemplos/agente_minimo.py](../exemplos/agente_minimo.py) e, com provedores reais, em [miniagente/nucleo.py](../miniagente/nucleo.py).

## Quando um agente é boa ideia

- A tarefa é aberta (pesquisar, depurar, migrar código) e o caminho muda a cada caso.
- Existe um jeito barato de **verificar** o resultado (um teste que passa, um arquivo que existe).
- Erros são recuperáveis: dá para tentar de novo ou desfazer.

## Quando evitar

- A resposta precisa ser sempre idêntica e auditável (cálculo de imposto, por exemplo). Use código determinístico.
- Uma ação errada causa dano irreversível (apagar produção, enviar dinheiro) e não há humano aprovando.
- Você não tem como medir se o agente acertou. Sem medição, você só tem esperança.

## Erros comuns de quem começa

1. **Dar ferramentas demais.** Cada ferramenta é mais uma chance de o modelo escolher errado. Comece com três.
2. **Descrições vagas.** O modelo só conhece a ferramenta pelo nome e pela descrição. Escreva como se explicasse para um colega novo.
3. **Sem limite de passos.** Um laço sem teto pode gastar dinheiro por horas.
4. **Sem registro.** Se você não grava cada passo, não consegue depurar. Veja o rastreamento do miniagente.
5. **Confiar na saída sem validar.** Peça saída estruturada e valide com código.

## Próximo passo

Continue em [Laço do agente e ferramentas](02-laco-e-ferramentas.md).
