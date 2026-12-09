---
name: depurar-erro
description: Diagnostica um erro ou comportamento inesperado de forma metódica (reproduzir, isolar, hipótese, corrigir, provar). Use quando o usuário trouxer um traceback, um teste que falha ou um “não funciona”.
---

# Depurar um erro

Não saia editando. Siga a ordem.

## Passos

1. **Reproduza.** Obtenha o comando exato que falha e rode-o. Sem reprodução, você está chutando. Se não conseguir reproduzir, diga isso e peça mais dados.
2. **Leia o erro inteiro.** A causa costuma estar na **primeira** linha do projeto no traceback, não na última linha de uma biblioteca.
3. **Isole.** Reduza até o menor caso que ainda falha (menos dados, menos código). Use busca binária: desligue metade, veja se o erro continua.
4. **Formule hipóteses** (2 ou 3) e ordene pela probabilidade. Para cada uma, diga que observação a confirmaria ou derrubaria.
5. **Teste a hipótese mais barata primeiro**, com `print`, `breakpoint()` ou um teste pequeno. Observe, não assuma.
6. **Corrija a causa**, e não o sintoma. Evite `try/except` que engole o erro.
7. **Prove.** Rode o caso original e a suíte de testes. Se possível, adicione um teste que falhava antes da correção.

## Perguntas úteis

- O que mudou desde a última vez que funcionou? (`git log`, `git bisect`)
- Funciona em outra máquina ou versão? (ambiente, dependências)
- Os dados reais têm algo que os de teste não têm? (vazio, acentos, tamanho)

## Formato da resposta

1. **Causa** em uma ou duas frases.
2. **Evidência** (o que foi observado).
3. **Correção** (o diff mínimo).
4. **Como foi verificado** (comandos e resultado).
5. **Risco restante**, se houver.

## Regras

- Uma mudança por vez, para saber o que funcionou.
- Nunca declare “resolvido” sem rodar de novo o caso que falhava.
- Se a causa raiz estiver fora do seu alcance (serviço externo, permissão), diga qual é e o que o usuário precisa fazer.
