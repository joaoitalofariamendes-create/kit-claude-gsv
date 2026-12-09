---
name: tributos-precos-gsv
description: Use quando o trabalho tocar imposto ou preço com imposto embutido (BDI, preço líquido, margem, NF de serviço ou de material, LF, item 6.1, PRT, QQP, reajuste, nova negociação AABA/Codemin/Barro Alto), qualquer tributo (ISS, ICMS, IPI, PIS, COFINS, CBS, IBS, reforma tributária, LC 214, EC 132) ou medição/faturamento com data a partir de 01/01/2027.
---

# Tributos nos preços GSV (reforma tributária)

Os preços da GSV × AABA embutem tributo em fator fixo (BDI, ×1,85, 0,8575…). A reforma troca os tributos em
01/01/2027: fator antigo aplicado a fato de 2027 dá preço ou líquido errado. **Alertar o usuário sem esperar a
pergunta** sempre que um gatilho abaixo aparecer, com o impacto em R$ quando der para calcular. Alertar não é
corrigir: mudar planilha, BM ou NF só com pedido.

## Gatilhos de alerta

| Apareceu isto | Alertar |
|---|---|
| PIS 1,65% / COFINS 7,6% (ou 9,25% juntos) em conta com data ≥ 2027 | extintos em 2027; no lugar entra CBS |
| IPI em material faturado ≥ 2027 | IPI zerado em 2027, exceto produto incentivado na Zona Franca |
| CBS 11,3% + IBS 0,1% somados para 2027–2028 | só se a referência do Senado sair ≠ 11,3%: a contabilidade da GSV validou esse modelo em 18/11 |
| fator 0,8575 (serviço) ou 0,7175/(1+IPI) (material) | líquido da tributação antiga (ISS + PIS/COFINS; ICMS + PIS/COFINS) |
| ×1,85 (LF), 1,25 × 1,4325 = 1,790625 (6.1 sem LF), 25,25% (margem.py) | embutem PIS/COFINS; rever para 2027 |
| BDI de modelo "Modelo Padrão AA_CPU e BDI" | conferir C12 (soma dos tributos) contra a alíquota vigente |
| data ≥ 2029 | ICMS e ISS começam a cair (90/80/70/60% até 2032) |

## Cronograma legal (EC 132/2023, ADCT arts. 126–128; LC 214/2025)

- **2026:** CBS 0,9% + IBS 0,1% de teste, compensáveis com PIS/COFINS; o resto não muda.
- **2027–2028:** PIS e COFINS extintos; CBS cheia = referência − 0,1 pp (LC 214 art. 347; a LC 227/2026 alterou
  a 214, conferir texto consolidado); IBS 0,1% (0,05 estadual + 0,05 municipal); IPI zero (exceto ZFM); ISS e ICMS
  iguais. A redução de 0,1 compensa o IBS de teste: CBS + IBS = referência.
- **Referência da CBS 2027:** TCU calculou 11,3% em 28/10/2026 (TC 006.529/2026-7); Senado fixa por resolução em
  dez/2026 (fontes citam 15 ou 22/12). Até sair a resolução, tratar como provisória e conferir antes de usar.
- **2029–2032:** ICMS e ISS a 90/80/70/60% das alíquotas; IBS sobe no lugar. **2033:** só CBS + IBS (+ Imposto
  Seletivo).
- **Decidido (contabilidade GSV, 18/11):** o modelo de BDI com CBS 11,3% + IBS 0,1% "por dentro" (denominador
  1 − T) está validado. Não alertar de novo sobre o 0,1 pp nem sobre CBS "por fora" (LC 214 art. 12 §2º) nesse
  modelo; voltar ao assunto só se a contabilidade ou a resolução do Senado mudarem.

## Onde o tributo mora no trabalho

- Modelos de BDI e QQP da nova negociação: fórmulas, colunas e números em `referencias/modelos-bdi-qqp.md`.
- LF de material (6.1): memória `lf-bdi-fornecimento-4921`.
- NF-RM de romaneio sem LF: skill `nf-rm-romaneio`.
- Margem do BM: memória `margem-anglo-0911`.
- Estado da nova negociação (arquivos, pendências): memória `nova-negociacao-aaba-2027-1811`.

## Mexer em planilha de preço

1. Nunca editar o original: copiar para versão nova (r01, v3…) e mexer só na cópia.
2. Escrever por Excel COM (`win32com.client.DispatchEx`, `AutomationSecurity=3`, `DisplayAlerts=False`): preserva
   macro, desenho e vínculo externo. openpyxl só para ler; se der `Value does not match pattern`, anular
   `openpyxl.reader.excel.find_images`.
3. Imposto novo: `Rows.Insert` dentro do bloco somado; o Excel desloca as referências. Depois, listar toda fórmula
   que cita a aba de BDI e conferir que aponta à nova célula do BDI.
4. Regra de coluna derivada desconhecida: calcular a razão coluna ÷ base linha a linha e agrupar. Razão fora dos
   grupos = anomalia: reportar ao usuário, não forçar.
5. Conferir: diff célula a célula com o original (só mudou o planejado), zero erro novo, razão novo ÷ velho = fator.

## Erros comuns

- AABA e Codemin têm BDI **idêntico** (mesmos AC, SE, RE, Lucro e tributos; regra do João, 18/11). Mudou um
  modelo, mudar o outro igual e conferir a aba 3 célula a célula.
- Comparar totais pelo valor guardado no xlsx (openpyxl `data_only`): arquivo salvo fora do Excel traz cache velho.
  Recalcular uma cópia no Excel (`CalculateFull`, `WorksheetFunction.Sum`) antes de dar "antes × depois".
- Linha de total fora do padrão (ex.: `=I1338` onde deveria ser `=D1338*H1338`): varrer L–O contra o padrão.
- Pôr adicional sobre valor fixo ("periculosidade já inclusa"): só o fator de BDI.
