"""Specs das NF-RM 5114 (5019), 5115 (5008) e 5116 (5043) de 23/11/2026. Gera spec5114.json, spec5115.json, spec5116.json."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))


def prod(ref, item, obs):
    return dict(ref=ref, item=item, desc=PQ[item]["desc"], ncm="73089010", un="t", preco=PQ[item]["preco"], obs=obs)


def lin(item_rom, pq_rom, desc, qtd, un, peso, ref, obs=""):
    return dict(item_rom=item_rom, item_rom_pq=pq_rom, desc=desc, qtd=qtd, un=un, peso=peso, ref=ref, obs=obs)


COMUM = ["Material fabricado pela GSV → NF de venda de produção (CFOP 5101, CST 000). Regra da Maraísa (23/11): todo material "
         "que passa por fabricação da GSV sai em NF de venda.",
         "Preço un. de venda = preço da PQ contratual (R$/t, já com impostos), sem arredondar. Valor da linha = ROUND(Qtde × preço, 2), "
         "como na NF.",
         "Qtde = peso do romaneio (Mateus) ÷ 1000, com 4 casas (o Omie emite a quantidade com 4 casas). Detalhe na aba Romaneio."]

S = {}
S["5114"] = dict(
    romaneio="5114", romaneio_txt="2026-5114", prt_txt="PRT_5019 - FORN E MONT TUB E EQUIP CASA DE BOMBA",
    data_rom="emissão 20/11/2026",
    produtos=[prod("I1", "2.3.2", "Romaneio 5114 item 1: monovia (viga de rolamento) W250x44,8 x 12.150 mm, TAG 32179G, des. "
                   "B118-13-21393 r1, 554 kg (peso teórico da LM do desenho). O romaneio indica 2.3.2 / 2.4.1: peça única, "
                   "faturada toda no 2.3.2 (perfil W de 44,8 kg/m; mesmo preço do 2.4.1). Cabe no saldo da PRT-5019 R.2 (0,6274 t).")],
    linhas_rom=[lin("1", "2.3.2 / 2.4.1", "MONOVIA (VIGA DE ROLAMENTO) W250X44,8 X 12150 MM – TAG 32179G – DES. B118-13-21393 REV. 1 "
                    "– ASTM A572 GR.50 / A36", 1, "PÇ", 554.00, "I1", "Peso teórico da lista de material do desenho (Mateus)")],
    fat_notas=COMUM + ["Romaneio 2026-5114 (1 item, 554 kg): monovia W250x44,8 → 0,5540 t no item 2.3.2 (R$ 35.422,20/t)."],
    rom_notas=[])

S["5115"] = dict(
    romaneio="5115", romaneio_txt="2026-5115", prt_txt="PRT_5008 - CONCL OBRAS ELETROMEC FASE 2 DO PROJ EXPANS OFICINA DA MINA",
    data_rom="emissão 20/11/2026",
    produtos=[prod("I1", "2.2.1", "Romaneio 5115 itens 1 e 2: chapas de ligação 280 x 150 x 3/8\" (8 pç, 27 kg) e 330 x 85 mm "
                   "(8 pç, 17 kg). Item da PQ contratual que NÃO está na PRT-5008 R.3 (nem na r4): entra na revisão da PRT."),
              prod("I2", "2.3.2", "Romaneio 5115 item 3: viga metálica 9 m, 510 kg (56,7 kg/m). Item da PQ contratual que NÃO "
                   "está na PRT-5008 R.3 (nem na r4): entra na revisão da PRT.")],
    linhas_rom=[lin("1", "2.2.1", "CHAPA DE LIGAÇÃO 280 X 150 MM X 3/8\"", 8, "PÇ", 27.00, "I1"),
                lin("2", "2.2.1", "CHAPA DE LIGAÇÃO 330 X 85 MM", 8, "PÇ", 17.00, "I1"),
                lin("3", "2.3.2", "VIGA METÁLICA", 9, "M", 510.00, "I2", "Perfil não informado no romaneio (56,7 kg/m)")],
    fat_notas=COMUM + ["Romaneio 2026-5115 (3 itens, 554 kg): chapas de ligação 44 kg → 0,0440 t no 2.2.1; viga 510 kg → 0,5100 t "
                       "no 2.3.2 (R$ 35.422,20/t). Os dois itens são da PQ contratual e estão fora da PRT-5008 R.3: revisar a PRT."],
    rom_notas=[])

S["5116"] = dict(
    romaneio="5116", romaneio_txt="2026-5116", prt_txt="PRT_5043 - FORNECIMENTO DE MATERIAIS PARA NRS",
    data_rom="emissão 20/11/2026, revisado em 23/11/2026 (e-mail do Mateus, 08:13)",
    produtos=[prod("I1", "2.4.1", "Romaneio 5116: cantoneira 1.1/2\" x 3/16\" (76 barras de 6 m, 1.222,08 kg) + cantoneira "
                   "1.1/4\" x 3/16\" das proteções NR-12 (672,00 kg) = 1.894,08 kg."),
              prod("I2", "2.5.1", "Romaneio 5116 item 2: barra chata 1.1/4\" x 3/16\" (15 barras de 6 m, 107,10 kg). Passa 9,4 kg "
                   "do saldo do 2.5.1 da PRT-5043 R.3 (0,0977 t): entra na revisão da PRT."),
              prod("I3", "2.11.1", "Romaneio 5116 item 3: chapa perfurada 3,00 x 1200 x 3000 mm, furo losangular 20 x 50 mm "
                   "(6 pç, 174,30 kg), faturada como chapa expandida leve (2.11.1), como na 5108."),
              prod("I4", "2.2.1", "Romaneio 5116: chapa 3/16\" x 200 x 3000 mm do rodapé (60 pç, 1.420,00 kg) + tela das proteções "
                   "NR-12 (126,40 kg; a PQ não tem item de tela, lançada no 2.2.1 como na 5104) = 1.546,40 kg.")],
    linhas_rom=[lin("1", "-", "CANTONEIRA 1.1/2\" X 3/16\" (BARRAS DE 6 M)", 76, "PÇ", 1222.08, "I1"),
                lin("2", "-", "BARRA CHATA 1.1/4\" X 3/16\" (BARRAS DE 6 M)", 15, "PÇ", 107.10, "I2"),
                lin("3", "-", "CHAPA PERFURADA ACO CARBONO 3,00X1200X3000 MM FURO LOSANGULAR 20X50 MM (CHAPA EXPANDIDA)", 6, "PÇ",
                    174.30, "I3"),
                lin("4", "-", "CHAPA 3/16\" X 200 X 3000 MM (RODAPÉ)", 60, "PÇ", 1420.00, "I4"),
                lin("5 (cantoneira)", "-", "PROTEÇÃO NR-12 1000 X 430 MM – parcela CANTONEIRA 1.1/4\" X 3/16\"", 19, "PÇ", 152.00, "I1"),
                lin("5 (tela)", "-", "PROTEÇÃO NR-12 1000 X 430 MM – parcela TELA", 19, "PÇ", 38.00, "I4"),
                lin("6 (cantoneira)", "-", "PROTEÇÃO NR-12 1000 X 350 MM – parcela CANTONEIRA 1.1/4\" X 3/16\"", 7, "PÇ", 45.00, "I1"),
                lin("6 (tela)", "-", "PROTEÇÃO NR-12 1000 X 350 MM – parcela TELA", 7, "PÇ", 8.40, "I4"),
                lin("7 (cantoneira)", "-", "PROTEÇÃO NR-12 1000 X 300 MM – parcela CANTONEIRA 1.1/4\" X 3/16\"", 79, "PÇ", 475.00, "I1"),
                lin("7 (tela)", "-", "PROTEÇÃO NR-12 1000 X 300 MM – parcela TELA", 79, "PÇ", 80.00, "I4")],
    fat_notas=COMUM + ["Romaneio 2026-5116 revisado em 23/11 (7 itens, 3.721,88 kg): 2.4.1 1,8941 t; 2.5.1 0,1071 t; 2.11.1 0,1743 t "
                       "(R$ 34.840,08/t); 2.2.1 1,5464 t. O romaneio diz PRT_5042; faturado na PRT_5043 (decisão da Maraísa, 23/11)."],
    rom_notas=["O romaneio diz PRT_5042 – ADEQUAÇÕES NR12. Faturado na PRT_5043 (materiais para NRs) por decisão da Maraísa em 23/11, "
               "como o romaneio 5106 (NF 5061): a PRT-5042 R3 não tem saldo no 2.4.1 (1,5 t, já estourado neste ciclo) nem o item 2.11.1.",
               "A NF deve sair com 'PRT_5043 - FORNECIMENTO DE MATERIAIS PARA NRS' nas informações complementares; o Mateus corrige o romaneio.",
               "Versão de 20/11 tinha 110 barras de cantoneira 1.1/2\" (1.768,80 kg); vale a revisão de 23/11 (76 barras, 1.222,08 kg)."])

for n, s in S.items():
    json.dump(s, open(os.path.join(AQUI, f"spec{n}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(n, "ok")
