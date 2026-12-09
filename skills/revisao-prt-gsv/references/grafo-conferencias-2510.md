# Consultar conferências e memórias pelo grafo

Grafo preparado em 25/10/2026 a pedido de João. Usar para localizar fontes e relações de revisões de PRT, decisões e conferências históricas. Não substitui a leitura das regras atuais, a proposta aprovada ou a prova financeira.

## Onde está

`C:\Users\GSV\Documents\Codex\2026-10-21\to-rodando-uma-tarefa-no-claude\graphify-out`

Só existe no PC do João (161 MB, fora do Drive). Em outro PC (Higor), pular o grafo e ir direto às memórias e fontes.

- `graph.html`: navegação inicial por 335 comunidades.
- `graph.json`: 6.227 nós e 15.472 relações para consulta.
- `extraction.json`: 15.541 relações originais, incluindo evidências paralelas.
- `GRAPH_REPORT.md`, `COVERAGE_REVIEW.md`: cobertura, coesão e limitações.
- `source-inventory.json`, `SOURCE_VERIFICATION.json`: arquivos, tipos de análise e hashes.
- `external-source-map.json`, `workbook-source-map.json`: localização das memórias originais e dos XLSX associados aos textos extraídos.

## Como consultar

Na pasta da conversa (um nível acima de graphify-out):

    graphify query "remanejamento proposta executado" --budget 3500
    graphify query "Rone he_vira_normal" --budget 3500

A consulta por `he_vira_normal` foi testada. Um orçamento pequeno pode truncar o resultado: o próprio comando informa quantos nós ficaram de fora. Expandir a pergunta com os termos do grafo antes de concluir que uma regra não existe. Para perguntas sobre o conteúdo já mapeado, consultar o grafo existente, sem reconstruí-lo.

## Precisão e limites

- 675 arquivos: 208 com AST, 412 com extração semântica e 55 apenas inventariados (metadados Git, exemplos de hooks e cache Python).
- Escopo: toda a pasta desta conversa e 99 snapshots locais das memórias geral/trabalho, PASSAGEM geral e skill de revisão de PRT. Não representa uma nova leitura do código atual de produção no Drive G.
- Versões anteriores, testes e simulações permanecem separados. Conferir data, correções posteriores e estado de aprovação na fonte. Uma ligação semântica inferida não prova equivalência contratual entre Preparação de Cargas e Manutenção.
- 101 planilhas tiveram perfil de abas/células/fórmulas sem recálculo. Formatação, nomes definidos e imagens embutidas não foram interpretados integralmente. Os 52 PNG externos tiveram visão direta; PDFs tiveram leitura textual.
- O grafo é não dirigido: caminhos não comprovam direção de chamada. Há 9 autorrelações e 69 pares consolidados; evidência integral preservada em extraction.json. Bibliotecas externas/não resolvidas têm nós explicitamente marcados; sua implementação não foi examinada.
- Tokens/custo semântico reais indisponíveis. O benchmark compara tamanho do contexto, sem comprovar economia financeira ou equivalência de cobertura.

## Como atualizar sem perder o corpus

A geração usou um corpus composto e leitura compacta do XML das planilhas. Não usar `graphify update .` isoladamente como reprodução integral: ele pode deixar de incluir as memórias externas e voltar à conversão comum das planilhas.

Ao receber pedido de atualização: conferir o escopo e a posição, preservar o grafo atual, atualizar snapshots/manifestações das fontes e repetir a extração incremental com a mesma convenção de caminhos e o prompt da skill Graphify. Os scripts e perfis da execução estão junto às saídas como evidência; não constituem um comando único validado para reconstrução automática. Não gerar um novo grafo grande apenas para responder uma consulta.

Esta referência foi acrescentada após a geração; o grafo mantém o snapshot anterior da skill até uma atualização solicitada. Não solicitar produção ou recálculo de BM/RDO a partir desta skill de revisão de PRT.
