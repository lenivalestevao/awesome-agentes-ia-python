---
name: migrar-versao
description: Planeja e executa a migração de uma biblioteca, framework ou linguagem para uma versão nova (por exemplo, atualizar a versão do Python ou trocar uma API obsoleta). Use quando o usuário pedir para atualizar, migrar ou remover avisos de deprecação.
---

# Migrar para uma versão nova

## Passos

1. **Leia o guia de migração oficial** da versão de destino e o registro de mudanças. Liste as quebras que se aplicam ao projeto. Se não tiver acesso à internet, diga e peça o texto.
2. **Fixe o ponto de partida.** Rode os testes na versão atual e registre o resultado. Sem um ponto de partida verde, você não sabe o que a migração quebrou.
3. **Levante o impacto.** Busque no código cada uso das APIs que mudaram. Conte as ocorrências e agrupe por tipo.
4. **Migre por camadas**, uma por vez, rodando os testes:
   1. configuração e dependências;
   2. mudanças automáticas (ferramentas de migração, `sed` seguro, linter com correção automática);
   3. mudanças manuais, de menor para maior risco;
   4. avisos de deprecação restantes.
5. **Se houver muitas ocorrências**, ofereça uma camada de compatibilidade temporária, com data para remover.
6. **Valide**: suíte de testes completa, execução real do programa e, se aplicável, teste de desempenho.
7. **Documente** o que mudou e como reverter.

## Formato do plano

| Mudança | Onde aparece | Ocorrências | Automática? | Risco |
|---|---|---|---|---|

## Regras

- Uma migração por commit (não junte com funcionalidades).
- Mantenha um jeito fácil de voltar atrás (branch, tag).
- Não suba duas versões grandes de uma vez: passe pela intermediária.
- Não confie só nos testes: se a cobertura é baixa, avise e liste o que ficou sem verificação.
