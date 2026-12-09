"""Monta os specs das NF-RM 5110 (5008), 5105 (5008) e 5111 (5019) com as decisões da Maraísa (17/11/2026):
- preço de venda = preço da PQ contratual; sem item na PQ = 6.1 (5008: NF × 1,3925, LF-GSV-5008-26 r2 item 1.2;
  5019: NF × 1,25 × 1,4325 = Premissas B31, custo com IPI);
- miudezas em kg cobradas pela PQ com peso teórico desenhado (aba Memória de Peso);
- sem código no romaneio mas com item na PRT r4: terminal aéreo -> 3.1.2.7, tomadas -> 3.2.1.37 (10 A) / 3.2.1.42 (20 A, PQ),
  RJ45 -> 3.3.4.21;
- telha 0,65 em m² pela largura útil 980 mm da LM-B118-13-21382 r1; telha 0,50 no 2.12.1 (PQ).
- Item da PQ fora da PRT: fatura no próprio item da PQ e revisa a PRT, nunca no 6.1 (Maraísa 17/11)."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
AQ = r"C:\Users\GSV\AppData\Local\Temp\claude\d26178477b69b1bf\f54cdfd7-9ff6-4e15-bacc-182b62789d88\scratchpad\nf"
PQ = json.load(open(AQ + r"\pq_prt5008.json", encoding="utf-8"))
pq, prt = PQ["pq"], PQ["prt"]
PRT_R4_TOP = {"3.2.2.83": 15, "3.2.2.84": 15}           # bloco de cima do formulário r4
F5008 = "(1+0.25+0.0925+0.05)"
F5019 = "Premissas!$B$31"
TXT61_5008 = "Sem item na PQ – fornecimento diverso 6.1 (LF-GSV-5008-26 r2 item 1.2): preço = NF × (1 + TX ADM 25% + PIS/COFINS 9,25% + ISS 5%)"

# ------------------------------------------------------------------ 5110
L = json.load(open(AQ + r"\linhas5110.json", encoding="utf-8"))
ACO, COBRE, LATAO, NYLON = 7.85, 8.96, 8.5, 1.14
# tipo de sólido -> fórmula do volume (mm³) nas colunas d1..d6 = H..M
ARRUELA = "PI()/4*(H{r}^2-I{r}^2)*J{r}"
PORCA = "(SQRT(3)/2*H{r}^2-PI()/4*J{r}^2)*I{r}"
LOSANG = "(H{r}*I{r}-K{r}^2-PI()/4*L{r}^2)*J{r}+PI()/4*M{r}^2*J{r}"
AUTOBROC = "PI()/4*H{r}^2*I{r}+SQRT(3)/2*J{r}^2*K{r}+PI()/4*(L{r}^2-H{r}^2)*M{r}"
BUCHA = "PI()/4*(H{r}^2-I{r}^2)*J{r}*(1-M{r})+PI()/4*(K{r}^2-I{r}^2)*L{r}"
TERM_COMP = "PI()/4*(H{r}^2-I{r}^2)*J{r}+(K{r}*L{r}-PI()/4*10.5^2)*M{r}"
TERM_PRES = "H{r}*H{r}*I{r}-PI()/4*J{r}^2*I{r}+(H{r}*K{r}-PI()/4*11^2)*L{r}+M{r}"
MEM = {  # item do romaneio -> (material, densidade, fórmula, medidas, modelo, fonte)
    14: ("Aço carbono zincado", ACO, ARRUELA, [20.625, 10.312, 1.651], "Anel: d1 Ø ext., d2 Ø int., d3 espessura",
         "ASME B18.22.1 arruela plana tipo A, série N, 3/8\": Ø ext. 0,812\", Ø int. 0,406\", esp. 0,065\""),
    15: ("Aço carbono zincado", ACO, ARRUELA, [15.875, 7.137, 1.651], "Anel: d1 Ø ext., d2 Ø int., d3 espessura",
         "ASME B18.22.1 arruela plana tipo A, série N, 1/4\": Ø ext. 0,625\", Ø int. 0,281\", esp. 0,065\""),
    48: ("Aço carbono zincado", ACO, AUTOBROC, [4.9, 19.05, 7.94, 3.6, 14.0, 1.0],
         "Haste cil. (d1 Ø médio da rosca × d2 compr.) + cabeça sextavada (d3 chave × d4 altura) + arruela metálica (d5 Ø ext. × d6 esp.)",
         "Parafuso autobrocante #12-14 × 3/4\" cabeça sextavada 5/16\" c/ arruela de vedação: Ø #12 = 5,49 mm (rosca), Ø médio 4,9 mm; compr. 19,05 mm; arruela Ø 14 × 1 mm (borracha desprezada)"),
    51: ("Aço carbono zincado", ACO, LOSANG, [30.0, 14.0, 6.0, 5.0, 5.525, 3.0],
         "Chapa losangular d1 compr. × d2 larg. × d3 esp., cantos chanfrados d4 × d4 (2 metades = d4²), menos furo roscado Ø d5, mais pino Ø d6 × esp.",
         "Porca losangular p/ perfilado 38×38 c/ pino, rosca 1/4\"-20 UNC (furo no Ø primitivo 5,525 mm, ASME B1.1); medidas típicas de catálogo de perfilados"),
    52: ("Aço carbono zincado", ACO, LOSANG, [32.0, 16.0, 8.0, 5.0, 8.494, 3.0],
         "Chapa losangular d1 compr. × d2 larg. × d3 esp., cantos chanfrados d4 × d4, menos furo roscado Ø d5, mais pino Ø d6 × esp.",
         "Porca losangular p/ perfilado 38×38 c/ pino, rosca 3/8\"-16 UNC (furo no Ø primitivo 8,494 mm, ASME B1.1); medidas típicas de catálogo de perfilados"),
    53: ("Aço carbono zincado", ACO, PORCA, [19.05, 11.113, 11.430], "Prisma sextavado: d1 chave (entre faces), d2 altura, d3 furo (Ø primitivo da rosca)",
         "ASME B18.2.2 porca sextavada 1/2\"-13 UNC: chave 3/4\", altura 7/16\"; Ø primitivo 0,4500\" (ASME B1.1)"),
    54: ("Aço carbono zincado", ACO, PORCA, [14.288, 8.334, 8.494], "Prisma sextavado: d1 chave (entre faces), d2 altura, d3 furo (Ø primitivo da rosca)",
         "ASME B18.2.2 porca sextavada 3/8\"-16 UNC: chave 9/16\", altura 21/64\"; Ø primitivo 0,3344\" (ASME B1.1)"),
    55: ("Aço carbono zincado", ACO, PORCA, [11.113, 5.556, 5.525], "Prisma sextavado: d1 chave (entre faces), d2 altura, d3 furo (Ø primitivo da rosca)",
         "ASME B18.2.2 porca sextavada 1/4\"-20 UNC: chave 7/16\", altura 7/32\"; Ø primitivo 0,2175\" (ASME B1.1)"),
    18: ("Náilon (PA6)", NYLON, BUCHA, [6.0, 3.5, 30.0, 9.0, 1.2, 0.15],
         "Tubo d1 Ø ext. × d2 Ø int. × d3 compr., descontada a fração vazada d6 (rasgos de expansão), + aba d4 Ø × d5 esp.",
         "Bucha S6 c/ aba: Ø 6 × 30 mm (medida nominal S6), furo 3,5 mm, aba Ø 9 × 1,2 mm, rasgos 15% do corpo"),
    63: ("Cobre eletrolítico estanhado", COBRE, TERM_COMP, [13.0, 10.0, 30.0, 17.0, 20.0, 3.5],
         "Barril tubular d1 Ø ext. × d2 Ø int. × d3 compr. + palma d4 larg. × d5 compr. × d6 esp., menos furo Ø 10,5 (M10)",
         "Terminal de compressão 50 mm² 1 furo M10, 1 compressão (AXT): tubo de cobre Ø 13 × 1,5 mm de parede, palma 17 × 20 × 3,5 mm"),
    64: ("Latão (corpo e parafuso)", LATAO, TERM_PRES, [16.0, 20.0, 10.0, 22.0, 3.5, 1580.0],
         "Corpo quadrado d1 × d1 × d2 compr. menos furo do cabo Ø d3 + lingueta d1 larg. × d4 compr. × d5 esp. menos furo Ø 11 + parafuso de aperto (d6 = volume em mm³)",
         "Terminal de pressão TA-50 (Intelli) p/ cabo 50 mm²: corpo 16 × 16 × 20 mm, lingueta 22 × 3,5 mm; parafuso M8 × 16 (≈ 1.580 mm³)"),
}
SEM_COD = {62: "3.1.2.7", 65: "3.2.1.37", 66: "3.2.1.37", 67: "3.2.1.42", 30: "3.3.4.21"}
FORA_PRT = {"3.2.1.42", "3.1.2.15"}                       # itens da PQ que não estão na PRT r4 -> próprio item (revisar a PRT)
itens, mem = [], []
for k, x in enumerate(L, 1):
    r, n = x["rom"], x["nf"]
    ref = f"P{k}"
    it_rom = r["pq"]
    cod = SEM_COD.get(r["it"], it_rom if it_rom != "-" else "6.1")
    preco_nf = round((n["vtot"] + n["ipi"]) / n["qtd"], 6) if n["ipi"] else n["vunit"]
    obs_rom = ""
    if r["it"] in MEM:
        mat, dens, vol, d, modelo, fonte = MEM[r["it"]]
        mem.append(dict(ref=ref, item_rom=r["it"], desc=r["desc"], item_pq=cod, material=mat, dens=dens, modelo=modelo, d=d, vol=vol, fonte=fonte))
        conv, un = dict(tipo="kg"), "kg"
    elif cod == "3.2.1.84":
        conv, un = dict(tipo="fator", f=2), "pç"
    else:
        conv, un = dict(tipo="1:1"), (pq[cod][0] if cod in pq else "pç")
    if cod == "6.1":
        preco, item_prt, un = dict(tipo="f61", fator=F5008), "6.1", {"M": "m", "FR": "pç"}.get(n["un"], "pç")
        obs = TXT61_5008 + " – item sem código no romaneio"
    else:
        preco = dict(tipo="pq", valor=pq[cod][1])
        item_prt = cod
        prev = PRT_R4_TOP.get(cod, prt.get(cod))
        obs = f"OK – romaneio {it_rom}; preço da PQ contratual (PRT-5008 r4)" if it_rom != "-" else f"Romaneio sem item; PRT r4 prevê {cod} (decisão Maraísa 17/11): preço da PQ contratual"
        if cod in FORA_PRT:
            obs = f"Item {cod} da PQ contratual, fora da PRT r4 – faturado no próprio item; INCLUIR NA REVISÃO DA PRT"
        elif prev is not None:
            obs += f"; PRT r4 prevê {prev:g} {pq[cod][0]}"
        if conv["tipo"] == "kg":
            obs += "; peso teórico na aba Memória de Peso"
        if cod == "3.2.1.84":
            obs += "; NF em barras de 6 m = 2 pç de 3 m da PQ"
    if r["it"] == 67:
        obs = "Tomada 20 A: PQ 3.2.1.42 (tomada 2P+T 20 A 3/4\") – fora da PRT r4 (que só tem 10 A, 3.2.1.37); faturada no próprio item; INCLUIR NA REVISÃO DA PRT"
    # descrição = a do romaneio (sem a marca que vem colada na DANFE); NCM da bucha S6 = 39259090 (DANFE embaralhada)
    itens.append(dict(ref=ref, cod_nf=n["cod"], desc=r["desc"], ncm="39259090" if n["cod"] == "30565" else n["ncm"], cfop=n["cfop"], un_nf=n["un"], qtd_nf=n["qtd"],
                      preco_nf=preco_nf, nfe=n["nf"], un_prt=un, conv=conv, item_prt=item_prt, preco=preco, obs=obs,
                      item_rom=r["it"], item_rom_pq=it_rom, desc_rom=r["desc"], qtd_rom=r["qtd"], un_rom=r["un"], obs_rom=obs))
spec5110 = dict(
    romaneio="5110", romaneio_txt="2026-5110", prt_txt="PRT-5008", data_rom="17/11/2026", itens=itens, memoria=mem,
    nf_titulo="NF-e 1.135.464 (AJEL Materiais Elétricos) e NF-e 373.359 (AJEL Montagem e Automação) – itens de revenda – Romaneio 2026-5110 / PRT-5008",
    nf_subtitulo="Preços de compra conforme DANFEs (17/11/2026) – CFOP 5102 – sem IPI e sem desconto",
    nf_total_texto="Valor total informado nas NFs (25.549,51 + 5.972,73):", nf_total=31522.24,
    premissas_nf=["1.135.464 (AJEL Mat. Elétricos) | 373.359 (AJEL Montagem) – Série 1", "17/11/2026 | 17/11/2026",
                  "AJEL MATERIAIS ELETRICOS LTDA | AJEL MONTAGEM E AUTOMACAO IND. LTDA", "01.816.875/0001-29 | 09.533.616/0001-00",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "49103142 (1.135.464) | 49103245 (373.359)",
                  "1.135.464: 15/12, 29/12/26, 12/01/27 (8.516,51 + 2× 8.516,50) | 373.359: 15/12, 29/12/26, 12/01/27 (3× 1.990,91)"],
    cadastro_notas=["Revenda: preço de venda = preço unitário da PQ contratual (PRT-5008 r4), já com impostos, na unidade da PQ. Itens sem PQ: 6.1 pela LF-GSV-5008-26 r2 item 1.2 (TX ADM 25% + PIS/COFINS 9,25% + ISS 5% sobre o custo).",
                    "Itens da PQ em kg (3.2.2.83, 3.2.2.84, 3.1.2.15): peso teórico por peça na aba Memória de Peso (col. M = kg/pç); qtde em kg = peças da NF × kg/pç.",
                    "Itens da PQ fora da PRT r4 (3.1.2.15, 3.2.1.42) e quantidades acima da PRT r4 (3.2.2.84, 3.1.2.4, 3.2.1.12): faturados no próprio item da PQ – revisar a PRT."],
    fat_notas=["Como usar: escolha a Ref. (P = revenda, I = industrializado); a quantidade (na unidade da PRT) vem do Cadastro.",
               "Revenda: preço un. de venda = preço da PQ contratual (PRT-5008 r4). Itens sem PQ (6.1): custo NF × 1,3925 (LF-GSV-5008-26 r2 item 1.2).",
               "IPI é calculado por fora sobre o valor do produto e somado no TOTAL NF. Venda a consumidor final (uso/consumo): a base do ICMS inclui o IPI – validar com a contabilidade.",
               "'Acima da NF' = a soma das quantidades daquele item de revenda excede a NF de compra. Industrializados não têm controle de saldo (produto novo).",
               "Romaneio 2026-5110 (73 itens, folhas 1 a 6) – NFs de compra 1.135.464 e 373.359 (AJEL). Itens em kg: peso na aba Memória de Peso."],
    memoria_notas=["Peso teórico calculado em 17/11/2026 (pedido da Maraísa): desenho da peça em sólidos simples × densidade do material.",
                   "Densidades: aço 7,85 g/cm³; cobre 8,96 g/cm³; latão 8,5 g/cm³; náilon PA6 1,14 g/cm³. Zincagem e rosca desprezadas (furo no Ø primitivo).",
                   "Pesando uma amostra, troque as medidas (ou ponha o volume equivalente) – a NF se recalcula."],
)

# ------------------------------------------------------------------ 5105
spec5105 = dict(
    romaneio="5105", romaneio_txt="2026-5105", prt_txt="PRT-5008", data_rom="12/11/2026", memoria=[],
    itens=[dict(ref="P1", cod_nf="12129", desc="CONDULETE ALUM. FIXO 3 TIPO LB C/ROSCA C/TAMPA", ncm="76169900", cfop="5102", un_nf="PC",
                qtd_nf=10, preco_nf=247.94801, nfe="359751", un_prt="pç", conv=dict(tipo="1:1"), item_prt="6.1",
                preco=dict(tipo="f61", fator=F5008),
                obs=TXT61_5008 + " – PQ só tem condulete LB até 2\" (3.2.1.6 a 3.2.1.10)",
                item_rom=1, item_rom_pq="-", desc_rom="CONDULETE ALUM. FIXO 3 TIPO LB C/ROSCA C/TAMPA", qtd_rom=10, un_rom="PÇ",
                obs_rom="Condulete LB 3\": PQ só vai até 2\" – faturado no 6.1 (NF × 1,3925)")],
    nf_titulo="NF-e 359.751 (ALR Elétrica) – itens de revenda – Romaneio 2026-5105 / PRT-5008",
    nf_subtitulo="Preço de compra conforme DANFE (09/11/2026) – CFOP 5102",
    nf_total_texto="Valor total informado na NF:", nf_total=2479.48,
    premissas_nf=["359.751 (ALR) – Série 1", "09/11/2026", "ALR ELETRICA LTDA", "18.040.800/0001-00",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "914673 (ALR)",
                  "09/12/26, 08/01, 07/02, 09/03/27 (4× 619,87)"],
    cadastro_notas=["Revenda: preço de venda = preço unitário da PQ contratual (PRT-5008 r4). Itens sem PQ: 6.1 pela LF-GSV-5008-26 r2 item 1.2 (TX ADM 25% + PIS/COFINS 9,25% + ISS 5% sobre o custo)."],
    fat_notas=["Revenda: item sem PQ (6.1): custo NF × 1,3925 (LF-GSV-5008-26 r2 item 1.2).",
               "Romaneio 2026-5105 (1 item) – NF de compra 359.751 (ALR Elétrica)."],
)

# ------------------------------------------------------------------ 5111
TEL = [14.4, 4.035, 2.145, 6.84, 84, 62.3, 37.345]
it11 = []
for k, q in enumerate(TEL, 1):
    it11.append(dict(ref=f"P{k}", cod_nf="00000000002000", desc="TELHA GALVALUME C RESINA RT 40 0980 I 0,65", ncm="73089090", cfop="6101",
                     un_nf="M", qtd_nf=q, preco_nf=48.00, nfe="452433", un_prt="m²", conv=dict(tipo="fator", f=0.98), item_prt="2.12.2",
                     preco=dict(tipo="pq", valor=113.8302),
                     obs="OK – romaneio 2.12.2 (TP-40 galvalume 0,65); NF em metro linear × largura útil 0,98 m (LM-B118-13-21382 r1) = m²; PRT r2 prevê 250 m²",
                     item_rom=k, item_rom_pq="2.12.2", desc_rom="TELHA GALVALUME C RESINA RT 40 0980 I 0,65", qtd_rom=q, un_rom="M",
                     obs_rom=f"{q:g} m × 0,98 m de largura útil = {q*0.98:.5g} m²"))
for k, (q, p, d, item) in enumerate([(620, 0.36, "FIXADOR AUTO PERFURANTE CABECA 5 16 TRAXX M PONTA 3 12X14X3 4", 8),
                                      (800, 1.33125, "FIXADOR AUTO BROCANTE CABECA 5 16 TRAXX I PONTA 4 12 X 14 X 4", 9)], 8):
    it11.append(dict(ref=f"P{k}", cod_nf="00000000003000", desc=d, ncm="73181400", cfop="6102", un_nf="PC", qtd_nf=q, preco_nf=p, nfe="452433",
                     un_prt="pç", conv=dict(tipo="1:1"), item_prt="6.1", preco=dict(tipo="f61", fator=F5019),
                     obs="Item 6.1 (vb) sem preço unitário: preço = custo NF × (1 + TX ADM) × fator de venda (impostos + frete) – Premissas B31"
                         + (" – custo com IPI 6,5% (1,25 + 0,08125)" if p != 0.36 else ""),
                     item_rom=item, item_rom_pq="-", desc_rom=d, qtd_rom=q, un_rom="PÇ",
                     obs_rom="Parafuso autobrocante da LM (itens 2.8/2.9): sem item na PQ – 6.1"))
for k, (kg, pr, comp, m2) in enumerate([(34.464, 9.829968, "4.000", 7.84), (25.848, 9.830161, "3.000", 5.88)], 10):
    d = f"TELHA GALVALUME 0,50 TPT-40 MTL* 02 PCS X {comp}MMX{comp} - UN / 2 PC"
    it11.append(dict(ref=f"P{k}", cod_nf="075400007", desc=d, ncm="73089090", cfop="5101", un_nf="KG", qtd_nf=kg, preco_nf=pr, nfe="310692",
                     un_prt="m²", conv=dict(tipo="qtd", q=m2), item_prt="2.12.1", preco=dict(tipo="pq", valor=93.4758),
                     obs=f"Telha TP-40 0,50 – PQ contratual 2.12.1, fora da PRT r2: faturada no próprio item; INCLUIR NA REVISÃO DA PRT. 2 pç × {comp[0]},000 m × 0,98 m = {m2:g} m²",
                     item_rom=k, item_rom_pq="2.12.1", desc_rom=d, qtd_rom=kg, un_rom="KG",
                     obs_rom=f"2 pç × {comp[0]} m × 0,98 m de largura útil = {m2:g} m²"))
spec5111 = dict(
    romaneio="5111", romaneio_txt="2026-5111", prt_txt="PRT-5019", data_rom="17/11/2026", memoria=[], itens=it11,
    nf_titulo="NF-e 452.433 (Regional Telhas) e NF-e 310.692 (Perfinasa Metais) – itens de revenda – Romaneio 2026-5111 / PRT-5019",
    nf_subtitulo="Preços de compra conforme DANFEs (06/10 e 12/11/2026) – fixador 4\" com IPI 6,5% no custo",
    nf_total_texto="Valor total informado nas NFs (11.419,32 + 592,87):", nf_total=12012.19,
    premissas_nf=["452.433 (Regional Telhas) | 310.692 (Perfinasa) – Série 1", "06/10/2026 | 12/11/2026",
                  "REGIONAL TELHAS IND COM PRODS SIDERURGICOS LTDA | PERFINASA METAIS LTDA", "01.332.001/0003-68 | 02.270.981/0004-65",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "7433 (Regional) | 7579 / 051333 (Perfinasa)",
                  "Regional: 03/11, 01/12, 29/12/2026 | Perfinasa: 11/12/2026"],
    cadastro_notas=["Revenda: preço de venda = preço unitário da PQ contratual (PRT-5019 r2), já com impostos, na unidade da PQ. Telhas: m² = metro linear × largura útil 0,98 m (LM-B118-13-21382 r1).",
                    "Itens sem PQ (fixadores): 6.1 = custo NF (com IPI) × (1 + TX ADM 25%) × (1 + PIS/COFINS/ICMS 28,25% + frete 15%) – Premissas B31."],
    fat_notas=["Revenda: preço un. de venda = preço da PQ contratual (PRT-5019 r2). Itens sem PQ (6.1): custo NF × 1,790625 (Premissas B31).",
               "Telha 0,50 (2.12.1): item da PQ fora da PRT r2 – faturada no próprio item; incluir na revisão da PRT.",
               "Romaneio 2026-5111 (11 itens) – NFs de compra 452.433 (Regional Telhas) e 310.692 (Perfinasa)."],
)
for nome, s in (("5110", spec5110), ("5105", spec5105), ("5111", spec5111)):
    json.dump(s, open(AQ + rf"\spec{nome}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(nome, len(s["itens"]), "itens,", len(s["memoria"]), "na memória de peso")
