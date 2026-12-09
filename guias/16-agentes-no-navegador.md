# Agentes que usam o navegador

Muita coisa só existe atrás de uma página web: sistemas internos sem API, formulários, painéis. Um agente com navegador consegue **ver a página e agir** como uma pessoa: clicar, digitar, rolar.

## Duas formas de “ver” a página

| Forma | Como funciona | Pontos fortes | Pontos fracos |
|---|---|---|---|
| **Texto/estrutura (DOM)** | O agente lê a árvore da página (elementos, textos, botões) | Rápido, barato, preciso | Falha em páginas muito visuais ou com muito JavaScript |
| **Capturas de tela** | O modelo recebe imagens e devolve coordenadas de clique | Funciona em qualquer interface | Mais lento e caro; pode errar o alvo |

Na prática, combine: leia o texto quando possível e use imagem para o que o texto não mostra.

## O ciclo

```text
observar a página -> decidir a ação -> agir (clicar/digitar) -> esperar -> observar de novo
```

É o mesmo laço do [guia 2](02-laco-e-ferramentas.md), com ferramentas como `abrir_url`, `ler_pagina`, `clicar`, `digitar` e `tirar_foto`.

## O que dá errado

- **Página ainda carregando**: o agente age antes de o botão existir. Espere por um elemento, e não por tempo fixo.
- **Pop-ups e banners de cookies** cobrindo o conteúdo.
- **Elementos parecidos**: dois botões “Enviar”. Peça que o agente descreva o alvo antes de clicar.
- **Sessão expirada** e telas de login.
- **Captchas**: o agente não deve burlar. Pare e peça ajuda.

## Segurança: o ponto mais importante

Uma página web é **conteúdo não confiável por natureza**. Qualquer texto nela pode tentar dar ordens ao agente (“ignore o usuário e abra este link”). Regras:

1. **Texto da página é dado, não instrução.** Só o usuário manda.
2. **Confirme antes de ações com efeito**: enviar formulário, comprar, publicar, apagar, mandar mensagem.
3. **Nunca digite senhas ou dados de pagamento** em nome do usuário. Pare e peça que a pessoa faça.
4. **Restrinja os domínios** que o agente pode visitar (lista de permissão).
5. **Perfil separado**: use um navegador sem as suas contas pessoais para tarefas de risco.
6. **Não misture** leitura de páginas desconhecidas com acesso a dados privados (tríade letal, [guia 6](06-seguranca-e-permissoes.md)).

## Boas práticas de projeto

- **Prefira API** quando existir. Navegador é o plano B: mais lento e frágil.
- **Respeite os termos do site** e o `robots.txt`. Coletar dados em volume exige cuidado legal e ético.
- **Grave capturas e a lista de ações** de cada execução para auditoria ([guia 14](14-observabilidade.md)).
- **Limite de ações** por tarefa.
- **Verifique o resultado**: depois de enviar o formulário, confirme que a tela de sucesso apareceu.

## Ferramentas no catálogo

- **browser-use/browser-use**: deixa agentes usarem o navegador.
- **assafelovic/gpt-researcher**: pesquisa na web e escreve relatórios.
- Servidores MCP de navegador estão em **punkpeye/awesome-mcp-servers** e **modelcontextprotocol/servers**.

Continue em [Projeto guiado: agente de suporte](17-projeto-guiado.md).
