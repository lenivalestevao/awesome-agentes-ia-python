# Saídas estruturadas e validação

Texto livre é ótimo para pessoas e péssimo para programas. Quando o resultado do modelo alimenta código (um banco, uma API, outro agente), peça **dados estruturados** e **valide** antes de usar.

## Por que validar

O modelo pode devolver JSON com vírgula sobrando, campo faltando, número como texto ou um valor que não existe na sua lista. Se você confia sem checar, o erro aparece longe de onde nasceu.

## Três níveis de garantia

| Nível | Como | Garantia |
|---|---|---|
| 1. Pedir no prompt | “Responda só com JSON neste formato...” | Fraca: funciona quase sempre |
| 2. Esquema na API | Muitos provedores aceitam um esquema JSON e forçam a forma | Forte na forma, não no conteúdo |
| 3. Validação no seu código | Checar tipos, intervalos e regras de negócio | A que importa |

Use os três: peça bem, force a forma quando der e **sempre** valide.

## Um validador sem dependências

```python
import json

ESQUEMA = {"categoria": str, "urgencia": int, "resumo": str}
CATEGORIAS = {"cobranca", "tecnico", "outro"}

def validar(texto: str) -> dict:
    dados = json.loads(texto)  # levanta erro se não for JSON
    for campo, tipo in ESQUEMA.items():
        if not isinstance(dados.get(campo), tipo):
            raise ValueError(f"campo inválido ou ausente: {campo}")
    if dados["categoria"] not in CATEGORIAS:
        raise ValueError(f"categoria desconhecida: {dados['categoria']}")
    if not 1 <= dados["urgencia"] <= 5:
        raise ValueError("urgencia fora de 1 a 5")
    return dados
```

Para esquemas maiores, use **pydantic** ou **instructor** (veja o [catálogo](../README.md#catálogo)): você declara a classe e eles validam e tentam de novo.

## O padrão “tentar de novo com o erro”

Quando a validação falha, **devolva o erro ao modelo** e peça correção. Normalmente uma tentativa resolve.

```python
for tentativa in range(3):
    texto = modelo(prompt + erro_anterior)
    try:
        return validar(texto)
    except (ValueError, json.JSONDecodeError) as e:
        erro_anterior = f"\n\nSua resposta anterior foi recusada: {e}. Corrija."
raise RuntimeError("não consegui uma saída válida em 3 tentativas")
```

Sempre com **limite de tentativas**.

## Dicas de esquema

- Prefira **listas fechadas** (enumerações) a texto livre quando existir um conjunto conhecido.
- Campos opcionais devem ser explícitos: aceite `null`, e não “campo ausente”.
- Peça o **motivo** em um campo separado (`justificativa`), para auditar sem poluir os outros.
- Datas em um formato só (ISO 8601). Valores em unidade fixa.
- Evite esquemas profundos. Muitos níveis aumentam os erros.

## As ferramentas já são saída estruturada

O uso de ferramentas é, por dentro, o mesmo mecanismo: o modelo devolve o **nome** e os **argumentos** conforme o esquema. Se você só quer dados estruturados, pode definir uma ferramenta “registrar_resultado” e ler os argumentos dela.

Continue em [Agentes de código](12-agentes-de-codigo.md).
