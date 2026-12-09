# Claude Code no dia a dia

O **Claude Code** é um agente de programação que roda no terminal, lê o seu repositório, edita arquivos e executa comandos. Este guia reúne hábitos que fazem diferença. Para instalação e detalhes atuais, siga a documentação oficial em [anthropics/claude-code](https://github.com/anthropics/claude-code), porque comandos e opções mudam.

## 1. Deixe o projeto explicado: CLAUDE.md

O arquivo `CLAUDE.md` na raiz é lido no começo de cada sessão. Escreva nele o que um colega novo precisaria saber:

- como rodar os testes e o linter;
- estrutura de pastas e convenções de código;
- o que **não** fazer (ex.: não editar arquivos gerados).

Mantenha curto. Instruções demais se perdem. Este repositório usa o [AGENTS.md](../AGENTS.md) com o mesmo propósito.

## 2. Peça com critério de pronto

Compare:

- Fraco: “melhora o login”.
- Forte: “o login deve bloquear após 5 tentativas erradas; adicione testes; rode `python -m unittest` até passar”.

Quando existe um jeito de o agente **verificar o próprio trabalho**, a qualidade sobe muito.

## 3. Explore, planeje, depois execute

Em tarefas grandes, peça primeiro para **ler o código e propor um plano**, sem editar nada. Revise o plano, corrija o rumo e só então autorize as mudanças. É mais barato corrigir um plano que um diff de 40 arquivos.

## 4. Sessões curtas e focadas

Contexto longo fica caro e confuso. Uma tarefa por sessão. Ao mudar de assunto, comece uma sessão nova em vez de arrastar o histórico.

## 5. Permissões sob controle

O Claude Code pede aprovação para ações sensíveis. Libere de forma específica o que é seguro e repetitivo (rodar testes, ler arquivos) e mantenha a aprovação para o resto. Veja o [guia de segurança](06-seguranca-e-permissoes.md).

## 6. Skills: ensine uma vez, reutilize sempre

Uma **skill** é uma pasta com um arquivo `SKILL.md` (e, se quiser, scripts e modelos) que descreve **como fazer um tipo de tarefa**. O agente lê a descrição e carrega a skill quando ela se aplica.

Neste repositório há catorze skills originais prontas para copiar: veja [skills/](../skills/README.md).

Boa descrição de skill:

- diz **quando usar** (os gatilhos);
- é curta e concreta;
- o corpo traz passos numerados e critérios de “pronto”.

## 7. Hooks e automação

**Hooks** rodam comandos seus em momentos fixos (antes ou depois de uma ferramenta, ao terminar uma tarefa). Usos comuns: formatar o código após cada edição, bloquear comandos perigosos, avisar quando terminar.

## 8. Ligue ferramentas externas com MCP

Servidores MCP dão ao Claude Code acesso a bancos, trackers e APIs. Experimente o servidor deste repositório ([guia 3](03-mcp-na-pratica.md)):

```bash
claude mcp add catalogo-agentes -- python servidor_mcp/servidor_catalogo.py
```

## 9. Automatize com o SDK

Para rodar o Claude Code dentro de scripts e pipelines, use o **claude-agent-sdk-python** (no [catálogo](../README.md#catálogo)). Você controla ferramentas permitidas, diretório de trabalho e recebe os resultados como objetos Python.

## 10. Revise sempre

O agente erra com confiança. Leia o diff, rode os testes você mesmo e use controle de versão: commits pequenos permitem desfazer facilmente.

## Resumo em uma linha por hábito

| Hábito | Ganho |
|---|---|
| CLAUDE.md curto | O agente já começa sabendo as regras |
| Critério de pronto | O agente se corrige sozinho |
| Planejar antes | Menos retrabalho |
| Sessão por tarefa | Menos custo e confusão |
| Skills | Padroniza o que se repete |
| Revisar o diff | Nada sobe sem você ver |

Volte ao [índice dos guias](README.md).
