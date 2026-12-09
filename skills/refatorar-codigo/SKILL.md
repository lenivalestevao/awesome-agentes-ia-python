---
name: refatorar-codigo
description: Refatora código para ficar mais claro sem mudar o comportamento, em passos pequenos protegidos por testes. Use quando o usuário pedir para limpar, simplificar, dividir funções ou reorganizar código.
---

# Refatorar código

Refatorar é mudar a **estrutura** sem mudar o **comportamento**. Se o comportamento mudar, deixou de ser refatoração.

## Passos

1. **Garanta uma rede de segurança.** Rode os testes. Se não existem testes para o trecho, escreva testes de caracterização (que registram o que o código faz hoje) antes de mexer.
2. **Defina o alvo.** O que incomoda? Função longa, nome confuso, duplicação, muitos parâmetros, condicionais aninhadas. Foque em um problema por vez.
3. **Faça passos pequenos**, rodando os testes a cada um:
   - renomear para o que a coisa **é**;
   - extrair trecho para função com nome que explica a intenção;
   - substituir condicionais aninhadas por retornos antecipados;
   - remover duplicação (só depois da terceira repetição);
   - eliminar código morto.
4. **Confira o diff.** Ele deve mostrar mudanças de forma, e não de lógica.
5. **Entregue em commits separados** dos de mudança de comportamento.

## Quando parar

- Os testes falham e você não sabe por quê: volte um passo.
- A refatoração pede mudar interfaces usadas por muita gente: pare e proponha um plano.
- O código ficou mais claro. Não continue por gosto.

## Regras

- Nunca misture refatoração com correção de bug ou funcionalidade nova no mesmo passo.
- Não altere testes existentes para fazer a refatoração passar.
- Se achar um bug no caminho, anote e reporte; não o corrija escondido.
- Não troque estilo (aspas, formatação) em arquivos inteiros: gera ruído no diff.
