# -*- coding: utf-8 -*-
"""Spec da NF-RM-NF1143296-5037 (09/12/2026): NF-e 1.143.296 AJEL (08/12/2026, pedido 49103930), 11 itens de aterramento da expansão
do depósito de lubrificantes, R$ 1.817,59, sem IPI, sem romaneio. João: PRT_5037 (R.1 aprovada 01/12).
- PQ da R.1: cabo nu 50 mm² → 3.1.1.4; caixa de inspeção + tampa → 3.1.2.5 ("com tampa": tampa sem linha própria, como a 5117);
  conector 5/8"-70 mm² (cabo-haste) → 3.1.2.2 (grampo cabo-haste #25-70 mm²).
- Demais na LF da 5037 (arquivo LF-GSV-5037-26.xlsx, cabeçalho LF-GSV-5065-26 rev.0, total = 6.1 da R.1 R$ 1.064,50) → 6.1 × 1,85,
  fator da LF (25% + ICMS 19 + IPI 9,75 + PIS 1,65 + COFINS 7,6 + frete 10)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
F = 1.85
PQ = {"3.1.1.4": ("m", 64.70027388), "3.1.2.2": ("pç", 37.10589696), "3.1.2.5": ("pç", 38.98626336)}
#      cód, descrição (DANFE, sem marca), NCM, UN, qtd, v. unit., v. total, destino, linha da LF
L = [("633", "ARRUELA LISA ZINCADA 1/4", "73182200", "PC", 3, 0.098124, 0.29, "6.1", "1.6 arruela lisa 1/4\""),
     ("32161", "CABO DE COBRE NU 50MM2 7F NBR6524", "74130000", "M", 20, 56.692426, 1133.85, "3.1.1.4", None),
     ("38634", "CAIXA INSPECAO ATERRAM 300X300MM CONICA", "85354090", "PC", 1, 31.316186, 31.32, "3.1.2.5", None),
     ("33837", "CONECTOR COMP ATERRAM 35-70MM2//16-70MM2", "85359090", "PC", 6, 22.973323, 137.84, "6.1", "1.2 conector cabo-cabo 50 mm²"),
     ("33836", "CONECTOR COMP ATERRAM 5/8\"-70MM2 SACG", "85359090", "PC", 1, 43.716618, 43.72, "3.1.2.2", None),
     ("36857", "CONECTOR COMP ATERRAM 95-120//95-120MM2", "85359090", "PC", 3, 36.912018, 110.74, "6.1", "1.3 conector cabo-haste (3 un)"),
     ("3596", "FITA DE ADVERTENCIA 100M PT/AM", "39201010", "RL", 1, 48.196767, 48.20, "6.1", "1.9 fita subterrânea"),
     ("42869", "HASTE COBREADA 12,7MMX3M A/C", "73262000", "BR", 3, 87.004357, 261.01, "6.1", "1.1 haste 5/8\" x 3 m"),
     ("16909", "PARAF. P/BUCHA S10 1/4X55MM SEXT", "73181500", "PC", 3, 0.336048, 1.01, "6.1", "1.5 parafuso 1/4\""),
     ("8318", "PORCA SEXT. ZINCADA 1/4 MQ", "73181600", "PC", 3, 0.107868, 0.32, "6.1", "1.7 porca 1/4\""),
     ("17859", "TAMPA CAIXA DE INSPECAO 300MM FERRO FUND", "85354090", "PC", 1, 49.288554, 49.29, "tampa", None)]
assert round(sum(x[6] for x in L), 2) == 1817.59
itens = []
for k, (cod, desc, ncm, un, q, vu, vt, dest, lf) in enumerate(L, 1):
    it = dict(ref=f"P{k}", cod_nf=cod, desc=desc, ncm=ncm, cfop="5102", un_nf=un, qtd_nf=q, preco_nf=round(vt / q, 6), nfe="1143296",
              item_rom=k, item_rom_pq="-", desc_rom=desc, qtd_rom=q, un_rom=un, conv=dict(tipo="1:1"))
    if dest == "tampa":
        it.update(fat=False, incluso_em=["P3"], un_prt="pç", item_prt="incluída na caixa de inspeção com tampa (3.1.2.5)",
                  preco=dict(tipo="pq", valor=0), obs="Tampa da caixa: o 3.1.2.5 é 'caixa de inspeção COM tampa'; faturada junto da P3, sem linha própria",
                  obs_rom="Sem linha própria: vai dentro da caixa de inspeção P3 (3.1.2.5 com tampa)")
    elif dest == "6.1":
        it.update(un_prt={"PC": "pç", "M": "m"}.get(un, un.lower()), item_prt="6.1", preco=dict(tipo="61", fator=F),
                  obs=f"PRT-5037 R.1: 6.1 pela LF da 5037 (cabeçalho LF-GSV-5065-26 rev.0), linha {lf}. Custo NF × 1,85 (fator da LF)")
    else:
        u, p = PQ[dest]
        it.update(un_prt=u, item_prt=dest, preco=dict(tipo="pq", valor=p), obs=f"PRT-5037 R.1 item {dest} (preço da PQ)")
        if dest == "3.1.2.5":
            it.update(custo_mais=["P11"], desc_fat="CAIXA INSPECAO ATERRAM 300X300MM CONICA COM TAMPA FERRO FUNDIDO")
        if dest == "3.1.2.2":
            it["obs"] += ": conector de compressão cabo-haste 5/8\"-70 mm² = grampo cabo-haste #25-70 mm² da R.1"
    itens.append(it)
spec = dict(
    romaneio="NF1143296", romaneio_txt="a emitir (NF-e 1.143.296)", prt_txt="PRT_5037 - FORNECIMENTO E MONTAGEM DE COBERTURA METALICA",
    data_rom="romaneio ainda não emitido",
    itens=itens, memoria=[],
    nf_titulo="NF-e 1.143.296 (AJEL) – material de aterramento da expansão do depósito de lubrificantes – PRT_5037",
    nf_subtitulo="11 linhas da DANFE; sem IPI (produtos R$ 1.817,59).",
    nf_total_texto="Valor total da NF de compra:", nf_total=1817.59,
    premissas_nf=["1.143.296 (AJEL) – Série 1", "08/12/2026", "AJEL MATERIAIS ELÉTRICOS LTDA", "01.816.875/0001-29",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "Pedido 49103930",
                  "29/12/26 R$ 605,87; 05/01/27 e 19/01/27 R$ 605,86"],
    cadastro_notas=["Itens da PQ na PRT-5037 R.1: 3.1.1.4 (cabo nu 50 mm²), 3.1.2.2 (conector cabo-haste) e 3.1.2.5 (caixa de inspeção com tampa; a tampa vai dentro).",
                    "Demais itens: 6.1 pela LF da 5037 (cabeçalho LF-GSV-5065-26 rev.0, R$ 1.064,50 = 6.1 da R.1), preço = custo NF × 1,85 (fator da LF).",
                    "6.1 da R.1 = R$ 1.064,50, dos quais R$ 320,00 já foram na NF 5104 (fixador): esta NF passa o saldo do 6.1 → revisão da PRT."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): material de aterramento comprado da AJEL e repassado sem fabricação da GSV.",
               "Itens da PQ: preço da PQ (2 casas). 6.1: custo NF × 1,85 (2 casas). Linha = ROUND(Qtde × preço, 2).",
               "Romaneio ainda não emitido. NF de compra 1.143.296 (AJEL)."],
)
json.dump(spec, open(os.path.join(AQUI, "spec1143296.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
