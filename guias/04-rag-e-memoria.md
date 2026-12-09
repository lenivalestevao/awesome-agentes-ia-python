# RAG e memória para agentes

O modelo só sabe o que aprendeu no treino e o que está na conversa. **RAG** (geração aumentada por recuperação) e **memória** são duas formas de colocar a informação certa na conversa na hora certa.

## RAG em cinco etapas

1. **Carregar**: ler os documentos (PDF, Markdown, páginas, tickets).
2. **Dividir (chunking)**: cortar em pedaços de tamanho útil, com um pouco de sobreposição.
3. **Indexar**: guardar cada pedaço de um jeito pesquisável (busca por palavras, vetores, ou os dois).
4. **Recuperar**: dada a pergunta, trazer os melhores pedaços.
5. **Responder**: colocar os pedaços no prompt e pedir resposta **citando a fonte**.

## Comece sem vetores

Muita gente pula direto para banco vetorial. Antes disso, tente **busca por palavras** (como a ferramenta `buscar_catalogo` deste repositório, ou BM25). Funciona bem quando a pergunta usa os mesmos termos dos documentos e é fácil de depurar.

Use **vetores (embeddings)** quando a pergunta e o texto dizem a mesma coisa com palavras diferentes. O ideal costuma ser **busca híbrida**: palavras + vetores, juntando os resultados.

## Tamanho dos pedaços

| Pedaço | Vantagem | Risco |
|---|---|---|
| Pequeno (200-400 palavras) | Preciso | Perde contexto |
| Grande (1000+ palavras) | Tem contexto | Dilui a relevância e gasta tokens |

Um bom ponto de partida: 300 a 500 palavras, 10 a 15% de sobreposição, respeitando títulos e parágrafos. **Meça** com perguntas reais antes de ajustar.

## Como saber se o RAG funciona

Separe em duas perguntas:

- **A recuperação trouxe o pedaço certo?** Monte 20 perguntas com a resposta e o documento esperado, e conte quantas vezes o pedaço certo está entre os 5 primeiros.
- **A resposta usou o pedaço corretamente?** Verifique se a resposta está apoiada no texto recuperado e se não inventou nada.

Se a primeira pergunta falha, mexa em chunking, busca e metadados. Se só a segunda falha, mexa no prompt.

## Memória de agentes

| Tipo | O que guarda | Como |
|---|---|---|
| **Curto prazo** | A conversa atual | Lista de mensagens (o `Agente.mensagens` do miniagente) |
| **Resumo** | Conversas longas condensadas | Pedir ao modelo um resumo e substituir o histórico antigo |
| **Fatos** | Preferências e dados do usuário | Notas curtas em arquivo ou banco, lidas no início |
| **Episódica** | O que aconteceu em tarefas passadas | Registro de execuções pesquisável |

Regras práticas:

- Guarde **fatos curtos e verificáveis**, não transcrições.
- Permita **ver, editar e apagar** a memória. Memória que o usuário não controla vira problema de privacidade.
- Memorize só o que será útil depois. Quanto mais lixo, pior a recuperação.
- Cuidado com memórias desatualizadas: guarde a data e revise.

Ferramentas do ecossistema (todas no [catálogo](../README.md#catálogo)): **llama_index** e **haystack** para pipelines de RAG, **mem0** para memória persistente, **instructor** para saídas estruturadas.

Continue em [Avaliação de agentes](05-avaliacao-de-agentes.md).
