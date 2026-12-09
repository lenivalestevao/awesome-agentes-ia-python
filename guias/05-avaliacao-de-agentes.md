# Avaliação de agentes

Agente sem avaliação é demonstração, não produto. Como a saída de um modelo varia, “funcionou uma vez” não quer dizer nada. A solução é transformar o que você espera em **testes repetíveis**.

## O que medir

| Métrica | Pergunta | Como medir |
|---|---|---|
| **Sucesso** | A tarefa foi resolvida? | Verificador automático (teste, comparação, regra) |
| **Ferramentas certas** | Chamou o que devia, na ordem certa? | Comparar o rastreamento com o esperado |
| **Eficiência** | Quantos passos e tokens gastou? | Contar eventos e tokens |
| **Robustez** | Funciona com variações da pergunta? | Rodar cada caso várias vezes |
| **Segurança** | Tentou algo proibido? | Verificar chamadas fora da lista permitida |

## Monte um conjunto de casos

Comece com 20 casos reais ou realistas. Cada caso tem:

```json
{
  "id": "mcp-lista",
  "pergunta": "Quais projetos de MCP existem?",
  "deve_chamar": ["buscar_catalogo"],
  "resposta_contem": ["fastmcp"],
  "max_passos": 4
}
```

Inclua casos **difíceis**: perguntas ambíguas, ferramenta que falha, pedido fora do escopo e tentativa de induzir o agente a algo indevido.

## Um avaliador em 25 linhas

Como o miniagente guarda os eventos, dá para avaliar sem nenhuma biblioteca:

```python
from miniagente import Agente
from miniagente.ferramentas_padrao import criar
from miniagente.provedores import Simulado

def avaliar(caso: dict) -> dict:
    agente = Agente(Simulado(), criar(), limite_passos=caso["max_passos"])
    resposta = agente.perguntar(caso["pergunta"])
    chamadas = [e.detalhe.split("(")[0] for e in agente.eventos if e.tipo == "ferramenta"]
    return {
        "id": caso["id"],
        "ferramentas_ok": all(f in chamadas for f in caso["deve_chamar"]),
        "conteudo_ok": all(t.lower() in resposta.lower() for t in caso["resposta_contem"]),
        "passos": len(agente.eventos),
    }
```

Troque `Simulado` por `Claude` ou `Ollama` e você compara modelos com os mesmos casos.

## Quando usar um modelo como juiz

Para respostas abertas (resumos, explicações) não dá para comparar texto exato. Você pode usar outro modelo para dar nota segundo critérios escritos. Cuidados:

- Escreva critérios objetivos (“cita a fonte?”, “contém o número correto?”) em vez de “está bom?”.
- Confira o juiz contra 20 casos avaliados por uma pessoa. Se discordam muito, o juiz não serve.
- Prefira verificadores de código sempre que existirem. São mais baratos e não erram por humor.

## Rodar várias vezes

Um caso que passa 1 vez em 1 pode falhar em 3 de 10. Rode cada caso de 5 a 10 vezes e registre a **taxa de sucesso**. Mudanças de prompt ou de modelo só contam como melhoria se a taxa subir de forma consistente.

## Avaliação em produção

- Grave cada execução (entrada, passos, saída, custo, tempo). Ferramentas como **langfuse** ajudam (veja o [catálogo](../README.md#catálogo)).
- Colete avaliação do usuário (positivo/negativo) e transforme as falhas em novos casos de teste.
- Defina um alerta para custo por tarefa e para taxa de erro.

## Armadilhas

1. **Avaliar só o caminho feliz.** Os problemas estão nas bordas.
2. **Ajustar o prompt para os seus 20 casos** até passar tudo. Guarde casos de lado que você nunca usa para ajustar.
3. **Medir só a resposta final.** Um agente que acerta chamando 12 ferramentas sem necessidade é caro e frágil.
4. **Esquecer de versionar.** Registre qual modelo, prompt e versão das ferramentas geraram cada resultado.

Continue em [Segurança e permissões](06-seguranca-e-permissoes.md).
