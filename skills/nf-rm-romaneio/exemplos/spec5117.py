"""Spec da NF-RM-5117-5055 (AJEL NF-e 1.136.678, 28 itens elétricos, revenda → NF de outras saídas 5949/041).
Decisões da Maraísa (23/11/2026): tampas cegas faturadas junto do condulete (PQ = "condulete COM tampa"), sem linha própria;
peso teórico agora nos itens em kg; parafuso 3/8" x 2.1/2" e arruela 3/8" no 2.23.1 (aprovado na R.0) em vez do 3.2.2.84 do
romaneio; NCM do borne sindal 72142000 (vergalhão) → 85369090 só na aba Faturamento.
Sem item na PQ → 6.1 = custo × 1,790625 (a LF-5055 só tem duas válvulas: vale a regra do contrato 1,25 × 1,4325)."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
F61 = 1.790625
R0 = {"3.2.1.12": 47, "3.2.1.13": 15, "3.2.1.17": 47, "3.2.1.18": 15, "3.2.1.23": 9, "3.2.1.106": 80, "3.2.2.21": 18}
#      cód, descrição (romaneio = DANFE sem a marca), NCM DANFE, UN, qtd, v. unit., v. total, item rom., item PQ ("6.1", "inc")
L = [("46958", 'ABRACADEIRA TIPO U VERGALHAO 3/4"X1/4', "73089010", "PC", 90, 1.757555, 158.18, 12, "3.2.1.106"),
     ("46959", 'ABRACADEIRA TIPO U VERGALHAO 01"X1/4', "73089010", "PC", 49, 1.709622, 83.77, 18, "3.2.1.108"),
     ("45041", 'ARRUELA ALUMINIO 1"', "79070010", "PC", 5, 0.999381, 5.00, 1, "3.2.2.3"),
     ("30146", "ARRUELA FERRO LISA 3/8 ZINCADA", "73182200", "PC", 20, 0.238116, 4.76, 19, "2.23.1"),
     ("8223", "BORNE SINDAL 4MM2 CT-0433 DECORLUX", "72142000", "PC", 5, 3.041187, 15.21, 27, "3.2.2.83"),
     ("6161", 'BUCHA ALUMINIO 01"', "76090000", "PC", 5, 1.807341, 9.04, 2, "3.2.2.9"),
     ("30568", "BUCHA PLASTICA S12 C/ABA", "39259090", "PC", 20, 0.111621, 2.23, 20, "3.2.2.83"),
     ("5174", "CABO FLEXIVEL 750V 1,0MM2 PT", "85444900", "M", 20, 1.257658, 25.15, 17, "6.1"),
     ("4815", 'CONDULETE AL C/R LL 3/4" S/TP', "76090000", "PC", 57, 13.259651, 755.80, 4, "3.2.1.12"),
     ("4816", 'CONDULETE AL C/R LL 01" S/TP', "76090000", "PC", 15, 20.192524, 302.89, 21, "3.2.1.13"),
     ("6180", 'CONDULETE AL C/R LR 3/4" S/TP', "76090000", "PC", 57, 13.259651, 755.80, 6, "3.2.1.17"),
     ("7728", 'CONDULETE AL C/R LR 01" S/TP', "76090000", "PC", 15, 20.192424, 302.89, 22, "3.2.1.18"),
     ("6151", 'CONDULETE AL C/R T 01" S/TP', "76090000", "PC", 9, 22.212322, 199.91, 23, "3.2.1.23"),
     ("3697", 'CONECTOR MACHO FIXO 1/2" LATAO', "74122000", "PC", 3, 11.913140, 35.74, 8, "6.1"),
     ("4079", 'CONECTOR MACHO FIXO 01" LATAO', "74122000", "PC", 15, 20.777053, 311.66, 7, "3.2.2.31"),
     ("39065", 'CONECTOR MACHO GIRATORIO 1/2" ZAMAK', "74122000", "PC", 10, 11.363069, 113.63, 28, "6.1"),
     ("1870", 'CONECTOR MACHO GIRATORIO 01" CMGR', "74122000", "PC", 5, 29.749385, 148.75, 10, "3.2.2.35"),
     ("39067", 'CONECTOR MACHO GIRATORIO 01" ZAMAK', "74122000", "PC", 10, 13.808152, 138.08, 9, "3.2.2.35"),
     ("1865", 'ELETRODUTO COPEX 01" PT', "83071090", "M", 3, 10.140164, 30.42, 11, "3.2.1.64"),
     ("4465", 'LUVA GALV A FOGO 3/4"', "73071920", "PC", 32, 1.915671, 61.30, 14, "3.2.2.84"),
     ("4466", 'LUVA GALV A FOGO 01"', "73071920", "PC", 5, 1.948000, 9.74, 13, "3.2.2.84"),
     ("27990", "PARAFUSO SEXT 3/8X2.1/2''", "73181500", "PC", 20, 1.467889, 29.36, 24, "2.23.1"),
     ("28737", "PRENSA CABO ALUMINIO 1/2'", "76090000", "PC", 5, 7.380996, 36.90, 15, "3.2.2.16"),
     ("4041", 'PRENSA CABO ALUMINIO 3/4"', "76090000", "PC", 20, 9.013557, 180.27, 16, "3.2.2.17"),
     ("4383", 'REDUCAO ALUM C/ROSCA 3/4"X1/2" WETZEL', "76090000", "PC", 17, 4.221175, 71.76, 3, "6.1"),
     ("25084", 'REDUCAO ALUM C/ROSCA 01"X3/4" TRAMONTINA', "76090000", "PC", 18, 5.592102, 100.66, 25, "3.2.2.21"),
     ("25071", 'TAMPA ALUM 3/4" CEGA TRAMONTINA', "76090000", "PC", 114, 3.995081, 455.44, 5, "inc"),
     ("25072", 'TAMPA ALUM 01" CEGA TRAMONTINA', "76090000", "PC", 39, 5.413150, 211.11, 26, "inc")]
assert len(L) == 28 and all(round(q * u, 2) == t for _, _, _, _, q, u, t, _, _ in L)
assert round(sum(x[6] for x in L), 2) == 4555.45
ROM_PQ = {12: "3.2.1.106", 18: "3.2.1.108", 1: "3.2.2.3", 19: "3.2.2.84", 27: "3.2.2.83", 2: "3.2.2.9", 20: "3.2.2.83", 17: "-",
          4: "3.2.1.12", 21: "3.2.1.13", 6: "3.2.1.17", 22: "3.2.1.18", 23: "3.2.1.23", 8: "-", 7: "3.2.2.31", 28: "-",
          10: "3.2.2.35", 9: "3.2.2.35", 11: "3.2.1.64", 14: "3.2.2.84", 13: "3.2.2.84", 24: "3.2.2.84", 15: "3.2.2.16",
          16: "3.2.2.17", 3: "-", 25: "3.2.2.21", 5: "-", 26: "-"}
TAMPA = {"P27": ["P9", "P11"], "P28": ["P10", "P12", "P13"]}             # 114 = 57 LL + 57 LR (3/4"); 39 = 15 + 15 + 9 (1")
HOST = {h: t for t, hs in TAMPA.items() for h in hs}
SEM_PQ = {8: 'a PQ só tem cabo 450/750V a partir de 2,5 mm² (3.3.2.1)', 14: 'a PQ não tem conector macho fixo 1/2" (3.2.2.31/34 = 1" e 3/4")',
          16: 'a PQ não tem conector macho giratório 1/2" (3.2.2.35/38 = 1" e 3/4")', 25: 'a PQ não tem redução 3/4"x1/2" (3.2.2.21 começa em 1"x3/4")'}

# ---------------------------------------------------------------- memória de peso (teórico, decisão da Maraísa 23/11)
ANEL = "=PI()/4*(H{r}^2-I{r}^2)*J{r}"
MEM = {
    "P4": dict(material="Aço carbono zincado", dens=7.85, d=[20.625, 10.312, 1.651], vol=ANEL,
               modelo="Anel: d1 Ø ext., d2 Ø int., d3 espessura",
               fonte='ASME B18.22.1 arruela plana tipo A, série N, 3/8": Ø ext. 0,812", Ø int. 0,406", esp. 0,065" (mesma medida da 5110)'),
    "P5": dict(material="Latão + polipropileno", dens=8.5, d=[110, 10, 13, 5.5, 4.0, 0.45],
               vol="=H{r}*I{r}*J{r}*(1-M{r})*0.91/8.5+12*PI()/4*(K{r}^2-L{r}^2)*9+24*PI()/4*3^2*6",
               modelo=("Barra sindal 12 polos: corpo de PP d1 × d2 × d3 com fração vazada d6 (densidade 0,91 convertida em volume de "
                       "latão) + 12 buchas de latão Ø ext. d4 × Ø int. d5 × 9 + 24 parafusos M3 × 6"),
               fonte=("Medidas típicas de conector sindal 4 mm² de 12 polos (sem catálogo da Decorlux CT-0433 – confirmar o nº de "
                      "polos e pesar uma barra)")),
    "P7": dict(material="Náilon (PA6)", dens=1.14, d=[12, 6.5, 60, 17, 2, 0.15],
               vol="=PI()/4*(H{r}^2-I{r}^2)*J{r}*(1-M{r})+PI()/4*(K{r}^2-I{r}^2)*L{r}",
               modelo="Tubo d1 Ø ext. × d2 Ø int. × d3 compr., descontada a fração vazada d6 (fendas) + aba Ø d4 × esp. d5",
               fonte="Bucha S12 c/ aba: Ø 12 × 60 mm (medida nominal S12), furo 6,5 mm, aba Ø 17 × 2 mm, 15% vazado (mesmo modelo da S6 na 5110)"),
    "P20": dict(material="Aço carbono galvanizado a fogo", dens=7.85, d=[31.0, 25.279, 38], vol=ANEL,
                modelo="Tubo: d1 Ø ext., d2 Ø int. (Ø primitivo da rosca BSP), d3 comprimento",
                fonte=('Rosca BSP 3/4"-14 (ISO 228-1, Ø primitivo 25,279 mm); Ø ext. 31 mm e compr. 38 mm estimados para luva de '
                       "eletroduto galvanizada a fogo (sem catálogo da Elecon) – pesar uma amostra e corrigir d1/d3")),
    "P21": dict(material="Aço carbono galvanizado a fogo", dens=7.85, d=[38.0, 31.770, 44], vol=ANEL,
                modelo="Tubo: d1 Ø ext., d2 Ø int. (Ø primitivo da rosca BSP), d3 comprimento",
                fonte=('Rosca BSP 1"-11 (ISO 228-1, Ø primitivo 31,770 mm); Ø ext. 38 mm e compr. 44 mm estimados para luva de '
                       "eletroduto galvanizada a fogo (sem catálogo da Elecon) – pesar uma amostra e corrigir d1/d3")),
    "P22": dict(material="Aço carbono zincado", dens=7.85, d=[14.288, 5.953, 8.494, 63.5], vol="=SQRT(3)/2*H{r}^2*I{r}+PI()/4*J{r}^2*K{r}",
                modelo="Cabeça sextavada (d1 chave × d2 altura) + haste Ø d3 (primitivo) × d4 compr.",
                fonte=('ASME B18.2.1 parafuso sextavado 3/8"-16 UNC: chave 9/16", cabeça 15/64"; haste no Ø primitivo 0,3344" '
                       '(ASME B1.1) × 2.1/2" (rosca inteira, como na LM do projeto)')),
}

itens, mem = [], []
for k, (cod, desc, ncm, un, q, vu, vt, irom, ipq) in enumerate(L, 1):
    ref = f"P{k}"
    it = dict(ref=ref, cod_nf=cod, desc=desc, ncm=ncm, cfop="5102", un_nf=un, qtd_nf=q, preco_nf=vu, nfe="1136678",
              item_rom=irom, item_rom_pq=ROM_PQ[irom], desc_rom=desc, qtd_rom=q, un_rom="M" if un == "M" else "PÇ")
    if ipq == "inc":
        hs = TAMPA[ref]
        it.update(fat=False, incluso_em=hs, un_prt="pç", conv=dict(tipo="1:1"), item_prt="incluída no condulete com tampa",
                  preco=dict(tipo="pq", valor=0),
                  obs=f"Tampa do condulete: o item da PQ é 'condulete COM tampa'; faturada junto das Ref. {', '.join(hs)}, sem linha própria na NF",
                  obs_rom=f"Sem linha própria: vai dentro dos conduletes {', '.join(hs)} (1 tampa por condulete; decisão da Maraísa 23/11)")
    elif ipq == "6.1":
        it.update(un_prt=un.lower() if un == "M" else "pç", conv=dict(tipo="1:1"), item_prt="6.1", preco=dict(tipo="61", fator=F61),
                  obs=f"Sem item na PQ ({SEM_PQ[k]}) → 6.1 = custo NF × 1,790625; precisa de mapa de cotação ou OK do gestor")
    else:
        pq = PQ[ipq]
        kg = pq["und"].lower() == "kg"
        it.update(un_prt=pq["und"].lower(), conv=dict(tipo="kg") if kg else dict(tipo="1:1"), item_prt=ipq,
                  preco=dict(tipo="pq", valor=pq["preco"]))
        if ipq == "2.23.1":
            it["obs"] = ("Romaneio indica 3.2.2.84; faturado no 2.23.1 (aprovado na PRT-5055 R.0 com 0,865 kg; decisão da Maraísa 23/11). "
                         "Peso teórico na aba Memória de Peso")
        elif ipq in R0:
            it["obs"] = (f"OK – PRT-5055 R.0 ({R0[ipq]} pç)" if q <= R0[ipq] else
                         f"Passa da PRT-5055 R.0 ({q} de {R0[ipq]} pç): incluir na revisão da PRT")
        elif ipq == "3.2.1.108":
            it["obs"] = ('Item da PQ (grampo U 1") fora da R.0: a R.0 lançou os 49 grampos de 1" da LM no 3.2.1.107 (que é 1/2"); '
                         "corrigir na revisão da PRT")
        else:
            it["obs"] = "Item da PQ contratual fora da PRT-5055 R.0: faturado no próprio item; incluir na revisão da PRT"
        if kg and ipq != "2.23.1":
            it["obs"] += ". Peso teórico na aba Memória de Peso"
        if ref in HOST:
            it["custo_mais"] = [HOST[ref]]
            it["desc_fat"] = desc.replace(" S/TP", " COM TAMPA CEGA")
            it["obs"] += f"; NF de venda: condulete com tampa (tampa = Ref. {HOST[ref]}, comprada à parte)"
        if kg:
            m = MEM[ref]
            mem.append(dict(ref=ref, item_rom=irom, desc=desc, item_pq=ipq, **m))
    if ref == "P5":
        it["ncm_fat"] = ["85369090", "NCM da DANFE AJEL 1.136.678 = 72142000 (barras de ferro/vergalhão), incompatível com borne "
                                     "sindal. Corrigido para 85369090 (conectores para tensão ≤ 1 kV), decisão da Maraísa 23/11. "
                                     "Aba NF Compra mantém o NCM da DANFE."]
    if irom == 24 or irom == 19:
        it["obs_rom"] = "Romaneio: 3.2.2.84; faturado no 2.23.1 (aprovado na R.0)"
    itens.append(it)

spec = dict(
    romaneio="5117", romaneio_txt="2026-5117", prt_txt="PRT_5055 - PROJETO LEAK DETECTION", data_rom="23/11/2026", itens=itens, memoria=mem,
    nf_titulo="NF-e 1.136.678 (AJEL Materiais Elétricos) – itens de revenda – Romaneio 2026-5117 / PRT_5055",
    nf_subtitulo="Preços de compra conforme DANFE de 19/11/2026 (sem IPI). Descrição sem a marca, como no romaneio.",
    nf_total_texto="Valor total informado na NF:", nf_total=4555.45,
    premissas_nf=["1.136.678 (AJEL) – Série 1", "19/11/2026", "AJEL MATERIAIS ELÉTRICOS LTDA", "01.816.875/0001-29",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "49103322 (AJEL)",
                  "10/12, 17/12 e 31/12/26 (1.518,49 / 1.518,48 / 1.518,48)"],
    cadastro_notas=["Revenda: preço de venda = preço unitário da PQ contratual na unidade da PQ. Sem item na PQ: 6.1 = custo da NF × 1,790625 "
                    "(regra do contrato 1,25 × 1,4325; a LF-5055 só tem duas válvulas).",
                    "Itens em kg (2.23.1 e 3.2.2.83/84): peso teórico desenhado na aba Memória de Peso (decisão da Maraísa, 23/11).",
                    "Tampas cegas (P27, P28): o item da PQ é 'condulete COM tampa'; o custo da tampa entra no condulete (col. G) e "
                    "ela não tem linha própria na NF de venda."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): material comprado da AJEL e repassado sem fabricação da GSV.",
               "Preço un. de venda = preço da PQ contratual (2 casas). Valor da linha = ROUND(Qtde × preço, 2), como na NF; itens em kg "
               "com 4 casas.",
               "Romaneio 2026-5117 (28 itens) – NF de compra 1.136.678 (AJEL). As 153 tampas cegas vão dentro das linhas de condulete "
               "(26 linhas na NF de venda).",
               "Borne sindal: NCM corrigido para 85369090 (a DANFE trouxe 72142000, de vergalhão)."],
    memoria_notas=["Peso teórico calculado em 23/11/2026 (decisão da Maraísa): sólidos simples × densidade. Aço 7,85; latão 8,5; náilon 1,14; "
                   "PP 0,91 g/cm³.",
                   "As luvas e o borne não têm catálogo do fabricante: medidas típicas estimadas. Pesando uma amostra, troque as medidas "
                   "amarelas – a quantidade em kg e a NF se recalculam."],
)
json.dump(spec, open(os.path.join(AQUI, "spec5117.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(itens), "itens |", sum(1 for i in itens if i.get("fat", True)), "linhas na NF de venda |", len(mem), "em kg")
