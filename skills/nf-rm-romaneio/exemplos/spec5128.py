"""Spec da NF-RM 5128 (PRT_5037) de 07/12/2026: terças, platibanda, corrente rígida, viga e esticadores da cobertura do depósito
de lubrificantes, fabricados (NF 5101). Romaneio CORRIGIDO (13h40, 51 pç, 1.583 kg). Gera spec5128.json."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
assert abs(PQ["2.3.2"]["preco"] - 35422.20) < 0.005

ITENS = [  # (item rom., qtd, descrição do romaneio corrigido)
    ("1", 7, "Terça superior - perfil UE 200x75x20x2 mm - des. B240-13-21560 r1 - 01A/01B/01C"),
    ("2", 2, "Terça lateral - perfil UE 200x75x20x2 mm - des. B240-13-21561 r1 - A02"),
    ("3", 2, "Terça lateral - perfil UE 200x75x20x2 mm - des. B240-13-21561 r1 - A03"),
    ("4", 2, "Terça lateral - perfil UE 200x75x20x2 mm - des. B240-13-21561 r1 - A04"),
    ("5", 2, "Terça lateral - perfil UE 200x75x20x2 mm - des. B240-13-21561 r1 - A05"),
    ("6", 14, "Corrente rígida - L 1.1/2\" x 3/16\" com chapas - des. B240-13-21561 r1 - item 02"),
    ("7", 1, "Viga de ligação dos pés direitos - perfil W200x26,0 kg/m - des. B240-13-21563 r1 - A08"),
    ("8", 7, "Painel frontal da platibanda - perfil UE 100x60x20x2 mm - des. B240-13-21566 r1 - P01-P03"),
    ("9", 5, "Painel lateral 01 (LE) da platibanda - perfil UE 200x75x20x2 mm - des. B240-13-21568 r1 - PAINEL 01"),
    ("10", 5, "Painel lateral 02 (LD) da platibanda - perfil UE 200x75x20x2 mm - des. B240-13-21568 r1 - PAINEL 02"),
    ("11", 4, "Esticador"),
]
assert sum(q for _, q, _ in ITENS) == 51

OBS = ("Romaneio 5128 corrigido (07/12 13h40), itens 1 a 11, 51 pç: terças e painéis de platibanda em perfil UE, corrente rígida "
       "L 1.1/2\" x 3/16\", viga W200x26,0 e 4 esticadores da cobertura do depósito de lubrificantes. Peso do romaneio 1.583 kg "
       "(só o total). Item 2.3.2 do romaneio e da PRT-5037 R.1 (3,2 t; 1,11 t já faturada na NF 5102 → saldo 2,09 t): cabe.")
s = dict(
    romaneio="5128", romaneio_txt="2026-5128", prt_txt="PRT_5037 - FORNECIMENTO E MONTAGEM DE COBERTURA METALICA",
    data_rom="emissão 07/12/2026, romaneio corrigido enviado às 13h40 (o das 13h25 foi desconsiderado pelo Mateus)",
    produtos=[dict(ref="I1", item="2.3.2", desc=PQ["2.3.2"]["desc"], ncm="73089010", un="t", preco=PQ["2.3.2"]["preco"], obs=OBS)],
    linhas_rom=[dict(item_rom="1 a 11", item_rom_pq="2.3.2", qtd=51, un="PÇ", peso=1583.00, ref="I1",
                     desc="ESTRUTURA DA COBERTURA DO DEPÓSITO DE LUBRIFICANTES (terças, platibanda, corrente rígida, viga W200x26,0 "
                          "e esticadores) – ASTM A36 / A572",
                     obs="O romaneio só informa o peso total (1.583 kg); detalhe das peças abaixo")],
    fat_notas=["Material fabricado pela GSV → NF de venda de produção (CFOP 5101, CST 000). Regra da Maraísa (23/11): todo material "
               "que passa por fabricação da GSV sai em NF de venda.",
               "Preço un. de venda = preço da PQ contratual (R$/t, já com impostos), sem arredondar. Valor da linha = ROUND(Qtde × preço, 2), "
               "como na NF.",
               "Qtde = peso do romaneio (Mateus) ÷ 1000, com 4 casas (o Omie emite a quantidade com 4 casas). Detalhe na aba Romaneio.",
               "Romaneio 2026-5128 corrigido (11 itens, 51 pç, 1.583 kg): 1,5830 t no item 2.3.2 (R$ 35.422,20/t) = R$ 56.073,34. "
               "Cabe na PRT-5037 R.1 (saldo 2,09 t). LF-GSV-5037-26 só tem aterramento (sem 6.1)."],
    rom_notas=[f"Item {i} – {q} PÇ – {d}" for i, q, d in ITENS] + [
               "Romaneio corrigido das 13h40 (51 pç). O das 13h25 (50 pç) tinha 6 terças superiores, 3 mãos-francesas UE 150x60x20 "
               "(des. B240-13-21565) e 8 painéis frontais, sem esticadores; o peso total (1.583 kg) é o mesmo nos dois."])
json.dump(s, open(os.path.join(AQUI, "spec5128.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("5128 ok", round(1.583 * 35422.20, 2))
