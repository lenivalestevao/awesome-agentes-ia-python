# Modelos locais com Ollama

Rodar o modelo na sua própria máquina dá **privacidade** (os dados não saem), **custo previsível** (sem cobrança por token) e funciona **sem internet**. Em troca, exige hardware e costuma ser menos capaz que os maiores modelos em nuvem.

## Quando faz sentido

- Dados sensíveis que não podem sair da empresa.
- Tarefas simples e de alto volume (classificar, extrair, resumir).
- Desenvolvimento e testes sem gastar com a API.
- Aprender e experimentar.

Quando não: raciocínio difícil, código complexo e agentes longos tendem a ir melhor com modelos maiores de nuvem. Teste com os seus casos antes de decidir ([guia 5](05-avaliacao-de-agentes.md)).

## Começando

Instale o **ollama** seguindo o site oficial ([ollama/ollama](https://github.com/ollama/ollama)), baixe um modelo e converse:

```bash
ollama pull llama3.1
ollama run llama3.1
```

O servidor local responde em `http://localhost:11434`. Escolha um modelo que **suporte ferramentas** (a página de cada modelo na biblioteca do Ollama informa isso).

## Use com o miniagente

O provedor `Ollama` deste repositório fala com a API local:

```bash
OLLAMA_MODEL=llama3.1 python exemplos/assistente.py --provedor ollama
```

Variáveis: `OLLAMA_MODEL` (padrão `llama3.1`) e `OLLAMA_URL` (padrão `http://localhost:11434`). O código está em [miniagente/provedores.py](../miniagente/provedores.py).

## Escolhendo o tamanho do modelo

A regra: a memória precisa comportar o modelo. Modelos são vendidos por número de parâmetros (por exemplo 3B, 8B, 70B) e por **quantização** (menos bits por peso = menos memória, com alguma perda de qualidade).

| Situação | Direção |
|---|---|
| Notebook comum | Modelos pequenos (3B a 8B), quantizados |
| Placa de vídeo com bastante memória | Modelos médios |
| Servidor com várias placas | Modelos grandes, com **vllm** para servir muitos usuários |

Confira os requisitos atuais na documentação do modelo, pois mudam com frequência.

## Dicas para modelos menores

1. **Ferramentas poucas e simples.** Modelos pequenos erram mais ao escolher entre muitas.
2. **Instruções curtas e diretas**, com exemplo.
3. **Valide tudo** ([guia 11](11-saidas-estruturadas.md)) e use tentativa com o erro.
4. **Divida a tarefa** em passos pequenos (encadeamento, [guia 8](08-padroes-de-arquitetura.md)).
5. **Combine**: modelo local para o grosso, modelo de nuvem para o que exige mais.

## Ferramentas relacionadas no catálogo

- **ollama/ollama**: o jeito mais simples de rodar modelos localmente.
- **vllm-project/vllm**: servir modelos com alto desempenho.
- **unslothai/unsloth**: rodar e ajustar modelos.
- **BerriAI/litellm**: um formato único de chamada para trocar entre local e nuvem sem reescrever código.

Continue em [Agentes que usam o navegador](16-agentes-no-navegador.md).
