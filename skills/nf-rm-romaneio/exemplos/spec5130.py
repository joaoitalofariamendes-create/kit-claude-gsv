# -*- coding: utf-8 -*-
"""Spec da NF-RM-5130-5043 (08/12/2026). Chapa de rodapé, chapa expandida e cantoneira 1.1/4" x 1/4" para as proteções NR,
fabricadas pela GSV → NF de venda 5101. Item da PQ = coluna ITEM DA PROPOSTA do romaneio; peso do romaneio (Mateus)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
prod = lambda ref, item, obs: dict(ref=ref, item=item, desc=PQ[item]["desc"], ncm="73089010", un="t", preco=PQ[item]["preco"], obs=obs)
lin = lambda ir, pr, desc, q, peso, ref, obs="": dict(item_rom=ir, item_rom_pq=pr, desc=desc, qtd=q, un="PÇ", peso=peso, ref=ref, obs=obs)
COMUM = ["Material fabricado pela GSV → NF de venda de produção (CFOP 5101, CST 000). Regra da Maraísa (23/11): todo material "
         "que passa por fabricação da GSV sai em NF de venda.",
         "Preço un. de venda = preço da PQ contratual (R$/t, já com impostos), sem arredondar. Valor da linha = ROUND(Qtde × preço, 2), "
         "como na NF.",
         "Qtde = peso do romaneio (Mateus) ÷ 1000, com 4 casas (o Omie emite a quantidade com 4 casas). Detalhe na aba Romaneio."]
R4 = "PRT-5043 R.4 (aprovada pela Anglo em 07/12)"
spec = dict(
    romaneio="5130", romaneio_txt="2026-5130", prt_txt="PRT_5043 - FORNECIMENTO DE MATERIAIS PARA NRS", data_rom="emissão 08/12/2026",
    produtos=[prod("I1", "2.2.1", f"Romaneio 5130 item 1: chapa 190 x 3000 mm (rodapé), 73 pç, 1.650 kg. Cabe no saldo da {R4} (8,85 t)."),
              prod("I2", "2.11.1", f"Romaneio 5130 item 2: chapa expandida 1200 x 3000 mm, 31 pç, 995 kg. Cabe no saldo da {R4} (14,67 t)."),
              prod("I3", "2.4.1", f"Romaneio 5130 item 3: cantoneira 1.1/4\" x 1/4\" (barras de 6 m), 66 pç, 1.130 kg. Cabe no saldo da {R4} "
                   "(8,36 t).")],
    linhas_rom=[lin("1", "2.2.1", "CHAPA 190 X 3000 MM (RODAPÉ)", 73, 1650.00, "I1"),
                lin("2", "2.11.1", "CHAPA EXPANDIDA 1200 X 3000 MM", 31, 995.00, "I2"),
                lin("3", "2.4.1", "CANTONEIRA 1.1/4\" X 1/4\" (BARRAS DE 6 M)", 66, 1130.00, "I3")],
    fat_notas=COMUM + ["Romaneio 2026-5130 (3 itens, 3.775 kg): 2.2.1 1,6500 t e 2.4.1 1,1300 t (R$ 35.422,20/t); 2.11.1 0,9950 t "
                       "(R$ 34.840,08/t). Dentro do saldo da PRT-5043 R.4. Sem LF válida na PRT (só LF da 5040 em DESATUALIZADO)."],
    rom_notas=["Itens da PQ conforme a coluna ITEM DA PROPOSTA do romaneio; pesos do romaneio e do e-mail do Mateus (07/12 19h34)."])
assert round(sum(l["peso"] for l in spec["linhas_rom"]), 2) == 3775.0
json.dump(spec, open(os.path.join(AQUI, "spec5130.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("5130 ok", round(1.65 * 35422.2, 2) + round(0.995 * 34840.08, 2) + round(1.13 * 35422.2, 2))
