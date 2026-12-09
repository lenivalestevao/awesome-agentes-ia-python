# O laço do agente e como projetar ferramentas

O laço é simples. O que separa um agente bom de um ruim quase sempre está nas **ferramentas** e no **contexto** que o modelo enxerga.

## Escrevendo uma ferramenta que o modelo usa bem

Uma ferramenta tem três partes visíveis para o modelo: nome, descrição e esquema dos argumentos. Tudo o mais é invisível para ele.

### Nome
Verbo + objeto, em minúsculas: `buscar_catalogo`, `ler_arquivo`. Evite nomes genéricos como `fazer` ou `processar`.

### Descrição
Diga **o que faz**, **quando usar** e **o que devolve**. Compare:

| Ruim | Bom |
|---|---|
| `Busca coisas` | `Busca projetos no catálogo por palavra (nome, descrição ou categoria). Devolve até 8 linhas.` |

### Argumentos
Poucos, com tipos simples e nomes claros. No miniagente o esquema sai das anotações de tipo:

```python
@ferramentas.registrar
def buscar_catalogo(termo: str) -> str:
    """Busca projetos no catálogo por palavra (nome, descrição ou categoria)."""
```

## Devolva texto útil, inclusive nos erros

O resultado da ferramenta volta ao modelo. Se algo falhar, devolva uma mensagem que ajude a **corrigir**, em vez de lançar exceção:

- Ruim: `erro 500`
- Bom: `erro: arquivo não encontrado. Os arquivos disponíveis em docs/ são: trilhas.md`

O miniagente captura qualquer exceção da ferramenta e a transforma em texto, para o laço seguir.

## Limite o tamanho da saída

Uma ferramenta que devolve 200 mil caracteres estoura o contexto e custa caro. Corte, resuma ou pagine. No exemplo, `ler_arquivo` devolve no máximo 6000 caracteres.

## Contexto: o que o modelo enxerga

A cada volta o modelo recebe o histórico inteiro. Isso tem três consequências:

1. **Custo cresce a cada passo**, porque o histórico é reenviado.
2. **Lixo no histórico atrapalha.** Resultados enormes e irrelevantes diluem a atenção do modelo.
3. **Instruções importantes devem ficar no início** (prompt de sistema) e ser curtas.

Práticas que ajudam: resumir resultados longos antes de devolver, limpar o histórico entre tarefas e guardar notas em arquivo quando a tarefa for comprida.

## Paralelismo

Modelos modernos podem pedir **várias ferramentas na mesma volta**. Trate `chamadas` como lista (o miniagente faz isso). Se as chamadas forem independentes, execute-as em paralelo com `concurrent.futures`; se uma depende da outra, o modelo pedirá na volta seguinte.

## Condições de parada

Sempre defina mais de uma:

- resposta final do modelo;
- `limite_passos` (o padrão do miniagente é 8);
- orçamento de tokens ou de tempo;
- pedido de aprovação humana antes de ações perigosas (veja [segurança](06-seguranca-e-permissoes.md)).

## Checklist antes de colocar em produção

- [ ] Cada ferramenta tem descrição que um colega novo entenderia.
- [ ] Erros voltam como texto acionável.
- [ ] Saídas têm tamanho máximo.
- [ ] Existe limite de passos e de custo.
- [ ] Cada passo é registrado (ferramenta, argumentos, resultado, tempo).
- [ ] Há testes das ferramentas sem o modelo (elas são funções comuns!).

Continue em [MCP na prática](03-mcp-na-pratica.md).
