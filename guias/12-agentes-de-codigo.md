# Agentes de código

Agentes que escrevem e alteram código são dos mais úteis hoje, porque código tem algo raro: um **verificador barato**. Os testes dizem se funcionou.

## O ciclo que funciona

```text
entender -> planejar -> editar -> rodar testes -> ler falhas -> corrigir -> repetir até passar
```

Tudo gira em torno do **rodar testes**. Sem eles, o agente não sabe se acertou e você também não.

## Ferramentas mínimas de um agente de código

| Ferramenta | Para quê | Cuidado |
|---|---|---|
| `ler_arquivo` | Entender o código | Limitar tamanho; preso à pasta do projeto |
| `buscar` (grep) | Achar onde algo é usado | Limitar número de resultados |
| `editar_arquivo` | Mudar trechos | Prefira trocar um trecho exato a reescrever o arquivo |
| `rodar_comando` | Testes, linter, build | Lista de comandos permitidos, tempo máximo, sem rede |

O miniagente já traz a leitura segura. Veja como estender em [miniagente/ferramentas_padrao.py](../miniagente/ferramentas_padrao.py).

## Edição por trecho, não por arquivo inteiro

Pedir ao modelo para reescrever um arquivo de 800 linhas para mudar 3 é caro e perigoso: ele pode alterar partes que não deveria. Melhor uma ferramenta de **substituição exata**:

```python
@ferramentas.registrar
def substituir(caminho: str, antigo: str, novo: str) -> str:
    """Troca um trecho exato por outro em um arquivo do projeto."""
    arquivo = (RAIZ / caminho).resolve()
    if RAIZ.resolve() not in arquivo.parents:
        return "erro: caminho fora do projeto"
    texto = arquivo.read_text(encoding="utf-8")
    if texto.count(antigo) != 1:
        return f"erro: o trecho aparece {texto.count(antigo)} vezes; precisa aparecer 1"
    arquivo.write_text(texto.replace(antigo, novo), encoding="utf-8")
    return "ok"
```

Exigir que o trecho apareça **uma vez** evita editar o lugar errado.

## Rodar comandos com segurança

- **Lista de permissão**: só `python -m unittest`, `ruff`, `git diff`. Nada de shell livre.
- **Sem shell**: use `subprocess.run([...], shell=False)` com lista de argumentos.
- **Tempo máximo** e **tamanho máximo** de saída.
- **Ambiente isolado** (contêiner) quando o código gerado for executado. Veja o [guia de segurança](06-seguranca-e-permissoes.md).

## Contexto de código

O modelo não precisa do repositório inteiro. Dê um **mapa**: árvore de pastas, arquivos-chave e onde ficam os testes. Deixe que ele busque e leia o resto sob demanda. O arquivo [AGENTS.md](../AGENTS.md) deste repositório é um exemplo de mapa curto.

## Padrões que dão certo

1. **Teste primeiro** para bugs: escreva um teste que falha, depois corrija. O agente tem um alvo claro.
2. **Passos pequenos**: um commit por mudança lógica.
3. **Revisar o diff** antes de aceitar. Veja a skill [revisar-pull-request](../skills/revisar-pull-request/SKILL.md).
4. **Limite de tentativas**: depois de 3 falhas iguais, o agente deve parar e explicar o que tentou.

## Falhas típicas

- **Fazer o teste passar do jeito errado**: apagar o teste, enfraquecê-lo ou fixar o resultado no código. Instrua: “nunca altere testes para passar; se o teste estiver errado, explique”.
- **Mudanças fora do escopo**: refatorar o que ninguém pediu. Peça diff mínimo.
- **Dependência inventada**: importar uma biblioteca que não existe. Rodar os testes pega isso.
- **Loop sem fim** corrigindo o mesmo erro. Use limite de passos.

## Como medir

Monte tarefas pequenas com testes ocultos (bugs reais do seu projeto, já corrigidos) e conte quantas o agente resolve. É a mesma ideia do [guia de avaliação](05-avaliacao-de-agentes.md).

Continue em [Multiagentes](13-multiagentes.md).
