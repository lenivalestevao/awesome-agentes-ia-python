# AGENTS.md

Orientações para agentes de IA que trabalham neste repositório.

## O que é
Catálogo em português de projetos de agentes de IA em Python, **só com links**, mais ferramentas em Python.

## Regras
- A fonte da verdade do catálogo é `catalogo/catalogo.json`. **Nunca edite a seção do catálogo no README à mão.**
- Depois de mudar o JSON, rode `python scripts/gerar_readme.py`.
- Cada item precisa de `repo` (`dono/nome`) e de uma `descricao` curta em português, escrita com as suas palavras.
- Não copie código, textos nem arquivos de terceiros para cá. Apenas links.
- Projetos arquivados levam `"arquivado": true`.

## Antes de entregar
```bash
python scripts/gerar_readme.py --check
python -m unittest discover -s tests
```

## Código
- `miniagente/` é o mini-framework (núcleo, provedores, ferramentas padrão); `exemplos/` tem os usos.
- Provedores de rede ficam testados com `_post` simulado: nunca chame a rede nos testes.

## Ferramentas usam só a biblioteca padrão
Não adicione dependências sem necessidade.
