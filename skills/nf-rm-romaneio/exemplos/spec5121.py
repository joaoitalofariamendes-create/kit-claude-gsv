# -*- coding: utf-8 -*-
"""Spec da NF-RM-5121-5055 (28/11/2026): tubos e conexões do romaneio 5121 → NF de venda 5101 (Maraísa: industrializados).
Item da PQ = coluna ITEM DA PROPOSTA do romaneio (a PQ não tem item SCH 80 nem SW). Quantidade em un/m (itens 2.13 da PQ).
As válvulas (itens 1 e 2, 6.1 pela LF) saem em NF separada de outras saídas: NF-RM-5121-5055-valvulas.xlsx."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
PAI = {"2.13.9.22": "Meia luva rosca NPT/BSP - 3.000 LBS - Aço Carbono ASTM A 105 norma ANSI B 16.11",
       "2.13.9.5": "Redução concêntrica",
       "2.13.9.10": "TÊ 90° Rosca NPT/ BSP - 3.000 LBS - Aço Carbono ASTM A 105 norma ANSI B 16.11",
       "2.13.9.14": "COTOVELO rosca NPT/BSP 45° - 3.000 LBS - Aço Carbono ASTM A 105 norma ANSI B 16.11",
       "2.13.9.13": "COTOVELO rosca NPT/BSP 90° - 3.000 LBS - Aço Carbono ASTM A 105 norma ANSI B 16.11"}


def prod(ref, item, ncm, obs):
    pq = PQ[item]
    d = pq["desc"]
    if item.startswith("2.13.9."):
        d = PAI[item.rsplit(".", 1)[0]] + " - " + d
    assert pq["und"] in ("un", "m"), item
    return dict(ref=ref, item=item, desc=d, ncm=ncm, un=pq["und"], preco=pq["preco"], obs=obs)


def lin(ir, pr, desc, q, un, ref, obs=""):
    return dict(item_rom=ir, item_rom_pq=pr, desc=desc, qtd=q, un=un, peso=float(q), ref=ref, obs=obs)


R0 = "PRT-5055 R.0 (e r1)"
produtos = [
    prod("I1", "2.13.9.22.1", "73071920", f"Romaneio 5121 itens 3 e 5: meia luva forjada 3000# A105 SW 1/2\", 4 + 4 = 8 pç (a NF 120.740 traz "
         f"as duas linhas). A {R0} tem 4: passa 4 pç (R$ 108,32) → revisão."),
    prod("I2", "2.13.9.22.6", "73071920", f"Romaneio 5121 item 4: meia luva forjada 3000# A105 SW 2\", 4 pç. Dentro da {R0} (4)."),
    prod("I3", "2.13.9.5.5", "73071920", f"Romaneio 5121 item 6: redução concêntrica SCH 40 2\" x 1\", 4 pç. Item da PQ fora da {R0} → revisão."),
    prod("I4", "2.13.9.10.1", "73071920", f"Romaneio 5121 item 7: tê soldável SCH 40 1/2\", 4 pç. Dentro da {R0} (4)."),
    prod("I5", "2.13.9.14.1", "73071920", f"Romaneio 5121 item 8: curva 45° soldável SCH 40 1/2\", 4 pç. Dentro da {R0} (4)."),
    prod("I6", "2.13.9.13.1", "73071920", f"Romaneio 5121 itens 9 e 10: curva 90° soldável 1/2\" SCH 40 (14) + SCH 80 (11) = 25 pç. A {R0} tem 11 "
         f"(e 14 no 2.13.9.13.6, de 2\"): passa 14 pç (R$ 898,10) → revisão."),
    prod("I7", "2.13.9.13.6", "73071920", f"Romaneio 5121 item 13: curva 90° soldável SCH 80 2\", 4 pç. Dentro da {R0} (14)."),
    prod("I8", "2.13.1.2", "73041900", f"Romaneio 5121 item 14: tubo aço carbono 1/2\", 12 m (fora da NF do fornecedor). Dentro da {R0} (72 m)."),
    prod("I9", "2.13.1.3", "73041900", f"Romaneio 5121 item 15: tubo aço carbono 3/4\", 18 m (fora da NF do fornecedor). Item da PQ fora da "
         f"{R0} → revisão."),
    prod("I10", "2.13.1.4", "73041900", f"Romaneio 5121 item 11: tubo s/c SCH 80 1\" cortado, 6 m (a PQ só tem SCH 40). Dentro da {R0} (6 m)."),
    prod("I11", "2.13.1.6", "73041900", f"Romaneio 5121 item 12: tubo s/c SCH 80 2\" cortado, 12 m (a PQ só tem SCH 40). Dentro da {R0} (12 m)."),
]
linhas = [lin("3", "2.13.9.22.1", "MEIA LUVA FORJADO 3000LA105 SW 1/2\" IMP DIR", 4, "PÇ", "I1"),
          lin("4", "2.13.9.22.6", "MEIA LUVA FORJADO 3000LA105 SW 2\" IMP DIR", 4, "PÇ", "I2"),
          lin("5", "2.13.9.22.1", "MEIA LUVA FORJADO 3000LA105 SW 1/2\" IMP DIR", 4, "PÇ", "I1"),
          lin("6", "2.13.9.5.5", "REDUCAO CONCENTRICA ACO CARBONO SCH40 2X1\" IMP DIR", 4, "PÇ", "I3"),
          lin("7", "2.13.9.10.1", "TE ACO CARBONO SOLDAVEL S/C SCH40 1/2\" IMP DIR", 4, "PÇ", "I4"),
          lin("8", "2.13.9.14.1", "CURVA ACO CARBONO SOLDAVEL 45 SCH40 1/2\" IMP DIR", 4, "PÇ", "I5"),
          lin("9", "2.13.9.13.1", "CURVA ACO CARBONO SOLDAVEL 90 SCH40 1/2\" IMP DIR", 14, "PÇ", "I6"),
          lin("10", "2.13.9.13.1", "CURVA ACO CARBONO SOLDAVEL 90 SCH80 1/2\" IMP DIR", 11, "PÇ", "I6"),
          lin("11", "2.13.1.4", "TUBO ACO CARBONO S/C SCH80 1\" CORTADO", 6, "M", "I10"),
          lin("12", "2.13.1.6", "TUBO ACO CARBONO S/C SCH80 2\" CORTADO", 12, "M", "I11"),
          lin("13", "2.13.9.13.6", "CURVA ACO CARBONO SOLDAVEL 90 SCH80 2\" IMP DIR", 4, "PÇ", "I7"),
          lin("14", "2.13.1.2", "TUBO AÇO CARBONO 1/2\"", 12, "M", "I8"),
          lin("15", "2.13.1.3", "TUBO AÇO CARBONO 3/4\"", 18, "M", "I9")]
COMUM = ["Material industrializado pela GSV (decisão da Maraísa, 28/11) → NF de venda de produção (CFOP 5101, CST 000).",
         "Preço un. de venda = preço da PQ contratual na UN da PQ (un ou m, já com impostos), 2 casas. Valor da linha = ROUND(Qtde × preço, 2).",
         "Quantidade = a do romaneio, em un ou m (itens 2.13 da PQ). Detalhe na aba Romaneio."]
spec = dict(
    romaneio="5121", romaneio_txt="2026-5121", prt_txt="PRT_5055 - PROJETO LEAK DETECTION", data_rom="emissão 28/11/2026",
    produtos=produtos, linhas_rom=linhas,
    fat_notas=COMUM + ["Romaneio 2026-5121, itens 3 a 15 (tubos e conexões). As válvulas (itens 1 e 2, 6.1 da LF-5055) vão em NF separada "
                       "de outras saídas (5949/041): planilha NF-RM-5121-5055-valvulas.xlsx.",
                       "Fora ou acima da PRT-5055 R.0: 2.13.9.22.1 +4, 2.13.9.13.1 +14, 2.13.9.5.5 e 2.13.1.3 (R$ 3.080,52) → revisão."],
    rom_notas=["Coluna 'Peso (kg) ou Qtde': nesta NF é a quantidade do romaneio (un ou m).",
               "Itens 1 e 2 (válvulas esfera inox) não estão aqui: NF separada de outras saídas (decisão da Maraísa, 28/11).",
               "Tubos 1/2\" e 3/4\" (itens 14 e 15) vieram do estoque da GSV, fora da NF 120.740 da Goiânia Tubos; NCM 73041900 como os outros tubos."])
assert len(produtos) == 11 and sum(l["qtd"] for l in linhas if l["ref"] == "I6") == 25
json.dump(spec, open(os.path.join(AQUI, "spec5121.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
