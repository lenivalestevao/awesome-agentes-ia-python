---
name: revisar-pull-request
description: Revisa um pull request ou diff e entrega achados priorizados (bugs, segurança, testes, clareza). Use quando o usuário pedir para revisar código, um PR ou um diff.
---

# Revisar pull request

## Passos

1. **Entenda a intenção.** Leia o título, a descrição e os commits. Em uma frase, diga o que a mudança quer fazer. Se não der para dizer, pergunte.
2. **Veja o tamanho.** Liste os arquivos alterados. Se passar de ~400 linhas, avise que a revisão será por partes e comece pelo núcleo da mudança.
3. **Leia o diff com três perguntas:**
   - Isto faz o que a descrição diz?
   - O que pode quebrar? (bordas, nulos, concorrência, compatibilidade)
   - Como eu saberia que está certo? (testes)
4. **Confira segurança.** Entradas externas validadas? Segredos no código? Consultas montadas por concatenação? Permissões ampliadas sem necessidade?
5. **Confira testes.** Existem testes para o comportamento novo e para os casos de erro? Eles falhariam sem a mudança?
6. **Rode o que puder.** Se houver testes e linter, execute-os e cite o resultado real.

## Formato da resposta

Agrupe por severidade e seja específico (arquivo e linha):

- **Bloqueia** (bug, falha de segurança, perda de dados)
- **Deveria corrigir** (lógica frágil, teste ausente)
- **Sugestão** (clareza, nomes, simplificação)
- **Bom** (reconheça o que está bem feito, em uma linha)

Para cada achado: o problema, por que importa e uma correção proposta.

## Regras

- Não reescreva o PR inteiro. Comente a mudança que existe.
- Não invente problemas para parecer rigoroso. Se está bom, diga que está bom.
- Separe fato de opinião: “isto lança exceção se a lista for vazia” é fato; “eu preferiria outro nome” é sugestão.
