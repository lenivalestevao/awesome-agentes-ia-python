---
name: escrever-commit-e-pr
description: Escreve mensagens de commit e descrições de pull request claras a partir do diff. Use quando o usuário pedir para commitar, resumir mudanças ou abrir um PR.
---

# Commits e pull requests

## Passos

1. **Leia o que mudou de verdade**: `git status` e `git diff` (inclua o que está em staging). Descreva o diff, e não a sua lembrança da conversa.
2. **Separe mudanças não relacionadas** em commits diferentes. Um commit, uma ideia.
3. **Escreva a mensagem do commit:**
   - Linha de título com até ~60 caracteres, no imperativo: “Adiciona validação de CEP”.
   - Linha em branco.
   - Corpo (se precisar): **por que** a mudança existe, e não linha a linha do que foi feito.
4. **Antes de commitar**, confira que não há segredos, arquivos temporários ou grandes demais no staging.
5. **Para o PR**, escreva a descrição abaixo.

## Modelo de descrição do PR

```markdown
## O que muda
Uma ou duas frases.

## Por quê
O problema ou a necessidade.

## Como testar
1. Comando ou passos exatos.
2. O que deve acontecer.

## Riscos e pontos de atenção
O que o revisor deve olhar com mais cuidado. Compatibilidade, migrações.
```

## Regras

- Não diga “corrige tudo” nem “melhorias gerais”. Seja específico.
- Não afirme que testou se não rodou os testes. Cite o comando e o resultado.
- Respeite o padrão de mensagens que o repositório já usa (veja `git log --oneline`).
- Só faça `git push` ou abra o PR se o usuário pediu.
- Atribuição e co-autoria seguem o que o usuário ou o projeto determinar. Não acrescente linhas que ninguém pediu.
