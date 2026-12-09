# -*- coding: utf-8 -*-
"""Spec da NF-RM-NF935077-5067 (08/12/2026): NF-e 935.077 da ACE Schmersal (30/11/2026, pedido 12756953, o mesmo da 934.230),
4 itens, 76 pç. Mesmo critério da spec934230: 6.1 = custo com IPI × 1,85, NF de outras saídas 5949/041, descontar na medição dos
painéis 1.1–1.18 da LF. IPI por item sai do PDF da DANFE (a via impressa traz IPI 0,00 por item). NCM = DANFE (João, 08/12)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
F = 1.85
#      cód, descrição (DANFE, sem "SERIAL"), NCM, qtd, v. total, IPI
L = [("13625403", "SRB 301MC-24V", "85364100", 1, 482.57, 15.68),
     ("191846", "TLC-60 C-VD/AM/VM-BZ 24VDC", "94054900", 25, 7756.20, 756.23),
     ("12650914", "DP2/14+EL111+S1LS/14 24Vca/cc BA9S", "85365090", 25, 3419.09, 333.36),
     ("14604125", "CLB2/16 + CLP 110 + CLP001 + S1LS/16 24Vca/cc", "85365090", 25, 1856.31, 180.99)]
assert round(sum(x[4] for x in L), 2) == 13514.17 and round(sum(x[5] for x in L), 2) == 1286.26
OBS = ("PRT-5067 r1: 6.1 (LF-GSV-5067-26 rev. 1). Componente de segurança dos painéis 1.1–1.18 da LF (preço do painel inclui os "
       "componentes) → descontar na medição dos painéis. Custo NF com IPI × 1,85 (fator da LF), mesmo critério da NF-e 934.230")
itens = []
for k, (cod, desc, ncm, q, vt, ipi) in enumerate(L, 1):
    itens.append(dict(ref=f"P{k}", cod_nf=cod, desc=desc, ncm=ncm, cfop="6101", un_nf="PC", qtd_nf=q,
                      preco_nf=round((vt + ipi) / q, 6), nfe="935077", item_rom=k, item_rom_pq="-", desc_rom=desc, qtd_rom=q,
                      un_rom="PÇ", un_prt="pç", conv=dict(tipo="1:1"), item_prt="6.1", preco=dict(tipo="61", fator=F), obs=OBS))
spec = dict(
    romaneio="NF935077", romaneio_txt="a emitir (NF-e 935.077)", prt_txt="PRT_5067 - PAINEIS ELETRICOS BAIXA TENSAO LABORATORIO",
    data_rom="romaneio ainda não emitido",
    itens=itens, memoria=[],
    nf_titulo="NF-e 935.077 (ACE Schmersal) – componentes de segurança NR-12 (revenda) – PRT_5067",
    nf_subtitulo="4 linhas da DANFE; custo unitário com IPI (produtos R$ 13.514,17 + IPI R$ 1.286,26).",
    nf_total_texto="Valor total da NF de compra (com IPI):", nf_total=14800.43,
    premissas_nf=["935.077 (ACE Schmersal) – Série 4", "30/11/2026", "ACE SCHMERSAL ELETROELETRONICA INDL LTDA",
                  "61.854.147/0001-33", "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "Pedido 12756953",
                  "30/12/26 R$ 8.043,35 e 29/01/27 R$ 6.757,08"],
    cadastro_notas=["Revenda no 6.1 da PRT-5067 r1. Os itens não têm linha própria na LF-GSV-5067-26: estão dentro dos painéis 1.1–1.18 "
                    "(\"incluindo os componentes de segurança\").",
                    "Preço 6.1 = custo da NF com IPI × 1,85, o fator da LF-GSV-5067-26 rev. 1. Mesmo critério da NF-e 934.230 (Maraísa, 08/12).",
                    "Mapa de cotação: orçamento Schmersal 12749935 (R$ 89.152,52), aprovado pelo gestor (Douglas, 13/11). Mesmo pedido da "
                    "NF-e 934.230; as duas notas somam R$ 80.237,27 (orçamento menos 10%)."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): componentes comprados da ACE Schmersal e repassados sem fabricação da GSV.",
               "Preço un. de venda = custo com IPI × 1,85 (2 casas). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
               "Romaneio ainda não emitido. NF de compra 935.077 (ACE Schmersal)."],
)
json.dump(spec, open(os.path.join(AQUI, "spec935077.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok | venda", round(sum(round(round((x[4] + x[5]) / x[3] * F, 2) * x[3], 2) for x in L), 2))
