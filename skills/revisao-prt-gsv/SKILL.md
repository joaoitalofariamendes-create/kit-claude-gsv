---
name: revisao-prt-gsv
description: "Estudar, preparar ou conferir revisões de propostas PRT da GSV/Anglo, contrato 4600034921, mantendo o valor aprovado por remanejamento interno. Inclui tendências de executado e utilização de mão de obra para sugerir ajustes. Use para PRT, PQ, revisão de proposta e realocação de saldo; não para gerar BM ou RDO."
---

# Revisão de PRT GSV

## Regra central

João, 23/10/2026: correções de omissões/erros nossos apontados no painel não aumentam o valor da PRT. Compensar inclusões/correções com reduções comprovadamente dispensáveis dentro da mesma proposta. Não transferir verba entre PRTs, inventar quantidades, mudar preços para fechar conta ou escrever um total manual.

Saldo não medido não é verba livre. Proteger o executado, as medições atuais, compras/serviços comprometidos, necessidades futuras confirmadas e desmobilizações pendentes, sem contar a mesma obrigação duas vezes. Não efetuar corte sem motivo e fonte; ausência de dados significa pendência. Pedidos de escopo novo devem ser classificados com o usuário, sem presumir que sejam correção de erro ou aumento autorizado.

Maraísa, 24/10/2026: "revisão de proposta é uma análise de apontamentos, não de campo". Provar a suficiência de cada linha pelos Apontamentos e RDOs. Não condicionar a revisão a confirmação da obra, cronograma por etapa ou inventário físico. Quando faltar dado, estimar pelos apontamentos e declarar a premissa e a sensibilidade. Pendência é só o que nem os apontamentos sustentam.

## Começar pelas fontes válidas

- Ler a PASSAGEM do trabalho e a memória `prts-remanejamento-sem-aumento-2310.md` na área do gerador.
- Propostas: `G:\Drives compartilhados\GESTAO GSV-ANGLO\CONTRATO-4600034921\PRT - ANO 2026`.
- Estudo e fontes/células: [referências do estudo](references/estudo-2310.md). O catálogo detalhado fica em `Trabalho\_sistema\_codex\2310_estudo_revisao_prts`.
- Confirmar PRT, contrato, revisão, aprovação e total-base. Nome, letra/número maior, pasta PROPOSTA ou data de modificação não comprovam aprovação. Confrontar PDF aprovado, controle de revisões e contratado do BM Acumulado. Se divergirem, registrar os valores/fontes e confirmar a base antes de gerar a revisão financeira.
- O painel local é `gerador_bm_acumulado\acompanhamento\dados.json` / `Saldos_PRTs.html`. Registrar a data da posição e atualizar as fontes antes de usar saldos em uma revisão. No estudo de 23/10, a posição era 22/10. Alertas são candidatos à análise, não autorização automática para novos itens ou cortes.
- Ler as regras mais recentes: 5007 R.2 prevalece sobre r03 não aprovada; 5029 encerrada; encerramento da 5026 em 23/10; indiretos sem HE (5022 inteira, Rone em qualquer PRT, supervisores/planejamento da 5042); operador de Munck só controle interno. A situação de revisões mais novas deve ser comprovada de novo.

## Ler a família da planilha

- Modelo recente: aba `Formuário_PRT` (grafia original), PQ e eventuais apoios. Em geral C=código, D:H=descrição, I=unidade, J=quantidade já composta, K=preço/fator e L=valor; não fixar posições sem ler cabeçalhos.
- Legados: `PRT_Aprov`, às vezes `MONTAGEM ELETROMECÂNICA`, com quantidade, estimativa de uso e preço em colunas diferentes. O total pode estar em L ou M. Localizar o rótulo `Custo Total da PRT`; não assumir uma linha/célula universal.
- O mesmo código pode aparecer em várias etapas. Identificar linha e atividade; para HE, chave = código da função pai + `|1.5.x` + etapa/ocorrência quando necessário. Nunca somar percentuais como quantidades físicas.
- PQ: A=código, B=descrição, C=unidade; preço Barro Alto normalmente F, obtido pelo sexto campo do PROCV. Copiar o padrão da proposta concreta. A quantidade da PQ não é automaticamente a quantidade orçada na aprovação.
- Linha normal: quantidade efetiva × preço. Nos legados, quantidade efetiva pode ser efetivo × estimativa de uso. HE75 = preço da função × 1,75; HE100 = ×2; noturno = ×0,2 no contrato 4600034921. Em alguns modelos K contém 0,75/1/0,2 e a multiplicação está em L; em outros, o preço completo fica em K/L. Ler a fórmula antes de alterar/copiar a linha.
- Adicional noturno (João, 28/10/2026; entra na medição a partir da próxima atualização do BM): turno que cobre 22:00–05:00 inteiro e segue direto mede noturno até 07:00, menos 1 h de janta — 19–07 = 8 h noturnas por pessoa/noite, não 6 (CMS 12.0 + CLT art. 73 §5º). Usar essa conta ao projetar/revisar a 1.5.3 de equipe da noite; cargos de confiança e MOI sem noturno. Executado anterior pode ter sido medido com 6 h. Detalhes: memória `adicional-noturno-ate-7h`.
- Não importar HE50 do contrato de Preparação 4600034471 para estas PRTs. Não transformar premissas de orçamento (8,8 h/dia, turnos etc.) em regra de apontamento real. Checar as premissas/horas, a memória de cálculo e o cronograma específicos.
- Trocar itens da LF por cotação de fornecedor e revisar a PRT (regra ×1,85, numeração, memorial, armadilhas): [LF a partir de cotação](references/lf-cotacao-1611.md).
- Item 6.1 exige a LF/cotação e sua composição de taxa/tributos/frete. Há fórmulas e alíquotas diferentes por fornecimento; não aplicar um BDI universal, uma retenção de NF como acréscimo da PRT ou uma taxa de exemplo a outro fornecimento. Confrontar o total da LF com o valor levado à proposta.

## Analisar tendências antes de sugerir ajustes

João, 23/10/2026: em propostas com histórico representativo, analisar consumos previsíveis, principalmente mão de obra, para sugerir melhorias na distribuição de quantidades. Procurar funções previstas sem uso ou persistentemente pouco usadas, excesso provável em algumas linhas e falta em outras. Fazer essa análise durante a revisão, além de conferir os alertas do painel.

Aplicar o [método de tendências](references/tendencias-executado.md): conciliar RDO/apontamento/medição, verificar cobertura e fase, comparar funções em períodos equivalentes, estimar necessidade até o fim do escopo e apresentar sugestões com fonte e grau de confiança. Amostra grande precisa ser completa e representativa; quantidade de dias sozinha não basta. Baixo uso não confirma sobra, função dispensável ou baixa produtividade. Não inventar um mínimo universal de dias, uma tolerância, reserva ou corte percentual.

Na 5019, João alertou que a análise pode ser mais difícil: segmentar por frente/fase e validar cronograma, sem extrapolar a média da PRT inteira. Não transformar o exemplo em classificação permanente de amostra insuficiente. Se a evidência não sustentar projeção, apresentar o sinal e os dados faltantes, sem estimar verba liberada. Todo valor sugerido continua candidato até confirmar necessidade futura e proteger o comprometido; manter o total aprovado da PRT.

## Executado por etapa e mínimo das linhas doadoras

O BM mede por código; a divisão por etapa só existe na proposta. Proteger o executado por código e, nas linhas que doam, também por etapa:
- **mínimo da linha** = executado estimado na etapa + futuro estimado na etapa, em horas inteiras arredondadas para cima;
- **etapa concluída** (última citação nos RDOs): a linha desce até o executado estimado, sem zerar.

Estimar a etapa pelos blocos do RDO da PRT e aplicar as participações ao executado oficial do Painel. A função vem dos Apontamentos, não do cargo escrito no RDO (na 5007, o RDO chamava operador de PTA de montador). Método, filtros e armadilhas: [simulação da 5007](references/simulacao-5007-2410.md).

Antes de calcular, levantar com a usuária, em questionário, as decisões que mudam o plano:
- data-fim e efetivo;
- frentes incertas que não serão mexidas;
- itens que podem sair;
- turno da noite;
- regra de mobilização e desmobilização;
- andaime;
- linhas com fórmula errada.

As respostas da 5007 estão na referência. Não estendê-las a outra PRT sem perguntar.

## Preparar o remanejamento

Produzir um quadro de alterações com PRT/revisão, código e linha/etapa, quantidade anterior/nova, preço, variação financeira, realizado, compromisso futuro, fonte e justificativa. Separar:

1. correções de preço/regra contratual e inclusões necessárias;
2. candidatos a redução, ainda dependentes de confirmação;
3. cortes confirmados e sua verba disponível.

No painel estudado em 23/10 (`acompanhamento_prts.py`), `realizado_q` é o acumulado até o BM31; `ciclo_q` é o BM32 até a posição; `proj_q` já inclui esse ciclo mais a extrapolação. Proteção até o fim do ciclo = `realizado_q + proj_q`; não adicionar novamente `ciclo_q` nem `mes_ant`. Revalidar os períodos quando mudar o BM-base. A projeção não cobre automaticamente o restante da obra, materiais futuros, todas as mobilizações ou HE100. O rebalanceamento antigo da 5042 contém premissas de equipamentos já superadas; não reaproveitar seus zeros.

O R$ do painel usa preços de HE ajustados pela regra e sobreposições `PQ_REVISADA`; não é o custo original da proposta-base. Calcular a compensação no XLSX-base confirmado, com seus preços e quantidades, mostrando separadamente a correção contratual necessária.

Exigir soma dos aumentos + reduções = zero no valor oficial aprovado. Mostrar também a diferença em precisão integral. Preservar valores e quantidades integrais, sem arredondamento intermediário. Se houver divergência entre total aprovado em centavos e soma precisa do XLSX, registrar e definir a referência; não inventar frações de hora/tonelada ou uma linha de ajuste para ocultá-la.

Igualdade integral compara integral da base com integral da nova. Valor impresso do PDF é uma segunda referência documental, não um substituto automático do integral (5042: PDF ,24 versus integral ,247754). Mostrar as duas verificações separadas e deixar pendente a divergência até decisão; nem `--valor-aprovado` nem `--centavos` escolhem essa política pelo usuário.

Fechar em horas inteiras, sem hora acrescentada só para fechar. Quando as tarifas são múltiplas de 0,0099 (Mecânico, Ajudante e Pintor na 5007), usar a HE75 e o noturno (tarifa com 6 casas) como variáveis do fechamento e preferir o menor corte. O resíduo integral fica abaixo de meio centavo e é declarado.

Pôr os aumentos na linha da etapa onde a função trabalha hoje, nunca numa etapa concluída. Nenhuma linha doadora fica abaixo do seu mínimo.

## Gerar somente quando solicitado

O estudo de 23/10 não autoriza modificar propostas. Quando houver pedido para gerar revisão: usar cópia de teste, snapshot/backup, conferir trava `~$`, editar Excel via COM (não salvar produção com openpyxl), preservar abas, logos, mesclas, fontes, alturas/larguras, formatos, ocultações, validações, impressão e assinaturas vazias. Antes de alterar o orçamento, conferir e congelar na cópia os valores das revisões anteriores ligados por fórmula ao total (ex.: 5019 J10=L266; 5008 r3 J12=L302). Atualizar o controle de revisões, descrição do escopo/exclusões, justificativas, quantidades, LF e memória de cálculo de forma coerente. Não reescrever o histórico, transformar “Emissão Revisada” em “Aprovada” ou escolher o próximo número sem conferir os documentos.

Não romper vínculos externos indiscriminadamente: distinguir fórmulas que os usam de referências antigas em nomes/metadados; testar os preços antes/depois. Somente em cópia, recalcular pelo Excel, salvar, reabrir e revisar o visual nativo. Comparar totais, subtotais, itens repetidos e HE, LF e quadro de revisão; preservar o medido. Para cada linha nova com quantidade positiva, conferir existência do código na PQ, descrição, unidade e preço contratual positivo: `IFERROR(PROCV(...),0)` pode esconder código ausente sem gerar erro de Excel. Conferir também preços/fatores efetivos no formulário.

Prova financeira: diff por código+etapa/ocorrência com quantidade, preço e valor antes/depois; soma dos deltas das linhas igual ao delta integral do total; cada linha/subtotal coberto exatamente uma vez, inclusive ocultos. Revisar manualmente totais com lista de subtotais, linhas de valor constante e histórico. `scripts/auditar_prt.py` faz apenas checks parciais de leitura, cache, total, PQ e identificação no cabeçalho; não executa essa prova completa nem certifica aprovação. Por padrão exige igualdade integral; `--centavos` só com critério expressamente definido. Ex.: `python auditar_prt.py NOVA.xlsx --base BASE.xlsx --aba Formuário_PRT --total L266 --aba-base Formuário_PRT --total-base L266 --saida auditoria.json`. Confirmar identidade da PRT/contrato/pasta/apoios independentemente, pois o helper não os cruza integralmente. Oito testes passaram em 23/10 com fontes em leitura e cenários em memória; recálculo e impressão nativos continuam obrigatórios ao gerar a revisão.

Manter total não comprova aceitação do novo contratado por item. Confirmar a aprovação aplicável antes de promover um rascunho a base contratual do BM/painel; respeitar decisões anteriores explícitas do usuário e não desfazer sobreposições existentes automaticamente. A aprovação da 5008 r3 ficou sem comprovação neste estudo. Para reflexos no BM/painel, primeiro testar em simulação com fontes isoladas: contrato do Acumulado, Base/Medição, previsto das abas, histórico e PQ_REVISADA devem continuar conciliados. Não rodar comandos com `--corrigir` em produção durante uma conferência de leitura.

Simulação de revisão:
- trabalhar em cópia no `%TEMP%`;
- células alteradas em laranja, com o motivo de cada linha;
- coluna de revisão e amarelo da revisão anterior intactos;
- linha "SIM … NÃO EMITIR" no controle de revisões;
- a estimativa de uso (K) só muda junto com o efetivo (F) quando repetia a quantidade; caso contrário surge K negativo nas mobilizações;
- ler os valores pelo COM com `.Value2`.

Impressora padrão inacessível trava o Excel oculto; a solução está na referência da 5007.

**Entrega para validação** (Maraísa, 24/10/2026: "tire tudo que tiver simulação, vou pedir pro meu gestor validar, tem que estar com nome correto"). A revisão que vai para o gestor é a revisão de verdade.
- **Modelo:** modelo novo (`Formuário_PRT`). Se houver rascunho dele na pasta PROPOSTA, perguntar de quem é e usá-lo como molde sem alterar o original.
- **Número:** continua depois da última revisão **emitida**, mesmo que não aprovada (5007: a r03 foi emitida e não aprovada, então a nova é a rev. 4). A linha da revisão anterior entra com o valor congelado.
- **Nome e pasta:** padrão do João (02/12/2026, vale para todas): `PRT-GSV-DOP-B-26-XXXX - R.N - DESCRIÇÃO.xlsx` e `.pdf`
  com o mesmo nome base (ex.: `PRT-GSV-DOP-B-26-5022 - R.2 - FORN DE MAO DE OBRA INDIRETA E EQUIPAMENTOS`); descrição em
  maiúsculas, sem acento, a de `acompanhamento\revisao_prt.DESCRICAO_ARQUIVO` (o painel já exporta assim). Pasta: a
  `PROPOSTA\REVISADA` da PRT, salvo pedido diferente.
- **Quadro para o gestor:** `Analise Comparativa de PRT_XXXX rev A x rev B.xlsx`, só com as linhas alteradas, as quantidades das revisões, uma justificativa neutra por linha e uma aba de premissas.
- **Nada de simulação:** nenhum "simulação", nome interno (Claude, Codex, a usuária), linha "SIM" ou laranja em célula, nota, nome do arquivo ou nome definido. Apagar o nome `SIM` (#REF!) e as configurações de simulação do @RISK, que vêm do modelo.
- **Marcação:** alterações em amarelo, como na R.2. Item que muda de quantidade: C (nº do item), J (ou K na verba) e L
  em amarelo; item novo que entra na PRT: a linha inteira da tabela (C a L) em amarelo (João, 02/12/2026; o painel já
  exporta assim). A descrição da revisão precisa caber na largura do PDF.
- **Antes de entregar**, varrer todas as partes XML do xlsx e o texto do PDF.

Passo a passo: [referência da 5007](references/simulacao-5007-2410.md), seção 8.

Inclusão pura, correção de preço de HE, remanejamento por tendência com total mantido, encerramento e passagem do
modelo antigo para o novo, com as armadilhas do COM, do fechamento em centavos e do Codex no Windows:
[revisões de 26/10](references/revisoes-2610.md). Quando a usuária pedir entrega na Área de Trabalho, não gravar em
`PROPOSTA\REVISADA`.

## Memória e trabalho com o Claude

Registrar quais fontes foram estudadas, células, hashes, aprovações confirmadas/pendentes, remanejamentos propostos e decisões do usuário. Solicitar ao outro agente revisão concreta do quadro e do diff; não afirmar revisão concluída apenas por deixar um pedido em arquivo. Preservar apontamentos discordantes e incorporá-los quando a evidência confirmar. Atualizar a PASSAGEM e sincronizar memória/skill no Drive. Envio ao cliente/publicação requer a autorização aplicável.

Revisão cruzada (5007, 24/10, cinco rodadas):
- **Tarefa do revisor:** começa por "Decisões já tomadas (não são erro)", com a fala da usuária e o motivo. Sem essa seção, o revisor reabre decisões.
- **Só leitura:** o único arquivo que o revisor grava é a revisão; manifesto SHA-256 antes e depois.
- **Versões:** cada versão e a sua revisão vão para `_vN\`.
- **Achados:** aceitar só depois de conferir na fonte; registrar a tabela "achado → correção".
- **Quando a revisão muda só a análise:** conferir se as quantidades já cobrem os novos mínimos antes de regerar a planilha.

Para localizar conferências, decisões e versões já estudadas, consultar o [grafo das conferências e memórias](references/grafo-conferencias-2510.md). O grafo orienta a busca; a fonte e sua data continuam necessárias para decidir.
