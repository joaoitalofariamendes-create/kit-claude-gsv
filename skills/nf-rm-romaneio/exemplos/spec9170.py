# -*- coding: utf-8 -*-
"""Spec da NF-RM-NF9170-5007 (08/12/2026): NF-e 9.170 da Danke (26/11/2026, OC MS-00000768), 4 horn strobes Eaton (alarme de
incêndio da sala hidráulica da perfuratriz), comprados e repassados sem fabricação → NF de outras saídas 5949/041.
Sem item na PQ e sem LF válida na PRT-5007 R.3 aprovada (a LF-GSV-5007-26 rev. 0, de R$ 161.478,23, não fecha com o 6.1 da R.3,
R$ 62.690,75) → 6.1 = custo × 1,790625 (fator fixo do contrato, como as tampas cegas da NF-RM-5101-5007). Maraísa (08/12)
testou a regra "25% + impostos da compra por item" e decidiu: "faça pelo fator fixo que estava sendo usado".
Custo = valor do produto R$ 277,07/pç (sem IPI na nota), o mesmo aprovado pela Anglo no mapa de cotação; o frete da compra
(R$ 75,00) fica fora porque o fator já embute 15% de frete. Mapa de cotação: e-mail "MAPA DE ALARME DE INCENDIO", aprovado por
Tarcísio (Progen, 25/11) e Ildeu Duarte (Anglo, 26/11). Romaneio ainda não emitido."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
F = 1.790625
L = [("CN100956", "HORN STROBE 15/30/75/110/135/185 CD", "85319000", 4, 277.07, 1108.28)]
assert round(sum(x[5] for x in L), 2) == 1108.28
OBS = ("PRT-5007 R.3: 6.1 (sem item na PQ; sem LF válida na R.3). Custo NF (produto, sem frete) × 1,790625 (regra do contrato). "
       "Mapa de cotação aprovado pela Anglo (Tarcísio 25/11, Ildeu 26/11)")
itens = [dict(ref=f"P{k}", cod_nf=cod, desc=desc, ncm=ncm, cfop="6102", un_nf="PC", qtd_nf=q, preco_nf=vu, nfe="9170", item_rom=k,
              item_rom_pq="-", desc_rom=desc, qtd_rom=q, un_rom="PÇ", un_prt="pç", conv=dict(tipo="1:1"), item_prt="6.1",
              preco=dict(tipo="61", fator=F), obs=OBS)
         for k, (cod, desc, ncm, q, vu, vt) in enumerate(L, 1)]
spec = dict(
    romaneio="NF9170", romaneio_txt="a emitir (NF-e 9.170)",
    prt_txt="PRT_5007 - MONT ELETROMECANICAS PARA NOVAS PERFURATRIZES FORNO ELETRICO 1 (511-FE-001) BICAS 1 E 2",
    data_rom="romaneio ainda não emitido: pedido ao Mateus em 08/12/2026",
    itens=itens, memoria=[],
    nf_titulo="NF-e 9.170 (Danke) – horn strobe para alarme de incêndio (revenda) – PRT_5007",
    nf_subtitulo="1 linha da DANFE; custo = valor do produto (sem IPI). Frete da compra R$ 75,00 fora do custo (o fator já inclui frete).",
    nf_total_texto="Valor dos produtos da NF de compra (total da nota R$ 1.183,28 – frete R$ 75,00):", nf_total=1108.28,
    premissas_nf=["9.170 (Danke) – Série 1", "26/11/2026", "DANKE DO BRASIL COMERCIO IMPORTACAO E EXPORTACAO LTDA",
                  "05.634.508/0001-65", "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "OC MS-00000768",
                  "boleto (DDA); DANFE sem duplicatas"],
    cadastro_notas=["Revenda no 6.1 da PRT-5007 R.3 (aprovada). Sem item na PQ e sem LF válida na R.3 → fator do contrato 1,790625 "
                    "(1,25 × 1,4325), como as tampas cegas da NF-RM-5101-5007.",
                    "Custo = R$ 277,07/pç, valor do produto na DANFE e no mapa de cotação. Frete da compra (R$ 75,00) fora: o fator já "
                    "tem 15% de frete.",
                    "Mapa de cotação: e-mail \"MAPA DE ALARME DE INCENDIO\" (Danke R$ 277,07 × Reobote R$ 2.486,26), aprovado por "
                    "Tarcísio (Progen, 25/11) e Ildeu Duarte (Anglo, 26/11)."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): equipamento comprado da Danke e repassado sem fabricação da GSV.",
               "Preço un. de venda = custo × 1,790625 (2 casas). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
               "Romaneio ainda não emitido (pedido ao Mateus em 08/12). NF de compra 9.170 (Danke)."],
)
json.dump(spec, open(os.path.join(AQUI, "spec9170.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok | venda", round(sum(round(round(x[4] * F, 2) * x[3], 2) for x in L), 2))
