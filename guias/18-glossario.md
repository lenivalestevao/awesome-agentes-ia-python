# Glossário

Termos de agentes de IA, em ordem alfabética, com o guia onde cada um aparece.

| Termo | Significado | Guia |
|---|---|---|
| **Agente** | Programa em que um modelo decide passos, usa ferramentas e observa resultados em laço | [1](01-o-que-e-um-agente.md) |
| **Agent Skill** | Pasta com um `SKILL.md` que ensina o agente a fazer um tipo de tarefa | [9](09-claude-code-no-dia-a-dia.md), [skills](../skills/README.md) |
| **Alucinação** | Resposta que parece plausível mas não tem base nos dados ou é falsa | [4](04-rag-e-memoria.md), [5](05-avaliacao-de-agentes.md) |
| **Aprovação humana** | Confirmação de uma pessoa antes de uma ação com efeito | [6](06-seguranca-e-permissoes.md) |
| **Chunking** | Cortar documentos em pedaços para indexar e recuperar | [4](04-rag-e-memoria.md) |
| **CLAUDE.md / AGENTS.md** | Arquivo com instruções do projeto lido no início da sessão | [9](09-claude-code-no-dia-a-dia.md) |
| **Contexto** | Tudo o que o modelo enxerga na chamada: prompt, histórico, resultados | [2](02-laco-e-ferramentas.md) |
| **Embedding** | Representação numérica de um texto, usada para busca por significado | [4](04-rag-e-memoria.md) |
| **Ferramenta (tool)** | Função que o modelo pode pedir para o código executar | [2](02-laco-e-ferramentas.md) |
| **Hook** | Comando que roda automaticamente em um momento fixo do fluxo do agente | [9](09-claude-code-no-dia-a-dia.md) |
| **Injeção de prompt** | Texto externo que tenta dar ordens ao agente | [6](06-seguranca-e-permissoes.md) |
| **JSON-RPC** | Formato de mensagens usado pelo MCP | [3](03-mcp-na-pratica.md) |
| **Juiz (LLM-as-judge)** | Outro modelo usado para avaliar respostas segundo critérios | [5](05-avaliacao-de-agentes.md) |
| **Laço do agente** | Ciclo decidir, agir, observar, repetir até terminar | [2](02-laco-e-ferramentas.md) |
| **Latência** | Tempo até a resposta | [7](07-custos-e-desempenho.md) |
| **MCP** | Model Context Protocol, protocolo aberto para ligar modelos a ferramentas e dados | [3](03-mcp-na-pratica.md) |
| **Memória** | Informação guardada entre voltas ou sessões | [4](04-rag-e-memoria.md) |
| **Multiagente** | Sistema com vários agentes que se dividem o trabalho | [13](13-multiagentes.md) |
| **Observabilidade** | Registro e análise do que o agente fez | [14](14-observabilidade.md) |
| **Orquestrador** | Agente que planeja e delega a outros | [8](08-padroes-de-arquitetura.md), [13](13-multiagentes.md) |
| **Prompt de sistema** | Instruções fixas que definem papel e regras do modelo | [10](10-prompts-e-instrucoes.md) |
| **Quantização** | Reduzir a precisão dos pesos do modelo para usar menos memória | [15](15-modelos-locais.md) |
| **RAG** | Recuperar informação relevante e colocá-la no prompt antes de responder | [4](04-rag-e-memoria.md) |
| **Roteamento** | Classificar a entrada e enviar ao tratamento adequado | [8](08-padroes-de-arquitetura.md) |
| **Saída estruturada** | Resposta em formato fixo (JSON) validada pelo código | [11](11-saidas-estruturadas.md) |
| **Sandbox** | Ambiente isolado para executar código com risco | [6](06-seguranca-e-permissoes.md), [12](12-agentes-de-codigo.md) |
| **Subagente** | Agente chamado por outro para uma subtarefa, com contexto próprio | [13](13-multiagentes.md) |
| **Token** | Unidade de texto que o modelo lê e escreve; base da cobrança | [7](07-custos-e-desempenho.md) |
| **Traço (trace)** | Registro completo de uma execução do agente | [14](14-observabilidade.md) |
| **Tríade letal** | Dados privados + conteúdo não confiável + saída para fora no mesmo agente | [6](06-seguranca-e-permissoes.md) |
| **Workflow** | Fluxo com passos fixos que chama o modelo em pontos definidos | [1](01-o-que-e-um-agente.md), [8](08-padroes-de-arquitetura.md) |

Faltou um termo? Abra uma issue ou um pull request, como descrito em [CONTRIBUTING.md](../CONTRIBUTING.md).
