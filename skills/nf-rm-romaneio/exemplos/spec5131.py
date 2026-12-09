# -*- coding: utf-8 -*-
"""Spec da NF-RM-5131-5055 (08/12/2026): 60 m de tubo aço carbono 1/2" (10 barras de 6 m) no 2.13.1.2 → NF de venda 5101,
como os tubos do estoque da GSV na 5121 (decisão da Maraísa, 28/11: industrializados). Romaneio sem NF de fornecedor."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
pq = PQ["2.13.1.2"]
assert pq["und"] == "m"
spec = dict(
    romaneio="5131", romaneio_txt="2026-5131", prt_txt="PRT_5055 - PROJETO LEAK DETECTION", data_rom="emissão 08/12/2026",
    produtos=[dict(ref="I1", item="2.13.1.2", desc=pq["desc"], ncm="73041900", un="m", preco=pq["preco"],
                   obs="Romaneio 5131 item 1: tubo aço carbono 1/2\", 10 barras de 6 m = 60 m. PRT-5055 tem 72 m; 12 m já foram na "
                       "NF-RM-5121 → saldo exato de 60 m. LF-GSV-5055-26 só tem válvulas (nada de tubo).")],
    linhas_rom=[dict(item_rom="1", item_rom_pq="2.13.1.2", desc="TUBO AÇO CARBONO 1/2\" (10 BARRAS DE 6 M)", qtd=60, un="M", peso=60.0,
                     ref="I1", obs="")],
    fat_notas=["Tubo do estoque da GSV, tratado como industrializado como na 5121 (decisão da Maraísa, 28/11) → NF de venda de produção "
               "(CFOP 5101, CST 000).",
               "Preço un. de venda = preço da PQ contratual na UN da PQ (m, já com impostos). Valor da linha = ROUND(Qtde × preço, 2).",
               "Romaneio 2026-5131: 60 m no 2.13.1.2. Fecha o saldo da PRT-5055 (72 m − 12 m da 5121)."],
    rom_notas=["Coluna 'Peso (kg) ou Qtde': nesta NF é a quantidade do romaneio (m).",
               "Romaneio sem NF de fornecedor (estoque da GSV); NCM 73041900 como os tubos da 5121."])
json.dump(spec, open(os.path.join(AQUI, "spec5131.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("5131 ok", round(60 * pq["preco"], 2))
