# Relatório de avaliação — Chat Multi-Agente vs Golden Set

**Execução:** 7 de dezembro de 2026 · 52 perguntas · 13 collections temáticas · workflow n8n `agent-proxy` · modelo OpenAI.

## Resultado geral

| Classificação | Questões |
|---|---:|
| Correta | 34 |
| Parcial | 14 |
| Incorreta | 3 |
| Inconclusiva | 1 |

### Citações e links

| Situação da fonte | Questões |
|---|---:|
| chunk do golden set | 37 |
| sem fontes/citações retornadas | 6 |
| fontes retornadas, sem correspondência exata ao golden set | 3 |
| arquivo-fonte do golden set, chunk diferente | 6 |

Os links são apresentados como arquivo + `chunk_id`, conforme retornados pelo n8n. A correspondência foi conferida contra `chunk_ids_primarios`, `chunk_ids_relevantes` e `arquivos_fonte` do golden set. O CSV contém resposta integral, referências, citações, métricas de comparação e erros por pergunta.

## Resultado por collection

| Collection | Correta | Parcial | Incorreta | Inconclusiva |
|---|---:|---:|---:|---:|
| `cancer_esofago_group_00_barrett` | 4 | 0 | 0 | 0 |
| `cancer_esofago_group_01_apoptose` | 3 | 1 | 0 | 0 |
| `cancer_esofago_group_02_diagnostico` | 2 | 2 | 0 | 0 |
| `cancer_esofago_group_03_pre_textual` | 3 | 1 | 0 | 0 |
| `cancer_esofago_group_04_metodos` | 3 | 1 | 0 | 0 |
| `cancer_esofago_group_05_clinico` | 2 | 2 | 0 | 0 |
| `cancer_esofago_group_06_cirurgia` | 2 | 2 | 0 | 0 |
| `cancer_esofago_group_07_endoscopia` | 1 | 2 | 1 | 0 |
| `cancer_esofago_group_08_metodologia` | 2 | 2 | 0 | 0 |
| `cancer_esofago_group_09_funcional` | 3 | 1 | 0 | 0 |
| `cancer_esofago_group_10_estadiamento` | 3 | 0 | 0 | 1 |
| `cancer_esofago_group_11_epidemiologia` | 3 | 0 | 1 | 0 |
| `cancer_esofago_group_12_nutricao` | 3 | 0 | 1 | 0 |

## Casos para atenção

- **01-q2** (`cancer_esofago_group_01_apoptose`) — parcial; citação: sem fontes/citações retornadas. Conteúdo parcialmente alinhado à referência (cobertura textual 43%, numérica 100%); fontes não coincidem com os chunks/arquivos esperados. Resposta: - p53 mutante (oncoproteína detectada): 48,38% (cancer_esofago_corpus_v1_chunk_1792631555497; cancer_esofago_corpus_v1_chunk_1792631555052)   - p16 positivo: 16,12% (cancer_esofago_corpus_v1_chunk_1792631555497)
- **02-q1** (`cancer_esofago_group_02_diagnostico`) — parcial; citação: sem fontes/citações retornadas. Conteúdo parcialmente alinhado à referência (cobertura textual 42%, numérica 0%); fontes não coincidem com os chunks/arquivos esperados. Resposta: No estudo, o carcinoma de células escamosas foi o tipo mais frequente (~75%) (cancer_esofago_corpus_v1_chunk_1792625642094). O adenocarcinoma predominou no terço inferior do esôfago (cancer_esofago_corpus_v1_chunk_1792625987515).
- **04-q4** (`cancer_esofago_group_04_metodos`) — parcial; citação: sem fontes/citações retornadas. Conteúdo parcialmente alinhado à referência (cobertura textual 83%, numérica 100%); fontes não coincidem com os chunks/arquivos esperados. Resposta: Resumo dos métodos usados no plasma (trechos do estudo):  - MDA: dosagem baseada em Nielsen et al. (1997) por HPLC-UV. Procedimento: 100 µL de plasma + 700 µL de ácido ortofosfórico 1% (vortex 10 s); acrescentou-se 200 µL de TBA (42 mmol/L) (vortex 10 s); aquecimento em banho-maria a 100 °C por 60 m
- **06-q4** (`cancer_esofago_group_06_cirurgia`) — parcial; citação: sem fontes/citações retornadas. Conteúdo parcialmente alinhado à referência (cobertura textual 53%, numérica 67%); fontes não coincidem com os chunks/arquivos esperados. Resposta: - A incidência de fístulas reduziu para 7,69% ao passar a utilizar a parede posterior do estômago (cancer_esofago_corpus_v1_chunk_1792628144186).   - Mortalidade operatória: 15,71% (cancer_esofago_corpus_v1_chunk_1792628144186).   - Sobrevida em 5 anos: 13,5% (cancer_esofago_corpus_v1_chunk_17926281
- **07-q4** (`cancer_esofago_group_07_endoscopia`) — incorreta; citação: fontes retornadas, sem correspondência exata ao golden set. A resposta se absteve apesar de o golden set fornecer resposta e chunks de referência; não retornou fonte correspondente. Resposta: Não encontrei informação suficiente na coleção consultada para responder quantas lesões neoplásicas foram detectadas por endoscopia transnasal com Lugol nem para comparar luz branca (WLE) versus FICE nas lesões planas. [1] [2] [3] [4] [5]  Trechos relevantes encontrados (não respondem diretamente à 
- **10-q1** (`cancer_esofago_group_10_estadiamento`) — inconclusiva; citação: sem fontes/citações retornadas. Execução sem resposta válida: {
  "details": "HTTPConnectionPool(host='n8n', port=5678): Read timed out. (read timeout=120)",
  "error": "Timeout na conex\u00e3o com N8N: A requisi\u00e7\u00e3o demorou mais de 120 segundos.",
  "success": false
}
 Resposta: {   "details": "HTTPConnectionPool(host='n8n', port=5678): Read timed out. (read timeout=120)",   "error": "Timeout na conex\u00e3o com N8N: A requisi\u00e7\u00e3o demorou mais de 120 segundos.",   "success": false } 
- **11-q2** (`cancer_esofago_group_11_epidemiologia`) — incorreta; citação: fontes retornadas, sem correspondência exata ao golden set. Baixo alinhamento com a referência (cobertura textual 36%, numérica 0%); nenhum chunk/arquivo esperado foi citado. Resposta: A pesquisa mostra que, embora o Sudeste concentre o maior número de internações por neoplasia maligna de esôfago, o Norte e o Centro-Oeste registraram as maiores taxas de mortalidade entre as regiões. [1] [2]  A taxa média nacional apresentada no estudo foi de 15,93% (TOTAL). [2]
- **12-q3** (`cancer_esofago_group_12_nutricao`) — incorreta; citação: sem fontes/citações retornadas. A resposta se absteve apesar de o golden set fornecer resposta e chunks de referência; não retornou fonte correspondente. Resposta: Não encontrei informação suficiente na coleção ativa (cancer_esofago_group_12_nutricao) para responder à pergunta sobre a composição percentual de macronutrientes e a fonte de cada um na fórmula enteral do estudo de caso.  Posso prosseguir de duas maneiras — escolha uma: 1) Você envia o texto ou tre

## Critério e limitações

A classificação de conteúdo foi calculada localmente comparando tokens informativos da resposta com a referência, números compartilhados e correspondência das fontes. “Correta” exige citação de chunk do golden set mais alinhamento textual/numérico; “parcial” indica alinhamento limitado; “incorreta” indica baixa correspondência ou abstenção em pergunta respondível; “inconclusiva” indica falha de execução. É uma triagem reproduzível, não uma revisão clínica/manual. O conjunto tem referências que incluem informações adicionais à pergunta, então a cobertura textual/numeral pode subestimar respostas concisas.

Uma das 52 chamadas (`10-q1`) excedeu o timeout de 120 s e foi classificada como inconclusiva. Seis respostas não trouxeram fontes no payload do n8n; essas ocorrências estão sinalizadas no CSV e requerem correção/inspeção no workflow.
