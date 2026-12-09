"""Spec da NF-RM-5119-5019 (26/11/2026). Estrutura da cobertura do tanque diesel, fabricada pela GSV → NF de venda 5101.
Decisões da Maraísa (26/11): perfil caixa (estrutura 170A, coluneta 170B, tesoura 171A) no 2.2.1 (seção 'chapas e perfis
soldados'); terça UE no 2.8.1; chapa expandida GME-5 no 2.11.1, como o romaneio (está na R.2)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
prod = lambda ref, item, obs: dict(ref=ref, item=item, desc=PQ[item]["desc"], ncm="73089010", un="t", preco=PQ[item]["preco"], obs=obs)
lin = lambda ir, pr, desc, q, un, peso, ref, obs="": dict(item_rom=ir, item_rom_pq=pr, desc=desc, qtd=q, un=un, peso=peso, ref=ref, obs=obs)
COMUM = ["Material fabricado pela GSV → NF de venda de produção (CFOP 5101, CST 000). Regra da Maraísa (23/11): todo material "
         "que passa por fabricação da GSV sai em NF de venda.",
         "Preço un. de venda = preço da PQ contratual (R$/t, já com impostos), sem arredondar. Valor da linha = ROUND(Qtde × preço, 2), "
         "como na NF.",
         "Qtde = peso do romaneio (Mateus) ÷ 1000, com 4 casas (o Omie emite a quantidade com 4 casas). Detalhe na aba Romaneio."]
spec = dict(
    romaneio="5119", romaneio_txt="2026-5119", prt_txt="PRT_5019 - FORN E MONT TUB E EQUIP CASA DE BOMBA", data_rom="emissão 26/11/2026",
    produtos=[prod("I1", "2.2.1", "Romaneio 5119 itens 1, 3 e 4: estrutura soldada da plataforma (170A), coluneta (170B) e tesouras "
                   "(171A) em perfil caixa 100x100 / 80x75, ASTM A36 = 456,5 kg. O romaneio indica 2.2.1 / 2.8.1 (mesmo preço); "
                   "faturado no 2.2.1, seção 'chapas e perfis soldados' (decisão da Maraísa, 26/11). Cabe no saldo da R.2 (1,0634 t)."),
              prod("I2", "2.8.1", "Romaneio 5119 item 5: terças UE 75x40x15x2 (perfil dobrado), 4 pç, 34,1 kg. Cabe no saldo da R.2 "
                   "(0,9361 t)."),
              prod("I3", "2.11.1", "Romaneio 5119 item 2: chapa expandida GME-5 #6,35 mm do piso da plataforma, 7 pç, 127,6 kg. "
                   "Faturada no 2.11.1, como o romaneio e a R.2 (0,2 t), por decisão da Maraísa (26/11); a PQ também tem o 2.11.2 "
                   "'pesada tipo GME'.")],
    linhas_rom=[lin("1", "2.2.1 / 2.8.1", "ESTRUTURA (CONJUNTO SOLDADO) - COLUNAS E VIGAS DA PLATAFORMA, PERFIL CAIXA 100X100 - TAG 170A - "
                    "DES. B118-13-21384 REV. 1 - ASTM A36", 1, "PÇ", 342.70, "I1"),
                lin("2", "2.11.1", "CHAPA EXPANDIDA GME-5 #6,35 MM - PISO DA PLATAFORMA (SOLDADA NO 170A) - TAG 170A - DES. "
                    "B118-13-21384 REV. 1", 7, "PÇ", 127.60, "I3"),
                lin("3", "2.2.1 / 2.8.1", "COLUNETA - PERFIL CAIXA 100X100 - TAG 170B - DES. B118-13-21385 REV. 1 - ASTM A36", 1, "PÇ",
                    10.40, "I1"),
                lin("4", "2.2.1 / 2.8.1", "TESOURA - PERFIL CAIXA 100X100 / 80X75 - TAG 171A - DES. B118-13-21386 REV. 1 - ASTM A36", 2,
                    "PÇ", 103.40, "I1"),
                lin("5", "2.8.1", "TERÇA UE 75X40X15X2 - TAG 171B - DES. B118-13-21386 REV. 1 - ASTM A36", 4, "PÇ", 34.10, "I2")],
    fat_notas=COMUM + ["Romaneio 2026-5119 (5 itens, 618,2 kg pela soma das linhas): 2.2.1 0,4565 t; 2.8.1 0,0341 t (R$ 35.422,20/t); 2.11.1 0,1276 t "
                       "(R$ 34.840,08/t). Tudo dentro do saldo da PRT-5019 R.2."],
    rom_notas=["Peso faturado = soma das linhas, 618,2 kg (decisão da Maraísa, 26/11). O total do romaneio e o e-mail dizem 630 kg (502,4 kg de perfis; as linhas de perfil somam 490,6 kg): diferença de 11,8 kg pedida ao Mateus.", "O e-mail do Mateus cita os desenhos B118-13-21382/21383; o romaneio traz B118-13-21384, 21385 e 21386 rev. 1."])
assert round(sum(l["peso"] for l in spec["linhas_rom"]), 1) == 618.2
json.dump(spec, open(os.path.join(AQUI, "spec5119.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
