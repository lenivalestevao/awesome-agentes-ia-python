# Padrões de arquitetura para agentes

A maioria dos sistemas de agentes é combinação de poucos padrões. Conheça-os e escolha o mais simples que resolve.

## 1. Encadeamento (prompt chaining)

A saída de uma chamada é a entrada da próxima, com **verificação** no meio.

```text
extrair dados -> validar com código -> redigir resumo -> revisar
```

Bom para tarefas que dão para dividir em etapas fixas. É um workflow, e não um agente, o que é uma vantagem.

## 2. Roteamento

Uma primeira chamada (barata) **classifica** a entrada e envia para o tratamento certo.

```text
pergunta -> classificador -> { dúvida técnica | cobrança | reclamação } -> especialista
```

Útil quando há tipos de pedido bem diferentes, cada um com seu prompt e suas ferramentas.

## 3. Paralelização

Tarefas independentes rodam ao mesmo tempo e os resultados são juntados. Duas variantes:

- **Divisão**: revisar 10 arquivos em paralelo, um por chamada.
- **Votação**: rodar a mesma pergunta várias vezes e comparar, para aumentar a confiança.

## 4. Orquestrador e trabalhadores

Um agente central **planeja e delega** subtarefas a outros agentes, depois integra as respostas.

```text
orquestrador --> trabalhador A (pesquisa)
             --> trabalhador B (código)
             --> trabalhador C (testes)
```

Bom quando o número de subtarefas não é conhecido de antemão. Cada trabalhador começa com contexto limpo, o que evita o histórico inchado. Custo: mais chamadas e mais coordenação.

## 5. Gerador e avaliador

Um modelo produz, outro **critica** com critérios claros, e o primeiro refaz. Funciona bem quando há critério objetivo (testes passando, formato válido). Defina um número máximo de rodadas.

## 6. Agente com ferramentas (o laço básico)

Um único agente em laço, com um conjunto enxuto de ferramentas. É o ponto de partida para tarefas abertas. Veja [guia 2](02-laco-e-ferramentas.md).

## 7. Humano no laço

O agente prepara, a pessoa aprova a ação final. Obrigatório quando há efeito externo ou irreversível ([guia 6](06-seguranca-e-permissoes.md)).

## Como escolher

| Situação | Comece por |
|---|---|
| Passos fixos e conhecidos | Encadeamento |
| Pedidos de tipos muito diferentes | Roteamento |
| Muito trabalho independente | Paralelização |
| Tarefa aberta, caminho desconhecido | Agente com ferramentas |
| Tarefa grande com partes variáveis | Orquestrador e trabalhadores |
| Qualidade verificável | Gerador e avaliador |

## Princípio de ouro

Cada camada de complexidade tem que se pagar com **melhora medida** nos seus casos de teste ([guia 5](05-avaliacao-de-agentes.md)). Se um padrão mais simples dá o mesmo resultado, fique com ele.

## Onde encontrar implementações

Todos os frameworks do [catálogo](../README.md#catálogo) expressam esses padrões: **langgraph** (grafos e estado), **crewAI** (papéis e times), **openai-agents-python** (entregas entre agentes), **pydantic-ai** (agentes tipados) e **claude-agent-sdk-python** (subagentes e ferramentas do Claude Code).

Continue em [Claude Code no dia a dia](09-claude-code-no-dia-a-dia.md).
