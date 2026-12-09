# Estudo das PRTs para revisões sem aumento de valor

Codex, 23/10/2026. Preparação para 24/10; nenhuma proposta de produção foi editada. Fontes privadas locais, não normas fiscais genéricas.

## Regra e resultado esperado

Correções de erros/omissões nossos serão absorvidas por remanejamento dentro da própria PRT, mantendo o valor da revisão válida/aprovada. Quantidades/preços/cortes ainda não foram escolhidos. Saldo não medido não prova disponibilidade. Preservar execução, compromissos e necessidade futura confirmada; registrar a justificativa de cada redução. Não aumentar o total nem usar ajuste manual para forçar seu fechamento.

## O que foi estudado

- Inventário de 654 documentos, 218 planilhas, em 59 pastas de PRT. Dessas, 180 planilhas têm nome iniciado por PRT, mas incluem medições, cópias e arquivos desatualizados: não são 180 propostas vigentes.
- Leitura detalhada de 23 XLSX: propostas ativas e recentes 5007/5008/5016/5019/5022/5028/5036/5042/5043/5055–5059, incluindo revisões anteriores e dois apoios. Mais três apoios: LF 5059 e cálculos de horas da 5042/5008. Total de 26 planilhas examinadas em níveis distintos.
- Cada raio X principal guarda valores, fórmulas, cache, estilos, formatos, travas, mesclas, impressão, abas ocultas, nomes definidos e vínculos externos. As 23 fontes principais têm hashes antes/depois da leitura.
- PDFs de proposta referenciados pelo BM 5031, além dos PDFs 5019 rE e R1, foram lidos para comparar controle de revisões e valores. Isso não é validação criptográfica de assinaturas.
- O grafo existente cobre código, não os XLSX; foi consultado sem reconstrução. Apontou `conferir_previsto.py` e as funções de contratado. O código foi lido, sem execução corretiva.
- O painel local foi gerado em 23/10 às 14:59, com posição em 22/10. Foram extraídos 70 sinais de revisão/estouro/fora da proposta: são candidatos de análise, não 70 revisões confirmadas. A 5026 encerrou depois dessa posição e deve ser tratada conforme a decisão de encerramento.
- Claude forneceu orientação independente em `CLAUDE_ORIENTACAO.md` e concluiu a revisão crítica em `CLAUDE_REVISAO.md`, na sessão real `51a1eae5-d872-4063-8153-b7c43ac8f0f6`. Aceitou as correções documentais do Codex e apontou a semântica correta do painel e limites do helper. Conferidos no código e incorporados ao procedimento. A vigência da 5008 r3 segue sem comprovação; a qualificação como “não aprovada” no parecer não foi assumida como fato sem fonte de aprovação.
- Em `CLAUDE_FECHAMENTO.md`, confirmou a solução descrita e recebeu a nova evidência visual da 5043. Essa última resposta avaliou o relato das alterações, sem reler o código/skill final nem executar testes. Reforçou que igualdade integral é base integral versus nova integral; o valor impresso do PDF deve ser conferido à parte, sem escolher tolerância automaticamente.

## Famílias de planilha e lógica

**Modelo recente:** `Formuário_PRT`, com C código, D:H descrição, I unidade, J quantidade composta, K preço/fator e L valor na maioria dos casos. Cabeçalho identifica PRT/contrato/gestor/data; controle de revisões registra motivo, valor e data. Escopo, exclusões, premissas, subtotal por atividade/etapa, total e assinaturas pertencem à mesma revisão.

**Legados:** `PRT_Aprov` e `MONTAGEM ELETROMECÂNICA`, às vezes PCT1/PCT2. Colunas e lógica mudam: quantidade × estimativa de uso × preço. Na 5007 R.2 o total é M231; na 5022 L83; na 5036 M68. Na 5008 r2 coexistem totais distintos em abas de trabalho. Usar o rótulo e o documento aprovado, nunca um endereço universal.

**PQ:** A código, B descrição, C unidade e F normalmente preço Barro Alto. PROCV com índice 6 busca F. Quantidades do orçamento ficam no formulário e podem ser produto de efetivo, duração e uso; não confundir com D da PQ. Códigos e funções se repetem em etapas: manter a ocorrência/atividade e vincular adicionais à função pai.

**HE no contrato 4600034921:** 1.5.2 = preço da função × 1,75; 1.5.1 = ×2; 1.5.3 = ×0,2. Exemplo 5059 Formuário_PRT: K47=0,75; L47=((K46*K47)+K46)*J47. Não tratar K47 como tarifa completa. Em 5008 r3, K já contém a tarifa completa; em legados o resultado pode estar em L/M. Não trazer HE50 do contrato de Preparação 4600034471 para estas PRTs.

**Horas de orçamento:** cálculos auxiliares trazem funções, datas, turnos, dias seg–qui/sexta, sábados/domingos trabalhados, HN/HE/noturno. Escopo 5059 usa 8,8 h/dia e 7 h noturnas como premissa de orçamento. Isso não altera automaticamente as regras reais de extração/RDO. No cálculo auxiliar da 5008 há cabeçalho HE50 em uma coluna e 75% em outra: conferir a fórmula e o contrato, não o rótulo isolado.

**LF/6.1:** não há um BDI universal aplicado a todas as PRTs. Os preços da PQ são a referência contratual; fornecimentos exigem cotação/LF, taxa administrativa, tributos e frete próprios. A LF 5059 usa ROUND(custo*1,25*(1+3%+1,65%+7,6%),2) nos preços, uma convenção existente que não se deve generalizar nem substituir sem validar a composição. Retenções de NF não são automaticamente acréscimo no orçamento.

**Formatos:** preservar abas/ordem/visibilidade, logos, fontes, mesclas, larguras/alturas, formatação numérica, áreas de impressão, validações e assinaturas. A apresentação com duas casas não substitui o número integral. Vínculos antigos podem existir em metadados sem fórmulas ativas: 5059 tem referência a FINANCEIRO.xls, mas nenhuma fórmula de suas duas abas usa `[arquivo]`; 5022 tem vínculo ativo no cabeçalho da base. Não quebrar todos os vínculos por precaução.

## Divergências que precisam de referência confirmada

1. **5008:** PDF aprovado R.2 registra R$ 3.647.795,93. No XLSX r2, PRT_Aprov!L206 tem cache R$ 4.080.188,1608182; PCT1!M303 R$ 3.647.795,9332977603; PCT2!L162 contém #REF!. O r3 recente tem Formuário_PRT!L302 R$ 3.647.795,95492846; painel usa R$ 3.647.795,91. Isso prova que o arquivo/aba mais novo não é por si o valor-base. Confirmar a aprovação e conciliar as diferenças, sem copiá-las cegamente.
2. **5019:** o PDF R1 na pasta de BM registra revisão 1, em 17/10/2026, total R$ 4.005.771,28. O antigo rE também totaliza isso, mas tem histórico A/B/D/ajustes de 02/10. O XLSX r1 Formuário_PRT!L266 dá o mesmo total. O diff r1 × rD mostra 24 diferenças de identificação/histórico/texto: não se deve continuar chamando toda a documentação atual de rE só porque a memória antiga usava esse nome. Confirmar o documento vigente; os erros de HE devem ser conferidos no conteúdo atual.
3. **5028:** PDF aprovado R1 e PDF R2 mantêm R$ 51.199,86. O XLSX antigo `PRT_5028-r01...` PRT_Aprov!L65 tem cache R$ 58.089,8552. O R2 recente Formuário_PRT!L63 tem R$ 51.199,86. Usar o XLSX antigo pelo nome r01 daria uma referência errada.
4. **5042:** a revisão r2 na pasta tem cache R$ 10.564.153,477004 em L160; o XLSX r1 tem R$ 5.829.862,207754 em L164; o painel usa R$ 5.826.928,247754002. O PDF R1 tem R$ 5.826.928,24 no controle. Não assumir que a r2 pode ser base de remanejamento sem evidência e sem conciliação. O rebalanceamento antigo contém PTA/gerador zerados que as regras e mobilizações posteriores já superaram.
5. **5043:** XLSX r1 L56 R$ 442.090,485144, r2 L54 R$ 2.019.813,38064, enquanto o painel usa R$ 633.014,123544. O PDF `PRT-GSV-DOP-B-26-5043-R.1-APROVADA.pdf`, na pasta do BM5031, foi renderizado e conferido visualmente: página 1 traz R.1 de 25/08/2026, R$ 633.014,12 no controle e no total, com assinaturas visíveis de 26–28/08. Isso confirma o valor impresso do documento encontrado, sem certificar criptograficamente a assinatura ou a inexistência de revisão posterior. Imagem em `revisao_visual/PRT_5043_aprovada_p1.png`. Ainda localizar/conciliar o XLSX que corresponde a esse documento; os r1/r2 estudados não coincidem.
6. **5059, conferência de coerência:** a LF do guindaste 220t, aba B300 - SDAI!F33, soma R$ 1.311.069,52; a proposta rA Formuário_PRT!K91/L91 leva R$ 1.331.069,52 (diferença de R$ 20.000,00). A observação N91 ainda menciona R$ 200.000,00. São divergências entre arquivos/texto, a confirmar; não foram corrigidas neste estudo.
7. **5055:** o arquivo LF dentro da pasta 5055 ainda tem 5053 no nome. Conferir a identidade/conteúdo ao reaproveitar o apoio. A projeção anterior de R$ 90 mil era uma premissa de simulação; não é prova do valor aprovado desta proposta.
8. **5007:** o R.2 aprovado registra R$ 3.959.840,83; o XLSX r03 tem R$ 3.959.840,8465213 (+R$ 0,0165213, apresentado como R$ 3.959.840,85). Portanto, esse precedente não preservou o centavo. A decisão registrada do usuário é que a r03 não será aprovada: ela não substitui a R.2.

O histórico também exige proteção: 5019 r1 J10 aponta para L266; 5008 r3 J12 aponta para L302. Alterar o orçamento muda sozinho o valor de uma revisão anterior. Na cópia da nova revisão, conferir/congelar o valor histórico antes de editar e preservar os estados “Revisada”/“Aprovada” conforme a fonte. Na 5019, cronologia e identificação das revisões precisam de confirmação além da coincidência do total.

## Procedimento de remanejamento para amanhã

1. Fechar a lista do painel e as novas necessidades que João informará. Confirmar revisão e total aprovado de cada PRT, com fonte e data.
2. Separar os períodos sem sobreposição. No `acompanhamento_prts.py`, `realizado_q=v(12)` é o acumulado até o BM31, `ciclo_q` é o BM32 até a posição e `proj_q` já inclui o ciclo atual e a extrapolação. Proteção até o fim do ciclo = `realizado_q + proj_q`; não adicionar `ciclo_q` nem `mes_ant` novamente. Revalidar além de 05/11 quando a obra continuar. Calcular a compensação financeira no XLSX-base confirmado: o R$ do painel já usa correções de HE e `PQ_REVISADA`, podendo divergir do preço original.
3. Para cada inclusão/correção, apontar a variação de custo e identificar doadores possíveis. Confirmar com o usuário o que não será utilizado. Não cortar automaticamente todo saldo positivo, verbas mensais ou os 0,3 de desmobilização pendente.
4. Montar quadro antes/depois por código+etapa/linha: quantidade efetiva, preço, valor, executado/comprometido protegido, fonte e justificativa. Correção de preço de HE precisa mostrar seu efeito financeiro e a compensação correspondente.
5. Somar deltas para manter o valor oficial, exibindo também a diferença integral. Definir a precisão de comparação quando o PDF e o XLSX não coincidirem, sem truncar dados nem criar ajuste escondido.
6. Só após o pedido de geração, copiar a revisão-base, congelar históricos ligados ao total após conferência, editar via Excel COM, atualizar cabeçalho/histórico/escopo/quantidades/apoios em conjunto, recalcular/salvar/reabrir e revisar visualmente. Conferir códigos/preços positivos das novas linhas: IFERROR/PROCV pode devolver zero para código ausente sem erro. Validar cobertura de todos os subtotais e soma dos deltas financeiros por código/etapa, inclusive linhas ocultas. Preservar os documentos de origem.
7. Validar em simulação os reflexos em BM Acumulado, Medição, previsto das abas, histórico e painel. Total igual não comprova aprovação do novo contratado por item: confirmar a aceitação aplicável antes de promover rascunhos a base contratual, preservando decisões explícitas já existentes. Não desfazer `PQ_REVISADA` automaticamente. Os relatórios existentes `conferir_previsto.py`, `conferir_mes.py` e `conferir_historico.py` ajudam; nenhum comando com correção automática foi executado aqui.

## Limitações

Este estudo conhece a estrutura e evidencia problemas; não comprova aprovação de cada arquivo nem decide a verba de execução futura. O painel está em 22/10, e as propostas serão reabertas/atualizadas amanhã. Nenhuma redução de escopo ou nova revisão foi produzida hoje.

O helper de leitura `auditar_prt.py` passou oito testes: controle real sem mudanças; diferença fracionária de centavo bloqueada no padrão exato; centavos somente por opção explícita; total manual de mesmo valor; alteração na PQ com total igual; cache ausente; modelos com total em M e ambiguidade da 5008; coordenada explícita fora da linha do total. Foram leituras de fontes reais e cenários negativos em memória, não edições de propostas. A comparação da PQ usa código/ocorrência e o helper aponta cabeçalho ligado ao total. Relatório em `VALIDACAO_AUDITOR.json`.

Limites: o helper não certifica aprovação, saldo livre, cache recente, preços/fatores do formulário, zero ocultado por IFERROR, histórico preservado, cobertura de subtotais nem conciliação completa dos deltas por linha. Essas conferências são obrigatórias ao gerar cada revisão. A tentativa de teste de recálculo/renderização no Excel foi interrompida por diálogo de configuração de impressora, somente em cópias de teste; portanto, não há certificação de recálculo e impressão nativos neste estudo. Não houve alteração da configuração global de impressoras. As pastas `qa_excel`/`qa_excel_validado` contêm tentativas parciais, não propostas nem revisões prontas.

## Catálogo principal: totais em cache, não aprovação

| PRT | Arquivo | Aba/célula | Total em cache |
|---|---|---|---|
| 5022 | PRT_5022 - FORN M. OBRA INDIRETA E EQUIPAMENTOS.xlsx | PRT_Aprov!L83 | 1555117.23408 |
| 5016 | PRT_5016 - ACESSO A OFICINA DA MINA.xlsx | PRT_Aprov!L57 | 103243.807 |
| 5059 | PRT_5059_rA-PLATAFORMA VENTILADORES CALCINADORES L1 L2.xlsx | Formuário_PRT!L93 | 7248784.069219999 |
| 5059 | PRT_5059_r0-PLATAFORMA VENTILADORES CALCINADORES L1 L2 r1.xlsx | Formuário_PRT!L94 | 7213268.98573 |
| 5058 | PRT_5058_r4-ADEQUACOES NR12.xlsx | Formuário_PRT!L93 | 7949646.721099999 |
| 5057 | PRT-5057- FAB. E MONT ESTRUTURA NR35.xlsx | Formuário_PRT!L86 | 1374677.8297 |
| 5056 | PRT-GSV-DOP-B-2026-5056-rA-Caixas de Agua.xlsx | Formuário_PRT!L111 | 1639749.4329 |
| 5055 | PRT-GSV-DOP-B-2026-5055.xlsx | Formuário_PRT!L106 | 328532.16551196 |
| 5043 | PRT_5043_r1-PROTECAO DE PARTES MOVEIS.xlsx | Formuário_PRT!L56 | 442090.485144 |
| 5043 | PRT_5043_r2-PROTECAO DE PARTES MOVEIS.xlsx | Formuário_PRT!L54 | 2019813.38064 |
| 5042 | PRT_5042_r1-ADEQUACOES NR12.xlsx | Formuário_PRT!L164 | 5829862.207754 |
| 5042 | PRT-GSV-DOP-B-2026-5042_r2.xlsx | Formuário_PRT!L160 | 10564153.477004 |
| 5036 | PRT_5036-PROJETO DE COMBATE A INCÊNDIO CAPEX-r01.xlsx | PRT_Aprov!M68 | 55999.0070994 |
| 5008 | PRT-GSV-5008_r2-FASE 2 DO PROJ EXPANS OFICINA DA MINA.xlsx | PRT_Aprov!L206 | 4080188.1608181996 |
| 5008 | PRT-GSV-5008_r2-FASE 2 DO PROJ EXPANS OFICINA DA MINA.xlsx | PCT 1!M303 | 3647795.9332977603 |
| 5008 | PRT-GSV-5008_r2-FASE 2 DO PROJ EXPANS OFICINA DA MINA.xlsx | PCT 1!X303 | 924933.9467022396 |
| 5008 | PRT-GSV-5008_r2-FASE 2 DO PROJ EXPANS OFICINA DA MINA.xlsx | PCT 2!L162 | #REF! |
| 5008 | PRT-GSV-5008_r3-FASE 2 DO PROJ EXPANS OFICINA DA MINA.xlsx | Formuário_PRT!L302 | 3647795.95492846 |
| 5019 | PRT-GSV-DOP-B-2026-5019_r1.xlsx | Formuário_PRT!L266 | 4005771.28 |
| 5019 | PRT-GSV-DOP-B-2026-5019_rD.xlsx | Formuário_PRT!L266 | 4005771.28 |
| 5007 | PRT_5007_r03-Perfuratriz.xlsx | PRT_Aprov!M238 | 3959840.8465213 |
| 5007 | PRT_5007_r02-Perfuratriz.xlsx | PRT_Aprov!M231 | 3959840.83 |
| 5028 | PRT_5028-r01-Adeq galpao e tenda.xlsx | PRT_Aprov!L65 | 58089.8552 |
| 5028 | PRT-GSV-DOP-B-26-5028-R2.xlsx | Formuário_PRT!L63 | 51199.86 |
