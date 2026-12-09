# Agentes de IA em Python (em português)

Guia curado, **só com links**, para construir agentes de IA com Python, Claude Code e MCP. Cada projeto tem uma descrição curta em português, e o catálogo é conferido automaticamente para os links não quebrarem.

**<!-- TOTAL -->42<!-- /TOTAL --> projetos** em 8 categorias · [Trilhas de estudo](docs/trilhas.md) · [Como contribuir](CONTRIBUTING.md)

> Aqui não copiamos código de terceiros: cada item aponta para o repositório original, com a licença dele.

## Por onde começar

| Você é... | Comece por |
|---|---|
| Quem está começando | [Trilha iniciante](docs/trilhas.md#iniciante) |
| Desenvolvedor Python | [Trilha desenvolvedor](docs/trilhas.md#desenvolvedor-python) |
| Quem usa Claude Code | [Trilha Claude Code](docs/trilhas.md#claude-code) |

## Rode agora um agente (sem chave de API)

```bash
git clone https://github.com/lenivalestevao/awesome-agentes-ia-python
cd awesome-agentes-ia-python
python exemplos/assistente.py "quais projetos de MCP existem? e quanto é 12 * (3 + 4)?"
```

O **assistente do catálogo** usa o [miniagente](miniagente/), um mini-framework em Python puro (só biblioteca padrão):

- **Ferramentas por decorador**: `@ferramentas.registrar` gera o esquema JSON a partir das anotações de tipo.
- **Três provedores** com a mesma interface: `simulado` (offline, planeja várias ferramentas em sequência), `claude` (API da Anthropic) e `ollama` (modelo local).
- **Rastreamento** de cada passo, com tempo, e **modo conversa** com histórico.
- **Seguro por padrão**: calculadora sem `eval`, leitura de arquivos presa à pasta do projeto, erros de ferramenta não derrubam o agente.

```bash
python exemplos/assistente.py                     # modo conversa
python exemplos/assistente.py --provedor claude   # precisa de ANTHROPIC_API_KEY
python exemplos/assistente.py --provedor ollama   # precisa do Ollama rodando
```

Quer ver o laço em sua forma mais pura? O [agente mínimo](exemplos/agente_minimo.py) tem menos de 120 linhas.

## O que você encontra aqui

| Pasta | Conteúdo |
|---|---|
| [guias/](guias/README.md) | **18 guias** em português: agentes, ferramentas, MCP, RAG, avaliação, segurança, custos, arquiteturas e Claude Code |
| [skills/](skills/README.md) | **14 Agent Skills** originais para o Claude Code: revisão de PR, testes, depuração, segurança, refatoração, migração, MCP, avaliação e mais |
| [servidor_mcp/](servidor_mcp/servidor_catalogo.py) | **Servidor MCP** em Python puro que expõe o catálogo ao Claude Code e a outros clientes |
| [miniagente/](miniagente/) | Mini-framework de agentes: ferramentas, provedores (simulado, Claude, Ollama) e rastreamento |
| [exemplos/](exemplos/) | O [assistente do catálogo](exemplos/assistente.py) e o [agente mínimo](exemplos/agente_minimo.py) |
| [tests/](tests/) | 24 testes, rodados no GitHub Actions |

Para usar o servidor MCP no Claude Code:

```bash
claude mcp add catalogo-agentes -- python servidor_mcp/servidor_catalogo.py
```

## Catálogo

<!-- CATALOGO:INICIO -->

### Claude Code e Skills

Ferramentas e coleções para trabalhar com o Claude Code e com Agent Skills.

- [anthropics/claude-code](https://github.com/anthropics/claude-code): Agente de programação da Anthropic que roda no terminal e entende o seu código.
- [anthropics/skills](https://github.com/anthropics/skills): Repositório público de Agent Skills, com exemplos e a especificação.
- [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python): SDK oficial em Python para construir agentes sobre o Claude Code.
- [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks): Cadernos com receitas de uso do Claude: ferramentas, RAG, agentes.
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code): Lista curada de comandos, skills, hooks e fluxos para o Claude Code.
- [lenivalestevao/diadois](https://github.com/lenivalestevao/diadois): Plugin do Claude Code com agentes e skills para o dia a dia de desenvolvimento (nosso).
- [lenivalestevao/diazero](https://github.com/lenivalestevao/diazero): Plugin do Claude Code para começar projetos do zero (nosso).

### Frameworks de agentes em Python

Bibliotecas para montar agentes, fluxos e times de agentes.

- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph): Agentes como grafos com estado, com pausas e retomada.
- [langchain-ai/langchain](https://github.com/langchain-ai/langchain): Plataforma e biblioteca para criar aplicações e agentes com modelos de linguagem.
- [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI): Times de agentes com papéis definidos que colaboram em tarefas.
- [openai/openai-agents-python](https://github.com/openai/openai-agents-python): Framework enxuto da OpenAI para fluxos com vários agentes.
- [huggingface/smolagents](https://github.com/huggingface/smolagents): Biblioteca mínima em que o agente pensa escrevendo código.
- [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai): Agentes tipados, com validação de saída feita pelo Pydantic.
- [google/adk-python](https://github.com/google/adk-python): Kit de desenvolvimento de agentes do Google, com avaliação e implantação.
- [agno-agi/agno](https://github.com/agno-agi/agno): Plataforma para criar e rodar agentes com memória e ferramentas.
- [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel): SDK da Microsoft para integrar modelos de linguagem em aplicações.
- [ag2ai/ag2](https://github.com/ag2ai/ag2): Continuação da comunidade do AutoGen, para sistemas multiagente.
- [microsoft/autogen](https://github.com/microsoft/autogen) *(arquivado)*: Framework multiagente da Microsoft (repositório arquivado, útil para estudo).
- [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT): Simula uma equipe de software em que cada agente tem uma função.

### MCP (Model Context Protocol)

Protocolo aberto para ligar modelos a ferramentas e dados.

- [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk): SDK oficial em Python para criar servidores e clientes MCP.
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers): Servidores MCP de referência mantidos pelo projeto.
- [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp): Jeito rápido e pythônico de criar servidores e clientes MCP.
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers): Grande lista de servidores MCP organizada por tema.

### Dados, RAG e memória

Como dar contexto e memória aos agentes.

- [run-llama/llama_index](https://github.com/run-llama/llama_index): Processamento de documentos e RAG para aplicações com modelos de linguagem.
- [deepset-ai/haystack](https://github.com/deepset-ai/haystack): Orquestração de pipelines de busca e RAG prontos para produção.
- [mem0ai/mem0](https://github.com/mem0ai/mem0): Camada de memória persistente para agentes.
- [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy): Programar modelos em vez de escrever prompts à mão.
- [567-labs/instructor](https://github.com/567-labs/instructor): Saídas estruturadas e validadas a partir de modelos de linguagem.

### Modelos locais e inferência

Rodar modelos na sua máquina ou no seu servidor.

- [ollama/ollama](https://github.com/ollama/ollama): Roda modelos abertos localmente com um comando.
- [vllm-project/vllm](https://github.com/vllm-project/vllm): Motor de inferência rápido e econômico em memória.
- [unslothai/unsloth](https://github.com/unslothai/unsloth): Interface local para rodar e treinar modelos.
- [BerriAI/litellm](https://github.com/BerriAI/litellm): Um único formato de chamada para mais de cem provedores de modelos.

### Observabilidade, navegador e pesquisa

Acompanhar o que os agentes fazem e deixá-los agir na web.

- [langfuse/langfuse](https://github.com/langfuse/langfuse): Observabilidade, avaliações e gestão de prompts para agentes.
- [browser-use/browser-use](https://github.com/browser-use/browser-use): Deixa agentes usarem o navegador como uma pessoa.
- [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher): Agente que pesquisa um tema e escreve um relatório.

### Aprender (cursos e exemplos)

Material gratuito para sair do zero.

- [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners): 18 lições para começar a construir agentes de IA.
- [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners): 21 lições de introdução à IA generativa.
- [huggingface/agents-course](https://github.com/huggingface/agents-course): Curso gratuito da Hugging Face sobre agentes.
- [openai/openai-cookbook](https://github.com/openai/openai-cookbook): Exemplos e guias de uso da API da OpenAI.
- [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps): Mais de cem aplicativos de exemplo com agentes e RAG.

### Outras listas

Para continuar explorando.

- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents): Lista de agentes autônomos de IA.
- [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT): Um dos primeiros agentes autônomos, hoje uma plataforma completa.

<!-- CATALOGO:FIM -->

## Ferramentas do repositório

```bash
python scripts/gerar_readme.py          # recria o catálogo do README a partir de catalogo/catalogo.json
python scripts/gerar_readme.py --check  # confere se o README está em dia
python scripts/verificar_links.py       # confere se os repositórios ainda existem (use GITHUB_TOKEN)
python -m unittest discover -s tests    # roda os testes
```

## Para agentes de IA

Se você usa um agente neste repositório, leia o [AGENTS.md](AGENTS.md).

## Licença

MIT. Veja [LICENSE](LICENSE). Os projetos listados seguem as licenças de cada autor.
