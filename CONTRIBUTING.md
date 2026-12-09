# Como contribuir

Obrigado por ajudar! Para sugerir um projeto:

1. Faça um fork e crie uma branch.
2. Adicione o item em `catalogo/catalogo.json`, na categoria certa:
   ```json
   {"repo": "dono/nome", "descricao": "Uma frase curta em português, com suas palavras."}
   ```
3. Rode `python scripts/gerar_readme.py` e `python -m unittest discover -s tests`.
4. Abra o pull request explicando por que o projeto merece estar na lista.

## Critérios
- Projeto ativo, com licença aberta e documentação.
- Relacionado a agentes de IA, MCP, Claude Code ou Python para IA.
- Sem cópia de conteúdo de terceiros: o catálogo só aponta para os repositórios.
