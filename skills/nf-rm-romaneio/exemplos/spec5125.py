# -*- coding: utf-8 -*-
"""Spec da NF-RM-5125-5019 (04/12/2026, João). Portão duplo PT2 da casa de bombas (2 folhas 32183A/B, des. B118-13-21398 r1),
fabricado pela GSV → NF de venda 5101. Peso do romaneio (Mateus): 280 kg (regra da Maraísa, 23/11), dividido pelos itens que o
romaneio indica (2.2.1 / 2.4.1 / 2.7.1) na proporção do peso da LM do desenho, por folha:
  tubo retangular 70x50x3 (itens 63-69)                         34,9 kg → 2.7.1 (tubo quadrado/retangular com costura)
  cantoneira L51x4,8 (itens 75-82)                              51,9 kg → 2.4.1
  chapas 43/47/73, barras 46/70 e tubo DN19 71                   12,1 kg → 2.2.1 (o romaneio não cita 2.5.1; mesmo preço)
  = 98,9 kg de aço por folha (197,8 kg as duas). A LM soma 189 kg por folha porque inclui 90 kg de telha 40/980."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
prod = lambda ref, item, obs: dict(ref=ref, item=item, desc=PQ[item]["desc"], ncm="73089010", un="t", preco=PQ[item]["preco"], obs=obs)
lin = lambda ir, desc, peso, ref, obs="": dict(item_rom=ir, item_rom_pq="2.2.1 / 2.4.1 / 2.7.1", desc=desc, qtd=1, un="PÇ", peso=peso,
                                              ref=ref, obs=obs)
LM = {"I1": 34.9, "I2": 51.9, "I3": 12.1}                 # kg de aço por folha, LM r1
FOLHA = 140.0                                              # 280 kg do romaneio ÷ 2 folhas iguais
P = {"I1": 49.40, "I2": 73.45, "I3": 17.15}               # parcela de cada folha (proporção LM, ajustada a 4 casas em t)
for r in P:
    assert abs(P[r] - FOLHA * LM[r] / sum(LM.values())) < 0.03     # arredondado para fechar 4 casas em t nas 2 folhas
assert round(sum(P.values()), 2) == FOLHA
COMUM = ["Material fabricado pela GSV → NF de venda de produção (CFOP 5101, CST 000). Regra da Maraísa (23/11): todo material "
         "que passa por fabricação da GSV sai em NF de venda.",
         "Preço un. de venda = preço da PQ contratual (R$/t, já com impostos). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
         "Qtde = peso do romaneio (Mateus) ÷ 1000, com 4 casas (o Omie emite a quantidade com 4 casas). Detalhe na aba Romaneio."]
DESC = {"I1": "tubo retangular 70x50x3", "I2": "cantoneira L51x4,8", "I3": "chapas, barras e tubo DN19"}
linhas = []
for ir, tag in (("1", "32183A"), ("2", "32183B")):
    for ref in ("I1", "I2", "I3"):
        linhas.append(lin(f"{ir} ({DESC[ref].split()[0]})", f"FOLHA DO PORTÃO DUPLO PT2 – TAG {tag} – DES. B118-13-21398 REV. 1 – "
                          f"3910 X 1305 MM – parcela {DESC[ref].upper()}", P[ref], ref,
                          f"{LM[ref]:g} de 98,9 kg de aço da LM por folha × 140 kg".replace(".", ",")))
spec = dict(
    romaneio="5125", romaneio_txt="2026-5125", prt_txt="PRT_5019 - FORN E MONT TUB E EQUIP CASA DE BOMBA", data_rom="emissão 04/12/2026",
    produtos=[prod("I1", "2.7.1", "Romaneio 5125: tubo retangular 70x50x3 A500 Gr.C das 2 folhas do portão PT2 (LM itens 63 a 69, "
                   "34,9 kg por folha) = 98,8 kg pela proporção do peso do romaneio. Cabe na PRT-5019 R.2 (0,1 t)."),
              prod("I2", "2.4.1", "Romaneio 5125: cantoneira L51x4,8 A36 das 2 folhas (LM itens 75 a 82, 51,9 kg por folha) = 146,9 kg. "
                   "Cabe na PRT-5019 R.2 (1,0 t)."),
              prod("I3", "2.2.1", "Romaneio 5125: chapas (43, 47, 73), barras (46, 70) e tubo DN19 (71) das 2 folhas (12,1 kg por folha) "
                   "= 34,3 kg. O romaneio indica 2.2.1 (as barras seriam 2.5.1, mesmo preço). Cabe na PRT-5019 R.2.")],
    linhas_rom=linhas,
    fat_notas=COMUM + ["Romaneio 2026-5125 (2 folhas do portão PT2, 280 kg): 2.7.1 0,0988 t (R$ 38.293,20/t); 2.4.1 0,1469 t e 2.2.1 "
                       "0,0343 t (R$ 35.422,20/t). Divisão na proporção do peso de aço da LM do des. B118-13-21398 r1. Dentro da "
                       "PRT-5019 R.2."],
    rom_notas=["Peso faturado = o do romaneio (280 kg, 140 kg por folha), regra da Maraísa (23/11). Conferência: a LM r1 dá 98,9 kg de "
               "aço por folha (197,8 kg as duas) + 90 kg de telha 40/980 por folha que o romaneio não cita; o romaneio fica 82,2 kg "
               "acima do aço teórico.",
               "O romaneio não separa os itens: a divisão 2.7.1 / 2.4.1 / 2.2.1 segue a proporção do peso da LM."])
assert round(sum(l["peso"] for l in linhas), 2) == 280.0
json.dump(spec, open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "spec5125.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("ok")
