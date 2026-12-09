# -*- coding: utf-8 -*-
"""Spec da NF-RM-NF882361-5043 (09/12/2026): NF-e 882.361 da G.A. Silva (27/11/2026, pedido 1169017), 60 CT de arruela, parafuso
3/8"x2" e porca 3/8", sem romaneio. João (09/12): PRT_5043, item equivalente da R.4 = 2.23.2 (kg, R$ 137,0259). A DANFE só traz
218,5 kg de peso BRUTO; peso por CT do romaneio 5106 (mesmos códigos G.A. Silva, 20 CT = 88,99 kg): 267,00 kg. Saldo do 2.23.2 na
R.4 após o BM 5033 = 144,17 kg → passa 122,83 kg: revisão da PRT (André). Decisão do João, 09/12."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = 137.0259
#      cód, descrição (DANFE), NCM, CT, v. unit., v. total, kg/CT (romaneio 5106), item rom. 5106
L = [("99", "ARRUELA LISA COMUM FERRO ZINCADO 3/8 C. 1009", "73182200", 60, 13.56, 813.60, 0.428, "8,56 kg / 20 CT"),
     ("1229", "PARAFUSO SEXTAVADO NC FERRO ZINCADO 3/8 X 2 C. 1040", "73181500", 60, 63.75, 3825.00, 3.213, "64,26 kg / 20 CT"),
     ("5621", "PORCA SEXTAVADA NC ZINCADO 3/8 C. 1155", "73181600", 60, 14.64, 878.40, 0.809, "16,18 kg / 20 CT")]
assert round(sum(x[5] for x in L), 2) == 5517.00
OBS = ("PRT-5043 R.4 item 2.23.2 (kg). Peso por CT do romaneio 5106 (mesmos códigos G.A. Silva, {r}); a DANFE só traz peso bruto "
       "(218,5 kg). Passa o saldo do 2.23.2 na R.4 (144,17 kg após o BM 5033) → INCLUIR NA REVISÃO DA PRT. Decisão do João, 09/12")
itens = []
for k, (cod, desc, ncm, q, vu, vt, kgct, r) in enumerate(L, 1):
    itens.append(dict(ref=f"P{k}", cod_nf=cod, desc=desc, ncm=ncm, cfop="5102", un_nf="CT", qtd_nf=q, preco_nf=vu, nfe="882361",
                      item_rom=k, item_rom_pq="-", desc_rom=desc, qtd_rom=q, un_rom="CT", un_prt="kg",
                      conv=dict(tipo="fator", f=kgct), item_prt="2.23.2", preco=dict(tipo="pq", valor=PQ), obs=OBS.format(r=r),
                      obs_rom=f"Sem romaneio; {q} CT × {kgct:.3f} kg/CT (romaneio 5106) = {q*kgct:.2f} kg"))
spec = dict(
    romaneio="NF882361", romaneio_txt="a emitir (NF-e 882.361)", prt_txt="PRT_5043 - FORNECIMENTO DE MATERIAIS PARA NRS",
    data_rom="romaneio ainda não emitido",
    itens=itens, memoria=[],
    nf_titulo="NF-e 882.361 (G.A. Silva) – parafusos, porcas e arruelas 3/8\" (revenda) – PRT_5043",
    nf_subtitulo="3 linhas da DANFE, 60 CT cada; sem IPI (produtos R$ 5.517,00).",
    nf_total_texto="Valor total da NF de compra:", nf_total=5517.00,
    premissas_nf=["882.361 (G.A. Silva) – Série 1", "27/11/2026", "G.A. SILVA PARAFUSOS, MAQUINAS E FERRAMENTAS LTDA",
                  "02.532.281/0002-30", "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "Pedido de venda 1169017",
                  "23/12/26, 22/01/27 e 21/02/27 – R$ 1.839,00 cada"],
    cadastro_notas=["Revenda no item 2.23.2 da PQ (PRT-5043 R.4), preço da PQ por kg (R$ 137,0259).",
                    "Peso: 60 CT × kg/CT do romaneio 5106 (mesmos produtos G.A. Silva: arruela 0,428; parafuso 3,213; porca 0,809 kg/CT) = 267,00 kg. "
                    "A DANFE traz só peso bruto (218,5 kg). Decisão do João, 09/12.",
                    "Saldo do 2.23.2 na R.4 = 144,17 kg (320 − 86,83 medidos − 89 do BM 5033): passa 122,83 kg (R$ 16.830,77) → revisão da PRT."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): parafusos, porcas e arruelas comprados da G.A. Silva e repassados sem fabricação da GSV.",
               "Preço un. de venda = preço da PQ do 2.23.2 por kg (2 casas). Qtde em kg = 60 CT × kg/CT do romaneio 5106. Linha = ROUND(Qtde × preço, 2).",
               "Romaneio ainda não emitido. NF de compra 882.361 (G.A. Silva)."],
)
json.dump(spec, open(os.path.join(AQUI, "spec882361.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok | kg", round(sum(x[3] * x[6] for x in L), 4), "| venda", round(sum(round(round(x[3] * x[6], 4) * round(PQ, 2), 2) for x in L), 2))
