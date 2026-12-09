---
name: planejar-tarefa
description: Transforma um pedido grande ou vago em um plano com etapas pequenas, critérios de pronto e riscos, antes de qualquer edição. Use quando a tarefa envolver vários arquivos, for ambígua ou o usuário pedir um plano.
---

# Planejar uma tarefa

## Passos

1. **Reformule o objetivo** em uma frase e o resultado esperado em termos verificáveis. Se houver mais de uma interpretação razoável que mude o trabalho, faça **uma** pergunta curta.
2. **Explore sem editar.** Leia os arquivos relevantes, ache onde a mudança entra e como o projeto roda os testes. Anote o que descobriu.
3. **Divida em etapas pequenas**, cada uma entregável e testável sozinha. Regra: se uma etapa passa de uma hora de trabalho, divida de novo.
4. **Para cada etapa, escreva:**
   - o que muda (arquivos);
   - como saber que ficou pronto (comando ou observação);
   - o que pode dar errado.
5. **Ordene** para que o risco maior venha cedo e cada etapa deixe o projeto funcionando.
6. **Apresente o plano e espere aprovação** antes de executar, se a mudança for grande ou difícil de desfazer.

## Formato

```markdown
**Objetivo:** ...
**Pronto quando:** ...

1. [etapa] — arquivos: ... — verificação: ...
2. [etapa] — arquivos: ... — verificação: ...

**Riscos:** ...
**Fora de escopo:** ...
```

## Regras

- Planeje o suficiente para começar, e não o projeto inteiro em detalhe. Detalhe a etapa 1 e deixe as outras em linhas gerais.
- Liste o que **não** será feito. Evita crescer o escopo sem querer.
- Ao executar, marque cada etapa concluída e avise se o plano mudar.
