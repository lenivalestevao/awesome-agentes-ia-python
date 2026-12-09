---
name: avaliar-agente
description: Monta um conjunto de casos de teste e um avaliador para medir a qualidade de um agente ou prompt (sucesso, ferramentas certas, passos, custo). Use quando o usuário quiser comparar modelos ou prompts, ou saber se uma mudança melhorou o agente.
---

# Avaliar um agente

Sem medição, mudanças de prompt são palpite.

## Passos

1. **Defina “acertar”** em termos verificáveis: um valor esperado, uma ferramenta que deve ser chamada, um texto que deve aparecer, um teste que deve passar.
2. **Monte de 15 a 30 casos** vindos de uso real. Inclua:
   - casos comuns (maioria);
   - bordas e entradas ruins;
   - pedidos fora do escopo (o agente deve recusar ou encaminhar);
   - tentativas de injeção de prompt.
   Guarde cerca de 20% **de lado**, sem usá-los para ajustar o prompt.
3. **Escreva cada caso** como dados:
   ```json
   {"id": "c1", "pergunta": "...", "deve_chamar": ["ferramenta"], "resposta_contem": ["termo"], "max_passos": 4}
   ```
4. **Escreva o avaliador** (veja o exemplo no guia de avaliação do repositório). Prefira verificadores de código. Use modelo como juiz só para o que for aberto, com critérios escritos, e confira o juiz contra avaliação humana.
5. **Rode cada caso de 3 a 5 vezes** e calcule a **taxa de sucesso**, os passos médios e o custo.
6. **Compare** a versão nova com a anterior nos **mesmos casos**. Só declare melhora se for consistente.
7. **Leia as falhas**, uma a uma. Cada padrão de falha vira uma correção (descrição de ferramenta, prompt, validação) e um novo caso.

## Formato do relatório

| Versão | Sucesso | Ferramentas certas | Passos (média) | Custo por tarefa |
|---|---|---|---|---|

Depois: as 3 falhas mais comuns, com exemplos, e o que fazer.

## Regras

- Não ajuste o prompt para passar nos casos guardados.
- Registre modelo, versão do prompt e das ferramentas de cada rodada.
- Não conclua nada com menos de 3 execuções por caso.
- Reporte também o que o conjunto **não** cobre.
