# Skills para o Claude Code

Catorze **Agent Skills** originais, prontas para copiar. Uma skill é uma pasta com um `SKILL.md` que ensina o agente a fazer um tipo de tarefa do jeito certo.

| Skill | Use quando... |
|---|---|
| [revisar-pull-request](revisar-pull-request/SKILL.md) | quiser uma revisão de PR ou diff com achados priorizados |
| [escrever-testes-python](escrever-testes-python/SKILL.md) | precisar de testes para uma função ou módulo |
| [depurar-erro](depurar-erro/SKILL.md) | tiver um traceback ou teste falhando |
| [documentar-modulo](documentar-modulo/SKILL.md) | quiser README e docstrings que funcionam |
| [planejar-tarefa](planejar-tarefa/SKILL.md) | a tarefa for grande, vaga ou mexer em vários arquivos |
| [auditar-dependencias](auditar-dependencias/SKILL.md) | quiser atualizar ou checar a segurança das dependências |
| [refatorar-codigo](refatorar-codigo/SKILL.md) | quiser limpar código sem mudar o comportamento |
| [revisar-seguranca](revisar-seguranca/SKILL.md) | precisar de uma auditoria de segurança do código |
| [escrever-commit-e-pr](escrever-commit-e-pr/SKILL.md) | quiser mensagens de commit e descrições de PR claras |
| [migrar-versao](migrar-versao/SKILL.md) | for atualizar uma biblioteca, framework ou linguagem |
| [otimizar-desempenho](otimizar-desempenho/SKILL.md) | algo estiver lento ou usando muita memória |
| [criar-servidor-mcp](criar-servidor-mcp/SKILL.md) | quiser expor uma API ou banco por MCP |
| [projetar-ferramenta-de-agente](projetar-ferramenta-de-agente/SKILL.md) | for criar ferramentas para um agente de IA |
| [avaliar-agente](avaliar-agente/SKILL.md) | quiser medir a qualidade de um agente ou prompt |

## Como usar

Copie a pasta da skill que você quer para o diretório de skills do seu projeto ou do seu usuário (veja a documentação oficial em [anthropics/skills](https://github.com/anthropics/skills) e em [anthropics/claude-code](https://github.com/anthropics/claude-code), pois o caminho exato pode mudar). Depois, descreva a tarefa normalmente: o agente lê a `description` e carrega a skill quando ela combina.

## Como escrever a sua

1. Uma pasta com o nome da skill, em minúsculas e com hífens.
2. Um `SKILL.md` que começa com este cabeçalho:

   ```markdown
   ---
   name: minha-skill
   description: O que faz e QUANDO usar (os gatilhos). Seja específico.
   ---
   ```

3. O corpo com passos numerados, o formato da resposta e regras do que não fazer.
4. Teste com três pedidos reais e ajuste a `description` até a skill ser carregada só quando deve.

As skills deste diretório são texto livre, sob a mesma licença MIT do repositório.
