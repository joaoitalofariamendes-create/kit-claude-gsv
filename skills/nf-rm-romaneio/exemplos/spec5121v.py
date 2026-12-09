# -*- coding: utf-8 -*-
"""Spec da NF-RM-5121-5055-valvulas (28/11/2026): as 2 válvulas esfera do romaneio 5121 (NF-e 120.740 Goiânia Tubos), comprado
e repassado sem fabricação → NF de outras saídas 5949/041. Decisões da Maraísa (28/11): NF separada dos tubos/conexões (que vão na
NF de venda 5101, NF-RM-5121-5055); 6.1 = custo × 1,85, o fator embutido na LF-GSV-5055-26 (139,50 → 258,07; 1.743,00 → 3.224,55)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
F = 1.85
assert round(139.50 * F, 2) == 258.07 and round(1743.00 * F, 2) == 3224.55      # fator da LF-5055
#      cód, descrição (romaneio), NCM, qtd, v. unit., item rom., (linha LF, qtd LF, preço LF)
L = [("30007", "VALVULA ESFERA TP PP T INOX 304 SW 1/2\" MR IMP DIR", "84818095", 8, 82.50, 1,
      ("1.1 Válvula de esfera tripartida ASTM A-216 WCB rosca NPT 300# 1/2\"", 8, 258.07)),
     ("30031", "VALVULA ESFERA TP PP T INOX 304 SW 1\" MR IMP DIR", "84818095", 4, 135.00, 2,
      ("1.2 Válvula de esfera tripartida ASTM A-216 WCB rosca NPT 300# 1\"", 4, 3224.55))]
assert round(sum(q * u for _, _, _, q, u, _, _ in L), 2) == 1200.00
br = lambda v: f"{v:,.2f}".translate(str.maketrans(",.", ".,"))
itens = []
for k, (cod, desc, ncm, q, vu, irom, (lf, lq, lp)) in enumerate(L, 1):
    assert q <= lq
    obs = (f"PRT-5055 R.0: 6.1 (LF-GSV-5055-26 {lf}, {lq} × R$ {br(lp)}). Custo NF × 1,85 (fator da LF). A LF cotou WCB rosca NPT; "
           f"a válvula entregue é inox 304 SW, mais barata")
    itens.append(dict(ref=f"P{k}", cod_nf=cod, desc=desc, ncm=ncm, cfop="5102", un_nf="PC", qtd_nf=q, preco_nf=vu, nfe="120740",
                      item_rom=irom, item_rom_pq="-", desc_rom=desc, qtd_rom=q, un_rom="PÇ", un_prt="pç", conv=dict(tipo="1:1"),
                      item_prt="6.1", preco=dict(tipo="61", fator=F), obs=obs))
spec = dict(
    romaneio="5121", romaneio_txt="2026-5121", prt_txt="PRT_5055 - PROJETO LEAK DETECTION", data_rom="28/11/2026",
    itens=itens, memoria=[],
    nf_titulo="NF-e 120.740 (Goiânia Tubos) – válvulas (revenda) – Romaneio 2026-5121 / PRT_5055",
    nf_subtitulo="Só as 2 linhas das válvulas (sem IPI na DANFE). As outras 11 linhas da nota (tubos e conexões) vão na NF de venda: "
                 "NF-RM-5121-5055.xlsx.",
    nf_total_texto="Valor das linhas das válvulas na NF:", nf_total=1200.00,
    premissas_nf=["120.740 (Goiânia Tubos) – Série 1", "25/11/2026", "GOIANIA IND. E COM. DE TUBOS, VALVULAS E CONEXOES LTDA",
                  "31.639.053/0001-80", "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "Pedido 133889",
                  "25/12/26, 25/01 e 25/02/27 (nota inteira R$ 4.236,16)"],
    cadastro_notas=["Revenda no 6.1, como a LF-GSV-5055-26 da PRT-5055 R.0 (válvulas 1/2\" e 1\"). Quantidades dentro da LF (8 e 4).",
                    "Preço 6.1 = custo da NF × 1,85, o fator embutido na LF (139,50 → 258,07; 1.743,00 → 3.224,55). Decisão da Maraísa, 28/11."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): válvulas compradas da Goiânia Tubos e repassadas sem fabricação da GSV. "
               "NF separada da NF de venda dos tubos e conexões do mesmo romaneio (decisão da Maraísa, 28/11).",
               "Preço un. de venda = custo × 1,85 (2 casas). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
               "Romaneio 2026-5121 itens 1 e 2 – NF de compra 120.740 (Goiânia Tubos)."],
)
json.dump(spec, open(os.path.join(AQUI, "spec5121v.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok | venda", round(sum(round(round(x[4] * F, 2) * x[3], 2) for x in L), 2))
