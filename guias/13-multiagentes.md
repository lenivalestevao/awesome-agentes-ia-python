# Multiagentes na prática

Ver vários agentes conversando é chamativo, mas a pergunta certa é: **isso resolve algo que um agente só não resolve?** Muitas vezes não. Use multiagentes quando houver motivo claro.

## Motivos bons

1. **Contexto limpo.** Cada subagente começa sem o histórico inchado e devolve só um resumo. Ideal para pesquisa ampla.
2. **Paralelismo.** Partes independentes rodam ao mesmo tempo.
3. **Especialização.** Prompts e ferramentas diferentes por função (um que lê, um que escreve, um que revisa).
4. **Separação de permissões.** O agente que lê a web não tem acesso aos segredos; quem tem acesso não lê conteúdo externo (veja a tríade letal no [guia 6](06-seguranca-e-permissoes.md)).

## Motivos ruins

- “Parece mais inteligente.”
- Imitar uma equipe humana sem necessidade.
- Esconder um prompt confuso dividindo-o em três.

## Custo real

Cada agente a mais traz chamadas, tokens e pontos de falha. Pesquisas internas de empresas relatam que sistemas multiagente usam várias vezes mais tokens que um agente único, por isso são justificados quando o valor da tarefa compensa. Meça no seu caso.

## O padrão mais útil: orquestrador e subagentes

```python
def orquestrar(objetivo: str) -> str:
    plano = planejador.perguntar(f"Divida em subtarefas independentes: {objetivo}")
    resumos = []
    for tarefa in extrair_tarefas(plano):
        sub = Agente(provedor, ferramentas)      # contexto novo a cada subtarefa
        resumos.append(sub.perguntar(tarefa))
    return redator.perguntar(f"Junte em um relatório: {resumos}")
```

O ponto central: cada `Agente(...)` é uma instância nova do miniagente, com histórico próprio. Para rodar em paralelo, use `concurrent.futures.ThreadPoolExecutor`.

## Comunicação entre agentes

| Forma | Vantagem | Risco |
|---|---|---|
| **Resultado resumido** (retorno da função) | Simples e barato | Pode perder detalhe |
| **Arquivo compartilhado** | Dados grandes sem passar pelo contexto | Precisa de convenção de nomes e travas |
| **Quadro de tarefas** (lista com estado) | Coordena muitos agentes | Mais código para manter |

Peça que cada subagente devolva um **formato fixo** (veja [saídas estruturadas](11-saidas-estruturadas.md)): resultado, fontes, confiança e o que não conseguiu fazer.

## Armadilhas

- **Telefone sem fio**: informação se deforma a cada repasse. Passe fatos e fontes, não opiniões.
- **Trabalho duplicado**: sem divisão clara, dois agentes fazem a mesma coisa. Defina fronteiras.
- **Debate sem fim**: agentes que “discutem” sem critério de parada. Sempre limite as rodadas.
- **Erro em cascata**: um subagente erra e o orquestrador confia. O orquestrador deve **verificar** resultados críticos.
- **Depuração difícil**: sem rastreamento por agente, ninguém sabe quem errou ([guia 14](14-observabilidade.md)).

## Checklist

- [ ] Um agente só não resolve? Já testei?
- [ ] Cada subagente tem uma tarefa e um formato de resposta definidos.
- [ ] Há limite de rodadas, de custo e de tempo no conjunto.
- [ ] O orquestrador verifica o que é crítico.
- [ ] Cada agente tem o menor conjunto de ferramentas possível.

Veja os frameworks que implementam o padrão no [catálogo](../README.md#catálogo): **langgraph**, **crewAI**, **ag2**, **openai-agents-python** e **claude-agent-sdk-python**.

Continue em [Observabilidade](14-observabilidade.md).
