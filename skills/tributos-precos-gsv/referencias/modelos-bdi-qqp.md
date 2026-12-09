# Modelos de BDI e QQP da nova negociação AABA (2026–2027)

Pasta: `G:\Drives compartilhados\DOCUMENTOS CONTRATO AABA - 2026\NOVA NEGOCIACAO`.
Estado e pendências: memória `nova-negociacao-aaba-2027-1811`.

## Modelo "Modelo Padrão AA_CPU e BDI - nov26 <cliente> - Composicoes"

- Aba `3. Impostos e BDI`: C8 = Administração Central (AC), C9 = Seguro (1,5%), C10 = Risco (2%), C11 = Lucro (LB),
  C12 = soma dos tributos (T). BDI = (1 + AC + SE + RE + LB) / (1 − T) − 1.
  Na AABA r01 os tributos ficam em C13:C19 (ISS, COFINS, PIS, IBS, CBS, ICMS…) e o BDI em **C20** (antes C18).
- Aba 4: custo da H/H por função e "Valor da H/H com BDI". Além do BDI, o custo difere (Codemin e AABA):
  alojamento 1.800 e 0; transporte 900 e 800; alimentação (12 + 40 + 35) × 30 e 40 × 22.
- Abas 4, 5 e Item puxam `'3. Impostos e BDI'!$C$<BDI>` (123 referências na AABA r01: 73 + 40 + 10).

| Cenário | AC | LB | T | BDI |
|---|---|---|---|---|
| Antigo (ISS 5 + COFINS 6,5 + PIS 1) | 6,3% | 10% | 12,5% | 36,9143% |
| Codemin r01 (ISS 5 + IBS 0,1 + CBS 11,3) | 4% | 7% | 16,4% | 36,9617% |
| AABA r01 (igual à Codemin desde 18/11, 13:49) | 4% | 7% | 16,4% | 36,9617% |

Fator de reajuste de um preço = (1 + BDI novo) / (1 + BDI antigo) = 1,0003464706 nas duas colunas.
O custo da aba 4 continua diferente entre os modelos (alojamento, transporte, alimentação); só o BDI é igual.

## QQP "QQP - GSV - corrigida vN" (aba MONTAGEM ELETROMECÂNICA)

Cabeçalho na linha 9, itens nas linhas 11–1468, totais das colunas L–O na 1469, TOTAL geral em L1471 = L1469 + M1469.

| Coluna | Conteúdo |
|---|---|
| D / E | quantidade NI (Codemin) / BA (Barro Alto), previsão de 3 anos |
| F / G | preço PQ-GSVR01 (contrato) Codemin / BA |
| H / I | preço da revisão (GSVR08 na v3) Codemin / BA |
| J / K | preço unitário líquido (sem ISS/ICMS, IPI, IBS e CBS) |
| L / M | total = quantidade × H / I |
| N / O | total líquido = quantidade × J / K |
| R / S | preço GSVR06 (cotação anterior) |
| T–W | diferenças em % contra a GSVR06 e o contrato |
| X / Y | curva ABC (texto; os #N/A já vinham do original) |

- H/I das funções (seção 4.2) = "Valor da H/H com BDI" da aba 4 do modelo (Codemin → H, AABA → I).
- Adicionais (seção 1.4) = fórmula sobre o HH da função: HE domingo/feriado `=2*H`, HE sábado/após horário
  `=1.75*H`, adicional noturno `=0.2*H`, periculosidade `=0.3*H`. Exceção: 11 linhas fixas (224–233 e 247, nota
  "Periculosidade já está inclusa na função") recebem só o fator de BDI.
- Demais linhas: preço antigo × fator de BDI, sem arredondar (o arquivo guarda precisão cheia; formato mostra 2 casas).
- J/K: serviço `=H*(1-(ISS+IBS+CBS))`; material `=H/(1+IPI)*(1-(ICMS+IBS+CBS))`, IPI de 0; 3,25; 5; 6,5; 9,75 ou 15%.
  Na tributação antiga: serviço × 0,8575 (ISS 5 + PIS 1,65 + COFINS 7,6); material × 0,7175/(1+IPI)
  (ICMS 19 + PIS/COFINS 9,25). A categoria de cada linha sai da razão J/H antiga.
- Anomalias da v2 (J calculado sobre o preço GSVR06, não sobre H): 1.3.8, 2.20.2, 3.2.2.39, 5.1.20.2, 5.2.6.
  Decisão do João (18/11): reajuste **só pelo BDI**, sem mudar mais nada; essas linhas mantêm a base da v2
  (`=<J v2>*(tributo novo)/(tributo antigo)*fator`). Regra de conferência: toda linha nova ÷ v2 = fator de BDI
  (H/I) ou fator × tributo novo ÷ antigo (J/K).
