# -*- coding: utf-8 -*-
"""Spec da NF-RM-5120-5043 (28/11/2026). Chapas e proteções NR-12 fabricadas pela GSV → NF de venda 5101.
Mesmo critério da 5116 (23/11): chapa e tela das proteções no 2.2.1; cantoneira 1.1/4" x 3/16" das proteções no 2.4.1.
Peso do romaneio (Mateus), com a divisão cantoneira/tela do e-mail."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
prod = lambda ref, item, obs: dict(ref=ref, item=item, desc=PQ[item]["desc"], ncm="73089010", un="t", preco=PQ[item]["preco"], obs=obs)
lin = lambda ir, desc, q, peso, ref, obs="": dict(item_rom=ir, item_rom_pq="-", desc=desc, qtd=q, un="PÇ", peso=peso, ref=ref, obs=obs)
COMUM = ["Material fabricado pela GSV → NF de venda de produção (CFOP 5101, CST 000). Regra da Maraísa (23/11): todo material "
         "que passa por fabricação da GSV sai em NF de venda.",
         "Preço un. de venda = preço da PQ contratual (R$/t, já com impostos). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
         "Qtde = peso do romaneio (Mateus) ÷ 1000, com 4 casas (o Omie emite a quantidade com 4 casas). Detalhe na aba Romaneio."]
P = [("3", "1000 X 300", 30, 175, 55), ("4", "1000 X 580", 26, 183, 73), ("5", "1000 X 430", 41, 316, 86),
     ("6", "1090 X 350", 16, 96, 32), ("7", "1000 X 350", 15, 94, 22)]
linhas = [lin("1", "CHAPA 1/8\" X 1200 X 3000 MM", 5, 470.00, "I1"),
          lin("2", "CHAPA 3/16\" X 130 X 3000 MM", 13, 200.00, "I1")]
for ir, med, q, cant, tela in P:
    linhas.append(lin(f"{ir} (cantoneira)", f"PROTEÇÃO NR-12 {med} MM – parcela CANTONEIRA 1.1/4\" X 3/16\"", q, float(cant), "I2"))
    linhas.append(lin(f"{ir} (tela)", f"PROTEÇÃO NR-12 {med} MM – parcela TELA", q, float(tela), "I1"))
spec = dict(
    romaneio="5120", romaneio_txt="2026-5120", prt_txt="PRT_5043 - FORNECIMENTO DE MATERIAIS PARA NRS", data_rom="emissão 28/11/2026",
    produtos=[prod("I1", "2.2.1", "Romaneio 5120: chapa 1/8\" x 1200 x 3000 mm (5 pç, 470 kg) + chapa 3/16\" x 130 x 3000 mm (13 pç, "
                   "200 kg) + tela das proteções NR-12 (268 kg; a PQ não tem item de tela, lançada no 2.2.1 como nas 5104 e 5116) "
                   "= 938 kg. Cabe no saldo da PRT-5043 R.3."),
              prod("I2", "2.4.1", "Romaneio 5120 itens 3 a 7: cantoneira 1.1/4\" x 3/16\" das proteções NR-12 = 864 kg (divisão "
                   "cantoneira/tela do e-mail do Mateus). Cabe no saldo da PRT-5043 R.3.")],
    linhas_rom=linhas,
    fat_notas=COMUM + ["Romaneio 2026-5120 (7 itens, 1.802 kg): 2.2.1 0,9380 t; 2.4.1 0,8640 t (R$ 35.422,20/t). Dentro do saldo da "
                       "PRT-5043 R.3."],
    rom_notas=["Proteções NR-12 divididas em cantoneira (2.4.1) e tela (2.2.1) pelos pesos do e-mail do Mateus (28/11): "
               "1.534 kg de chapa e cantoneira + 268 kg de tela."])
assert round(sum(l["peso"] for l in linhas), 2) == 1802.0
assert round(sum(l["peso"] for l in linhas if l["ref"] == "I2"), 2) == 864.0
json.dump(spec, open(os.path.join(AQUI, "spec5120.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
