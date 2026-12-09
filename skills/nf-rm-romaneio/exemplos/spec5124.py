# -*- coding: utf-8 -*-
"""Spec da NF-RM-5124-5037 (04/12/2026, João). Telhas e fixadores da Regional Telhas (NF-e 453.378, 22/10/2026), comprados e
repassados sem fabricação → NF de outras saídas 5949/041 ("só remessa", João). Mesmo critério da 5111 (17/11):
- telha 0,65 (romaneio 2.12.2) faturada no 2.12.1 da R.1 (João, 04/12: sem revisão da PRT), m linear × 0,98 m (nota 7 do des. B240-13-21560 r0: MF40, útil 980 mm, 0,65);
  a PRT-5037 R.1 tem só o 2.12.1 (0,50 mm, 70 m²);
- fixador autoperfurante sem item na PQ e fora da LF-5037 (só aterramento) → 6.1 = custo × 1,790625 (Premissas B31)."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
F5037 = "Premissas!$B$31"                                  # 1,25 × 1,4325 = 1,790625 (contrato; sem LF para o item)
TEL = [77.0, 49.4, 74.4, 14.4]
DT = "TELHA GALVALUME C RESINA RT 40 0980 I 0,65"
DF = "FIXADOR AUTO PERFURANTE CABECA 5 16 TRAXX M PONTA 3 12X14X3 4"
itens = []
for k, q in enumerate(TEL, 1):
    itens.append(dict(ref=f"P{k}", cod_nf="00000000002000", desc=DT, ncm="73089090", cfop="6101", un_nf="M", qtd_nf=q, preco_nf=48.00,
                      nfe="453378", un_prt="m²", conv=dict(tipo="fator", f=0.98), item_prt="2.12.1", preco=dict(tipo="pq", valor=93.4758),
                      obs="Romaneio 2.12.2 (TP-40 galvalume 0,65); faturado no 2.12.1, o item de telha da PRT-5037 R.1 (decisão do João, 04/12: "
                          "sem revisão da PRT). NF em metro linear × largura útil 0,98 m (des. B240-13-21560 r0, nota 7) = m².",
                      item_rom=k, item_rom_pq="2.12.2", desc_rom=DT, qtd_rom=q, un_rom="M",
                      obs_rom=f"{q:g} m × 0,98 m de largura útil = {q*0.98:.4f} m²".replace(".", ",")))
itens.append(dict(ref="P5", cod_nf="00000000003000", desc=DF, ncm="73181400", cfop="6102", un_nf="PC", qtd_nf=500, preco_nf=0.36,
                  nfe="453378", un_prt="pç", conv=dict(tipo="1:1"), item_prt="6.1", preco=dict(tipo="f61", fator=F5037),
                  obs="Sem item na PQ e fora da LF-GSV-5037-26 (só aterramento): 6.1 = custo NF (sem IPI) × 1,25 × 1,4325 = × 1,790625 "
                      "(Premissas B31), como o mesmo fixador na 5111.",
                  item_rom=5, item_rom_pq="-", desc_rom=DF, qtd_rom=500, un_rom="PÇ",
                  obs_rom="Fixador da telha (des. B240-13-21560): sem item na PQ – 6.1"))
assert round(sum(round(i["qtd_nf"] * i["preco_nf"], 2) for i in itens), 2) == 10509.60   # total da DANFE (sem IPI)
spec = dict(
    romaneio="5124", romaneio_txt="2026-5124", prt_txt="PRT_5037 - FORNECIMENTO E MONTAGEM DE COBERTURA METALICA",
    data_rom="04/12/2026", memoria=[], itens=itens,
    nf_titulo="NF-e 453.378 (Regional Telhas) – itens de revenda – Romaneio 2026-5124 / PRT_5037",
    nf_subtitulo="Preços de compra conforme DANFE de 22/10/2026 (IPI zero; peso 1.233,50 kg)",
    nf_total_texto="Valor total da NF-e 453.378:", nf_total=10509.60,
    premissas_nf=["453.378 (Regional Telhas) – Série 1", "22/10/2026", "REGIONAL TELHAS IND COM PRODS SIDERURGICOS LTDA",
                  "01.332.001/0003-68", "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "Pedido 7487 / OV 0000438741",
                  "19/11/2026, 17/12/2026 e 14/01/2027"],
    cadastro_notas=["Revenda: preço de venda = preço unitário da PQ contratual, já com impostos, na unidade da PQ. Telhas: m² = metro "
                    "linear × largura útil 0,98 m (des. B240-13-21560 r0, nota 7).",
                    "Item sem PQ (fixador): 6.1 = custo NF × 1,25 × 1,4325 = 1,790625 (Premissas B31). A LF-5037 só tem aterramento."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): telhas e fixadores comprados da Regional Telhas e repassados sem fabricação.",
               "Revenda: preço un. de venda = preço da PQ contratual (2.12.1, R$ 93,48/m²). Item sem PQ (6.1): custo NF × 1,790625.",
               "Telha 0,65 (romaneio 2.12.2) faturada no 2.12.1, o item de telha da PRT-5037 R.1 (decisão do João, 04/12: sem "
               "revisão da PRT).",
               "Romaneio 2026-5124 (5 itens) – NF de compra 453.378 (Regional Telhas)."],
)
json.dump(spec, open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "spec5124.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok")
