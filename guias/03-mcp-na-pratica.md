# MCP na prática

O **Model Context Protocol (MCP)** é um protocolo aberto que padroniza como aplicações de IA se ligam a ferramentas e dados. Em vez de cada aplicação inventar sua integração com cada serviço, o serviço publica **um servidor MCP** e qualquer **cliente MCP** (Claude Code, Claude Desktop, editores, seu próprio agente) consegue usá-lo.

## Vocabulário mínimo

| Termo | Significa |
|---|---|
| **Cliente** | A aplicação que conversa com o modelo e usa as ferramentas (ex.: Claude Code) |
| **Servidor** | O programa que oferece capacidades (ex.: acesso ao seu banco de dados) |
| **Ferramentas (tools)** | Ações que o modelo pode pedir: buscar, criar, calcular |
| **Recursos (resources)** | Dados que o cliente pode ler: arquivos, registros |
| **Prompts** | Modelos de instrução reutilizáveis oferecidos pelo servidor |
| **Transporte** | Como cliente e servidor trocam mensagens: `stdio` (processo local) ou HTTP |

As mensagens usam **JSON-RPC 2.0**. No transporte `stdio`, cada mensagem é uma linha de JSON no stdin/stdout do servidor.

## A conversa em três mensagens

```json
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{...}}
← {"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"...","capabilities":{"tools":{}},"serverInfo":{...}}}
→ {"jsonrpc":"2.0","id":2,"method":"tools/list"}
← {"jsonrpc":"2.0","id":2,"result":{"tools":[{"name":"calcular","description":"...","inputSchema":{...}}]}}
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"calcular","arguments":{"expressao":"6 * 7"}}}
← {"jsonrpc":"2.0","id":3,"result":{"content":[{"type":"text","text":"42"}],"isError":false}}
```

Notificações (mensagens sem `id`, como `notifications/initialized`) não recebem resposta.

## Rode o servidor deste repositório

O arquivo [servidor_mcp/servidor_catalogo.py](../servidor_mcp/servidor_catalogo.py) implementa o protocolo do zero, em Python puro (é curto o bastante para ler de uma vez) e expõe as ferramentas do miniagente.

Teste na mão, sem nenhum cliente:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python servidor_mcp/servidor_catalogo.py
```

Registre no Claude Code:

```bash
claude mcp add catalogo-agentes -- python /caminho/para/servidor_mcp/servidor_catalogo.py
```

Depois pergunte ao Claude Code: "use o catalogo-agentes para listar projetos de RAG".

## Quando criar o seu próprio servidor

- Você tem dados internos (banco, planilhas, API da empresa) que o modelo precisa consultar.
- Quer que **vários clientes** usem a mesma integração.
- Precisa de controle central de permissões e de registro de uso.

Para servidores maiores, use um SDK: **modelcontextprotocol/python-sdk** ou **PrefectHQ/fastmcp** (ambos no [catálogo](../README.md#catálogo)). Eles cuidam do protocolo e você escreve só as funções.

## Boas práticas

1. **Poucas ferramentas, bem descritas.** Servidores com dezenas de ferramentas confundem o modelo.
2. **Nunca escreva no stdout além do protocolo.** No transporte stdio, qualquer `print` de depuração quebra a conversa. Use stderr.
3. **Valide os argumentos.** O modelo pode mandar valores inesperados.
4. **Menor privilégio.** Servidor de leitura não precisa de permissão de escrita.
5. **Trate o conteúdo externo como não confiável.** Texto vindo de uma página ou de um e-mail pode conter instruções maliciosas (veja [segurança](06-seguranca-e-permissoes.md)).
6. **Teste o servidor sem o modelo.** Veja [tests/test_servidor_mcp.py](../tests/test_servidor_mcp.py).

Continue em [RAG e memória](04-rag-e-memoria.md).
