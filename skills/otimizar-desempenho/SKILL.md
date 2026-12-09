---
name: otimizar-desempenho
description: Encontra e corrige gargalos de desempenho medindo antes de mexer (perfil, tempo, memória). Use quando o usuário disser que algo está lento, consome muita memória ou pedir para otimizar.
---

# Otimizar desempenho

Regra número um: **não otimize no escuro.** A parte lenta quase nunca é a que parece.

## Passos

1. **Defina a meta.** “Mais rápido” não serve. Qual operação, com que dados, em quanto tempo? Ex.: “exportar 100 mil linhas em menos de 5 s”.
2. **Crie um caso reproduzível** com dados do tamanho real e meça o tempo base. Rode mais de uma vez e use a mediana.
3. **Perfile.** Em Python: `python -m cProfile -s cumtime script.py`, `timeit` para trechos pequenos, `tracemalloc` para memória. Descubra onde o tempo **realmente** vai.
4. **Ataque o maior item primeiro.** Pergunte, nesta ordem:
   1. Dá para **não fazer** o trabalho? (cache, evitar repetição)
   2. Dá para fazer **menos vezes**? (consulta em lote em vez de uma por item, tirar cálculo de dentro de laço)
   3. Dá para usar **estrutura melhor**? (conjunto em vez de lista para busca, dicionário, `join` em vez de concatenar texto em laço)
   4. Só depois: paralelismo ou reescrever em algo mais rápido.
5. **Mude uma coisa por vez** e meça de novo. Mantenha apenas o que melhora de forma mensurável.
6. **Confirme que o resultado continua correto** (testes) e que a memória não piorou.

## Armadilhas comuns

- Consultas N+1 ao banco de dados.
- Ler arquivos ou chamar a rede dentro de laços.
- Copiar listas grandes sem necessidade.
- Expressões regulares com retrocesso excessivo.
- Otimizar código que roda uma vez por dia.

## Formato da resposta

Meta, medição inicial, onde estava o gargalo (com o número do perfil), o que mudou, medição final, e o que **não** foi otimizado e por quê.

## Regras

- Sem números, sem afirmação de melhoria.
- Não sacrifique a clareza por ganhos pequenos. Documente truques não óbvios.
- Cuidado com micro-otimizações: o ganho costuma ser desprezível perto de uma mudança de algoritmo.
