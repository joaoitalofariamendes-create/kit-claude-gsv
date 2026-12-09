# -*- coding: utf-8 -*-
"""Spec da NF-RM-NF934230-5067 (08/12/2026): NF-e 934.230 da ACE Schmersal (27/11/2026, pedido 12756953), 10 itens de segurança
NR-12 para os painéis da PRT-5067 (laboratório), comprados e repassados sem fabricação → NF de outras saídas 5949/041.
Decisão da Maraísa (08/12): 6.1 = custo com IPI × 1,85 (fator da LF-GSV-5067-26 rev. 1). Os componentes já estão dentro dos
painéis 1.1–1.18 da LF ("incluindo os componentes de segurança"): descontar na medição dos painéis. Romaneio ainda não emitido
(pedido ao Mateus). Mapa de cotação: orçamento Schmersal 12749935 aprovado pelo gestor (Douglas, 13/11)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
F = 1.85
#      cód, descrição (DANFE, sem "SERIAL"), NCM, qtd, v. unit., v. total, IPI
L = [("19441501", "AZM 161SK-12/12RK-024", "85365090", 15, 532.85, 7992.75, 779.29),
     ("19408501", "ATUADOR AZM 161 B1", "85389090", 15, 15.889333, 238.34, 23.24),
     ("11931020", "SSW303HV-7S", "85364100", 12, 2292.49, 27509.88, 894.07),
     ("19315103", "BNS 36-02Z-R", "85365090", 20, 170.621, 3412.42, 332.71),
     ("19460403", "BPS 36-1", "85051910", 20, 50.4505, 1009.01, 98.38),
     ("162001", "LB 225 B33 YR TOPO", "85365090", 25, 114.37, 2859.25, 278.78),
     ("13625403", "SRB 301MC-24V", "85364100", 24, 482.57, 11581.68, 376.40),
     ("10352003", "E2 36/03 + E102 + Z224/60", "85365090", 25, 103.9296, 2598.24, 253.33),
     ("120113", "BASE PL L=110MM", "39269090", 25, 42.7788, 1069.47, 104.27),
     ("164314", "PSE-A24-60S", "85044029", 25, 153.346, 3833.65, 191.68)]
assert round(sum(x[5] for x in L), 2) == 62104.69 and round(sum(x[6] for x in L), 2) == 3332.15
OBS = ("PRT-5067 r1: 6.1 (LF-GSV-5067-26 rev. 1). Componente de segurança dos painéis 1.1–1.18 da LF (preço do painel inclui os "
       "componentes) → descontar na medição dos painéis. Custo NF com IPI × 1,85 (fator da LF). Decisão da Maraísa, 08/12")
itens = []
for k, (cod, desc, ncm, q, vu, vt, ipi) in enumerate(L, 1):
    itens.append(dict(ref=f"P{k}", cod_nf=cod, desc=desc, ncm=ncm, cfop="6101", un_nf="PC", qtd_nf=q,
                      preco_nf=round((vt + ipi) / q, 6), nfe="934230", item_rom=k, item_rom_pq="-", desc_rom=desc, qtd_rom=q,
                      un_rom="PÇ", un_prt="pç", conv=dict(tipo="1:1"), item_prt="6.1", preco=dict(tipo="61", fator=F), obs=OBS))
spec = dict(
    romaneio="NF934230", romaneio_txt="a emitir (NF-e 934.230)", prt_txt="PRT_5067 - PAINEIS ELETRICOS BAIXA TENSAO LABORATORIO",
    data_rom="romaneio ainda não emitido: pedido ao Mateus em 08/12/2026",
    itens=itens, memoria=[],
    nf_titulo="NF-e 934.230 (ACE Schmersal) – componentes de segurança NR-12 (revenda) – PRT_5067",
    nf_subtitulo="10 linhas da DANFE; custo unitário com IPI (produtos R$ 62.104,69 + IPI R$ 3.332,15).",
    nf_total_texto="Valor total da NF de compra (com IPI):", nf_total=65436.84,
    premissas_nf=["934.230 (ACE Schmersal) – Série 4", "27/11/2026", "ACE SCHMERSAL ELETROELETRONICA INDL LTDA",
                  "61.854.147/0001-33", "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "Pedido 12756953",
                  "28/12/26 R$ 34.384,50 e 26/01/27 R$ 31.052,34"],
    cadastro_notas=["Revenda no 6.1 da PRT-5067 r1. Os itens não têm linha própria na LF-GSV-5067-26: estão dentro dos painéis 1.1–1.18 "
                    "(\"incluindo os componentes de segurança\").",
                    "Preço 6.1 = custo da NF com IPI × 1,85, o fator da LF-GSV-5067-26 rev. 1. Decisão da Maraísa, 08/12.",
                    "Mapa de cotação: orçamento Schmersal 12749935 (R$ 89.152,52), aprovado pelo gestor (Douglas, 13/11, e-mail "
                    "\"PAINEIS ELETRICOS BAIXA TENSAO LABORATORIO - PRT 5067\"). Esta NF é entrega parcial do orçamento."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): componentes comprados da ACE Schmersal e repassados sem fabricação da GSV.",
               "Preço un. de venda = custo com IPI × 1,85 (2 casas). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
               "Romaneio ainda não emitido (pedido ao Mateus em 08/12). NF de compra 934.230 (ACE Schmersal)."],
)
json.dump(spec, open(os.path.join(AQUI, "spec934230.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok | venda", round(sum(round(round((x[5] + x[6]) / x[3] * F, 2) * x[3], 2) for x in L), 2))
