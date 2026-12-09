# Observabilidade e depuração de agentes

Um agente falha de formas estranhas: escolhe a ferramenta errada, entra em laço, ignora uma instrução. Sem **registro de cada passo**, você só vê o resultado final e não sabe por quê.

## O que registrar

Por execução (um “traço”):

| Campo | Para quê |
|---|---|
| id da execução e hora | Achar depois |
| modelo, versão do prompt, versão das ferramentas | Saber o que gerou o resultado |
| pergunta e resposta final | Contexto |
| cada passo: ferramenta, argumentos, resultado, tempo | Depurar |
| tokens de entrada e saída por chamada | Custo |
| erros e novas tentativas | Confiabilidade |

## Registro em JSON Lines

Uma linha por evento é simples, fácil de buscar e de enviar para qualquer ferramenta depois. O miniagente já entrega os eventos; basta gravar:

```python
import json, time, uuid

def gravador(caminho: str):
    execucao = uuid.uuid4().hex[:8]
    def gravar(evento):
        linha = {"execucao": execucao, "hora": time.time(), "tipo": evento.tipo,
                 "detalhe": evento.detalhe, "segundos": round(evento.segundos, 3)}
        with open(caminho, "a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    return gravar

agente = Agente(provedor, ferramentas, ao_evento=gravador("execucoes.jsonl"))
```

O parâmetro `ao_evento` do [núcleo](../miniagente/nucleo.py) existe exatamente para isso.

## Cuidado com dados sensíveis

Logs viram um segundo banco de dados. **Não grave** senhas, chaves, documentos pessoais. Mascare antes de gravar e defina por quanto tempo guarda.

## Como depurar um comportamento ruim

1. **Ache o traço** da execução problemática.
2. **Localize o primeiro passo errado.** O erro final quase sempre nasce antes.
3. **Classifique a causa:**
   - ferramenta mal descrita (o modelo escolheu a errada)?
   - argumento ruim (o modelo mandou algo inválido)?
   - resultado ruim da ferramenta (devolveu lixo ou erro inútil)?
   - instrução ausente ou ambígua no prompt?
   - contexto demais ou de menos?
4. **Corrija a causa** (descrição, validação, mensagem de erro, prompt).
5. **Transforme em caso de teste** ([guia 5](05-avaliacao-de-agentes.md)). Falha corrigida que não vira teste volta.

## Métricas que valem um painel

- taxa de sucesso por tipo de tarefa;
- passos médios e percentil 95 (os piores casos);
- custo médio por tarefa ([guia 7](07-custos-e-desempenho.md));
- ferramentas mais chamadas e com mais erro;
- execuções que bateram o limite de passos.

Se uma ferramenta tem 30% de erro, o problema não é o modelo.

## Ferramentas prontas

Quando o volume crescer, use uma plataforma de observabilidade como **langfuse** (veja o [catálogo](../README.md#catálogo)), que guarda traços, custos e avaliações, e permite reproduzir execuções.

## Reproduzibilidade

Para reproduzir um erro, você precisa do **histórico completo** que o modelo recebeu naquela volta. Guarde as mensagens, não só os resumos. Modelos variam entre execuções, então rode o caso algumas vezes antes de concluir que corrigiu.

Continue em [Modelos locais com Ollama](15-modelos-locais.md).
