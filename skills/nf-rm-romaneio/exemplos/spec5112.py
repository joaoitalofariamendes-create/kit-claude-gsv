"""Spec da NF-RM-5112-5019 (estojos e hastes de chumbador químico da ALF, NFs 146.574 e 146.693).
Decisões da Maraísa (17/11/2026): preço da PQ por kg no item do romaneio (2.23.1 / 2.23.5 / 2.23.9; item fora da PRT fica no
próprio item e revisa a PRT); peso = peso líquido declarado na NF de compra, repartido por linha na proporção do peso
desenhado (estojo = barra no Ø primitivo × L + 2 porcas pesadas A194 2H + 2 arruelas F436; haste = barra + 1 porca + 1 arruela)."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
AQ = r"C:\Users\GSV\AppData\Local\Temp\claude\d26178477b69b1bf\f54cdfd7-9ff6-4e15-bacc-182b62789d88\scratchpad\nf"
PQ = {"2.23.1": 148.797, "2.23.5": 158.3208, "2.23.9": 163.3203}
DP = {"1/2": 11.430, "5/8": 14.376, "3/4": 17.399, "7/8": 20.391}                       # Ø primitivo UNC, ASME B1.1
NUT = {"1/2": (22.225, 12.303), "5/8": (26.988, 15.478), "3/4": (31.750, 18.653), "7/8": (36.513, 21.828)}   # porca pesada ASME B18.2.2
WSH = {"1/2": (26.988, 13.494), "5/8": (33.338, 16.669), "3/4": (37.306, 20.638), "7/8": (44.450, 23.813)}   # ASTM F436
ROSCA = {"1/2": "1/2-13", "5/8": "5/8-11", "3/4": "3/4-10", "7/8": "7/8-9"}
#        cód NF, descrição NF, Ø, L mm, qtd CT, valor produtos, IPI, NF, CFOP, item PQ, tipo
L = [("50761", "ESTOJO A193 B7 UNC 3/4-10 X 4-1/4' (108MM) C/2 POR. A194 2H E 2ARR F436 EN", "3/4", 108, 0.40, 291.59, 18.95, "146574", "6101", "2.23.5", "E"),
     ("50717", "ESTOJO A193 B7 UNC 5/8-11 X 3-1/2' (89MM) C/2 POR. A194 2H E 2ARR F436 EN", "5/8", 89, 0.04, 18.31, 1.19, "146574", "6101", "2.23.5", "E"),
     ("50758", "ESTOJO A193 B7 UNC 3/4-10 X 3-1/2' (89MM) C/2 POR. A194 2H E 2ARR F436 EN", "3/4", 89, 0.32, 215.94, 14.04, "146574", "6101", "2.23.5", "E"),
     ("50759", "ESTOJO A193 B7 UNC 3/4-10 X 3-3/4' (95MM) C/2 POR. A194 2H E 2ARR F436 EN", "3/4", 95, 0.48, 333.27, 21.66, "146574", "6101", "2.23.5", "E"),
     ("50772", "ESTOJO A193 B7 UNC 3/4-10 X 7' (178MM) C/2 POR. A194 2H E 2ARR F436 EN", "3/4", 178, 0.16, 154.77, 10.06, "146574", "6101", "2.23.5", "E"),
     ("50802", "ESTOJO A193 B7 UNC 7/8-9 X 4-1/4' (108MM) C/2 POR. A194 2H E 2ARR F436 EN", "7/8", 108, 1.92, 2030.03, 131.95, "146574", "6101", "2.23.9", "E"),
     ("50804", "ESTOJO A193 B7 UNC 7/8-9 X 4-3/4' (121MM) C/2 POR. A194 2H E 2ARR F436 EN", "7/8", 121, 0.12, 134.02, 8.71, "146574", "6101", "2.23.9", "E"),
     ("50825", "ESTOJO A193 B7 UNC 7/8-9 X 10' (254MM) C/2 POR. A194 2H E 2ARR F436 EN", "7/8", 254, 0.24, 420.09, 27.31, "146574", "6101", "2.23.9", "E"),
     ("50808", "ESTOJO A193 B7 UNC 7/8-9 X 5-3/4' (146MM) C/2 POR. A194 2H E 2ARR F436 EN", "7/8", 146, 0.24, 293.78, 19.10, "146574", "6101", "2.23.9", "E"),
     ("50815", "ESTOJO A193 B7 UNC 7/8-9 X 7-1/2' (191MM) C/2 POR. A194 2H E 2ARR F436 EN", "7/8", 191, 0.24, 345.24, 22.44, "146574", "6101", "2.23.9", "E"),
     ("91660", "HASTE QUIMICO PONTA LAPIS A193 GR.B7 UNC 1/2-13 X 180MM C/1 PO 2H E 1AR. F436 ZB + AMPOLA", "1/2", 180, 0.5, 797.50, 51.84, "146693", "6102", "2.23.1", "H"),
     ("91666", "HASTE QUIMICO PONTA LAPIS A193 GR.B7 UNC 5/8-11 X 220MM C/1 PO 2H E 1AR. F436 ZB + AMPOLA", "5/8", 220, 1.0, 2450.00, 159.25, "146693", "6102", "2.23.5", "H"),
     ("91663", "HASTE QUIMICO PONTA LAPIS A193 GR.B7 UNC 1/2-13 X 114MM C/1 PO 2H E 1AR. F436 ZB + AMPOLA", "1/2", 114, 0.5, 775.00, 50.38, "146693", "6102", "2.23.1", "H")]
assert abs(sum(x[5] + x[6] for x in L) - 8796.42) < 0.005
PRT_R2 = {"2.23.5": "PRT r2 prevê 80 kg (65,56 kg já na NF 5062)", "2.23.9": "PRT r2 prevê 200 kg"}
itens, mem = [], []
for k, (cod, desc, d, comp, q, vt, ipi, nf, cfop, item, tipo) in enumerate(L, 1):
    ref = f"P{k}"
    n = 2 if tipo == "E" else 1
    vol = ("PI()/4*H{r}^2*I{r}+" + str(n) + "*((SQRT(3)/2*J{r}^2-PI()/4*H{r}^2)*K{r}+PI()/4*(L{r}^2-M{r}^2)*3.454)")
    S, m = NUT[d]; De, Di = WSH[d]
    mem.append(dict(ref=ref, item_rom=k, desc=desc, item_pq=item, material="Aço liga A193 B7 / A194 2H / F436", dens=7.85, d=[DP[d], comp, S, m, De, Di],
                    modelo=(f"{'Estojo' if tipo == 'E' else 'Haste'}: barra Ø d1 (primitivo) × d2 + {n} porca(s) pesada(s) (chave d3 × altura d4) + "
                            f"{n} arruela(s) F436 (Ø ext. d5, Ø int. d6, esp. 3,454)"),
                    vol=vol, pc=100, grupo=nf, peso_nf=233.210 if nf == "146574" else 48.755,
                    fonte=(f"Rosca {ROSCA[d]} UNC (Ø primitivo ASME B1.1); porca pesada ASME B18.2.2; arruela ASTM F436 (esp. nominal 0,136\"). "
                           f"Peso ajustado ao peso líquido da NF {nf} (col. S)" + (" – inclui a ampola" if tipo == "H" else ""))))
    obs = f"OK – romaneio {item} (parafusaria ASTM em kg); preço da PQ contratual; peso na aba Memória de Peso (peso líquido da NF)"
    if item == "2.23.1":
        obs = "Item 2.23.1 da PQ contratual (≤ 1/2\"), fora da PRT r2 – faturado no próprio item; INCLUIR NA REVISÃO DA PRT"
    elif item in PRT_R2:
        obs += "; " + PRT_R2[item]
    itens.append(dict(ref=ref, cod_nf=cod, desc=desc, ncm="73181500" if tipo == "E" else "73181900", cfop=cfop, un_nf="CT", qtd_nf=q,
                      preco_nf=round((vt + ipi) / q, 6), nfe=nf, un_prt="kg", conv=dict(tipo="kg"), item_prt=item,
                      preco=dict(tipo="pq", valor=PQ[item]), obs=obs, item_rom=k, item_rom_pq=item, desc_rom=desc, qtd_rom=q, un_rom="CT",
                      obs_rom=f"{q:g} CT = {round(q * 100)} pç"))
spec = dict(
    romaneio="5112", romaneio_txt="2026-5112", prt_txt="PRT-5019", data_rom="17/11/2026", itens=itens, memoria=mem,
    nf_titulo="NF-e 146.574 e NF-e 146.693 (ALF Indústria e Comércio de Fixadores) – itens de revenda – Romaneio 2026-5112 / PRT-5019",
    nf_subtitulo="Preços de compra conforme DANFEs (11 e 12/11/2026), por cento (CT = 100 pç), com IPI 6,5% no custo",
    nf_total_texto="Valor total informado nas NFs (4.512,45 + 4.283,97):", nf_total=8796.42,
    premissas_nf=["146.574 | 146.693 (ALF) – Série 1", "11/11/2026 | 12/11/2026", "ALF INDÚSTRIA E COMÉRCIO DE FIXADORES", "10.967.516/0001-63",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "7535 (146.574) | 7524 (146.693)",
                  "146.574: 25/11 (2.393,93) e 09/12/26 (2.118,52) | 146.693: 26/11 (2.272,72) e 10/12/26 (2.011,25)"],
    cadastro_notas=["Revenda: preço de venda = preço unitário da PQ contratual (PRT-5019 r2) por kg – itens 2.23.1, 2.23.5 e 2.23.9 conforme o romaneio.",
                    "Peso: peso líquido declarado nas NFs de compra (233,210 kg e 48,755 kg), repartido por linha na proporção do peso desenhado (aba Memória de Peso). Col. M = kg por cento (CT).",
                    "2.23.1 (hastes 1/2\") é item da PQ fora da PRT r2 e o 2.23.5 passa da quantidade da r2 – revisar a PRT."],
    fat_notas=["Revenda: preço un. de venda = preço da PQ contratual (PRT-5019 r2), em kg. Quantidade em kg pela aba Memória de Peso.",
               "IPI é calculado por fora sobre o valor do produto e somado no TOTAL NF. Venda a consumidor final (uso/consumo): a base do ICMS inclui o IPI – validar com a contabilidade.",
               "Romaneio 2026-5112 (13 itens: 416 estojos e 200 hastes de chumbador químico) – NFs de compra 146.574 e 146.693 (ALF)."],
    memoria_notas=["Peso teórico desenhado × fator de ajuste = peso líquido declarado na NF de compra (decisão da Maraísa, 17/11/2026).",
                   "O teórico fica ≈ 6% acima do real porque a barra roscada é desenhada no Ø primitivo e os chanfros das porcas não são descontados.",
                   "Hastes de chumbador químico: o peso líquido da NF 146.693 inclui a ampola de resina."],
)
json.dump(spec, open(AQ + r"\spec5112.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(itens))
