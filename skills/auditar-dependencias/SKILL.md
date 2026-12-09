---
name: auditar-dependencias
description: Audita as dependências de um projeto Python ou Node (versões antigas, vulneráveis, sem uso, licenças) e propomos atualizações seguras. Use quando o usuário pedir para atualizar, limpar ou checar a segurança das dependências.
---

# Auditar dependências

## Passos

1. **Inventarie.** Leia `requirements*.txt`, `pyproject.toml` ou `package.json` e os arquivos de trava. Liste cada dependência, a versão pedida e a instalada.
2. **Separe diretas de transitivas.** Foque nas diretas: são as que você escolhe.
3. **Cheque o que está desatualizado e vulnerável**, usando as ferramentas do projeto (`pip list --outdated`, `pip-audit`, `npm outdated`, `npm audit`), se estiverem disponíveis. Se não houver acesso à rede, diga que não pôde checar vulnerabilidades e não as invente.
4. **Procure dependências sem uso.** Busque os imports no código para cada pacote. Marque como “provável sem uso”, e não como certeza (há plugins carregados por nome).
5. **Confira licenças** das diretas e avise sobre as incompatíveis com o projeto.
6. **Proponha atualizações em lotes**, do menor risco ao maior: correções de segurança, depois versões de correção (patch), depois menores, e por fim as maiores (major), lendo o aviso de mudanças incompatíveis.
7. **Teste a cada lote.** Atualize, rode a suíte, só então avance.

## Formato da resposta

Tabela com: pacote, versão atual, versão alvo, tipo de salto, motivo, risco. Depois, a ordem dos lotes.

## Regras

- Nunca atualize tudo de uma vez.
- Mantenha o arquivo de trava coerente com o de requisitos.
- Não remova uma dependência sem testar. Se estiver em dúvida, pergunte.
- Prefira reduzir dependências: uma a menos é uma superfície de ataque a menos.
