---
name: criar-servidor-mcp
description: Cria um servidor MCP em Python (ferramentas, recursos ou prompts) com esquemas claros, validação e testes. Use quando o usuário quiser expor uma API, banco ou função a clientes MCP como o Claude Code.
---

# Criar um servidor MCP

## Passos

1. **Defina o que expor.** Liste 3 a 7 ações que o modelo realmente precisa. Menos é melhor: cada ferramenta extra confunde.
2. **Escolha a base.** Para algo pequeno, o [servidor deste repositório](../../servidor_mcp/servidor_catalogo.py) mostra o protocolo do zero. Para algo maior, use um SDK (`mcp` oficial em Python ou `fastmcp`), confirmando a sintaxe atual na documentação.
3. **Descreva cada ferramenta como se explicasse a um colega:** o que faz, quando usar, o que devolve. Nomes verbo + objeto.
4. **Esquema de entrada enxuto**, com tipos simples e campos obrigatórios marcados.
5. **Valide tudo que chega.** O modelo manda valores inesperados. Recuse caminhos fora da pasta, tamanhos enormes e comandos livres.
6. **Devolva erros úteis**, em texto que diga como corrigir, e marque `isError`.
7. **Limite o tamanho das respostas.** Pagine ou resuma.
8. **Cuide do transporte stdio:** nada de `print` no stdout além do protocolo. Logs vão para stderr.
9. **Teste sem o modelo.** Envie mensagens JSON-RPC por stdin e confira as respostas (veja `tests/test_servidor_mcp.py`).
10. **Documente** como registrar: `claude mcp add nome -- comando`.

## Checklist de segurança

- [ ] Menor privilégio: leitura apenas, quando basta.
- [ ] Nenhum segredo devolvido nas respostas.
- [ ] Entradas validadas por lista de permissão.
- [ ] Ações destrutivas exigem argumento de confirmação explícito, ou nem existem.
- [ ] Conteúdo externo devolvido é tratado como dado pelo cliente.

## Regras

- Não invente campos do protocolo. Em dúvida, consulte a especificação oficial do MCP.
- Não exponha um shell genérico nem um “executar SQL qualquer” sem controle.
- Entregue com um README de uma tela: o que é, como instalar, ferramentas disponíveis.
