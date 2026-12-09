---
name: revisar-seguranca
description: Faz uma revisão de segurança de código (entradas não confiáveis, segredos, injeção, autenticação, dependências). Use quando o usuário pedir auditoria de segurança, análise de vulnerabilidades ou revisão de código sensível.
---

# Revisão de segurança

Objetivo: achar falhas **reais e exploráveis**, e não listar medos genéricos.

## Passos

1. **Mapeie a superfície.** Onde entram dados de fora? (rotas HTTP, formulários, arquivos, filas, argumentos de linha de comando, variáveis de ambiente.)
2. **Siga cada entrada até onde ela é usada.** Veja se passa por validação antes de chegar a: banco de dados, sistema de arquivos, comandos do sistema, HTML, desserialização, requisições de rede.
3. **Cheque as classes comuns:**
   - **Injeção**: SQL por concatenação, comandos de shell com texto do usuário, `eval`.
   - **Caminhos**: `../` em nomes de arquivo, falta de restrição a uma pasta.
   - **XSS**: texto do usuário colocado em HTML sem escapar.
   - **Autenticação e autorização**: rota sem verificação; usuário acessando dados de outro (troca de id).
   - **Segredos**: chaves e senhas no código, em logs ou no controle de versão.
   - **Criptografia**: algoritmos fracos, senhas sem hash adequado, números aleatórios previsíveis.
   - **Desserialização insegura** de dados não confiáveis.
   - **Dependências** com vulnerabilidades conhecidas (se houver ferramenta; sem rede, diga que não pôde checar).
4. **Para cada achado, prove.** Descreva uma entrada concreta que causa o problema. Sem prova, marque como “suspeita”.
5. **Proponha a correção** mais simples (consulta parametrizada, validação por lista de permissão, escape, `resolve()` com checagem de pasta).

## Formato

| Gravidade | Local | Problema | Como explorar | Correção |
|---|---|---|---|---|

Gravidade: **Crítica** (execução de código, vazamento de dados), **Alta**, **Média**, **Baixa**.

## Regras

- Trabalhe só no código que o usuário tem autorização para analisar.
- Não escreva código de ataque pronto: descreva a entrada que prova o problema.
- Não declare o código “seguro”. Diga o que foi verificado e o que ficou fora.
- Segredos encontrados: avise que devem ser **revogados e trocados**, não só removidos do código.
