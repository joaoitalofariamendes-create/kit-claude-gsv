"""Spec da NF-RM 5129 (PRT_5008) de 07/12/2026: perfil U 4" + cantoneira 1.1/4" x 1/4", fabricados (NF 5101). Gera spec5129.json."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
assert abs(PQ["2.8.1"]["preco"] - 35422.20) < 0.005

OBS = ("Romaneio 5129 itens 1 e 2: perfil U 4\" (2 barras de 6 m, 95,4 kg) + cantoneira 1.1/4\" x 1/4\" (10 barras de 6 m, "
       "171,6 kg), ASTM A36, peso teórico do romaneio. Item 2.8.1 do romaneio. O 2.8.1 da PRT-5008 R.4 (3,49 t) já foi medido "
       "inteiro nos BMs 5030/5031: estes 0,2670 t ficam fora da R.4 e entram na revisão da PRT (decisão da Maraísa, 07/12).")
s = dict(
    romaneio="5129", romaneio_txt="2026-5129", prt_txt="PRT_5008 - CONCL OBRAS ELETROMEC FASE 2 DO PROJ EXPANS OFICINA DA MINA",
    data_rom="emissão 07/12/2026",
    produtos=[dict(ref="I1", item="2.8.1", desc=PQ["2.8.1"]["desc"], ncm="73089010", un="t", preco=PQ["2.8.1"]["preco"], obs=OBS)],
    linhas_rom=[dict(item_rom="1", item_rom_pq="2.8.1", desc="PERFIL U 4\" (BARRAS DE 6 M) – ASTM A36", qtd=2, un="PÇ", peso=95.40,
                     ref="I1", obs="Peso teórico (Mateus)"),
                dict(item_rom="2", item_rom_pq="2.8.1", desc="CANTONEIRA 1.1/4\" X 1/4\" (BARRAS DE 6 M) – ASTM A36", qtd=10, un="PÇ",
                     peso=171.60, ref="I1", obs="Peso teórico (Mateus)")],
    fat_notas=["Material fabricado pela GSV → NF de venda de produção (CFOP 5101, CST 000). Regra da Maraísa (23/11): todo material "
               "que passa por fabricação da GSV sai em NF de venda.",
               "Preço un. de venda = preço da PQ contratual (R$/t, já com impostos), sem arredondar. Valor da linha = ROUND(Qtde × preço, 2), "
               "como na NF.",
               "Qtde = peso do romaneio (Mateus) ÷ 1000, com 4 casas (o Omie emite a quantidade com 4 casas). Detalhe na aba Romaneio.",
               "Romaneio 2026-5129 (2 itens, 267,0 kg): 0,2670 t no item 2.8.1 (R$ 35.422,20/t) = R$ 9.457,73. Fora da PRT-5008 R.4 "
               "(2.8.1 já medido inteiro): revisar a PRT. LF-GSV-5008-26 r2 não tem perfil nem cantoneira (sem 6.1)."],
    rom_notas=["PRT-5008 R.4 (aprovada 04/12): 2.8.1 = 3,49 t, já medido (BM 5030 1,21 t; BM 5031 2,28 t). 2.2.1 e 2.3.2 usados pela 5115."])
json.dump(s, open(os.path.join(AQUI, "spec5129.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("5129 ok")
