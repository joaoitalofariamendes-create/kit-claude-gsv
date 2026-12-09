# -*- coding: utf-8 -*-
"""Spec da NF-RM-NF1038-5066 (03/12/2026, João): NF-e 1.038 da CCLM Engenharia (01/12/2026, 12 itens, R$ 122.131,74, sem IPI),
materiais da manutenção da ETEO, sem romaneio. Pedido do João: NF de remessa (outras saídas 5949/041), tudo no 6.1, item da LF.
A LF-GSV-5066-26 R1 (PRT-5066 R.1, aprovada pelo Wagner Silva em 17/11) item 1.2 = (122131,74 × 1,25) × 1,2825 = esta nota inteira
→ fator 1,603125 (TX ADM 25% + PIS/COFINS + ICMS, como na fórmula da LF)."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
F = 1.25 * 1.2825
LF_12 = round(122131.74 * F, 2)
assert LF_12 == 195792.45
#      cód, descrição (DANFE), NCM, UN NF, qtd, v. unit., v. total
L = [("2234", "MB SUBMERSIVEL L- 400 TRI 380V", "84137010", "UN", 2, 12029.22, 24058.44),
     ("2374", "BOMBA CENTRIFUGA RB-4", "84137090", "UN", 1, 4976.10, 4976.10),
     ("2375", "CHAVE DE NIVEL MOD.140", "90261029", "UN", 6, 915.35, 5492.10),
     ("282", "SENSOR DE NIVEL ICOS - MONTAGEM LATERAL LA26M-40", "90261029", "PC", 10, 150.00, 1500.00),
     ("43", "MATERIAL HIDRAULICO DIVERSOS", "56049090", "UN", 1, 4500.00, 4500.00),
     ("7", "BOMBA DOSADORA 20 L/H", "84135090", "UN", 3, 2446.20, 7338.60),
     ("2377", "BOMBA DOSADORA 50 L/H", "84135090", "UN", 2, 13462.20, 26924.40),
     ("26", "MANGUEIRA 4X6 PEBD NATURAL FLEXIVEL", "39173100", "MT", 250, 3.92, 980.00),
     ("3", "PAC (10S) - POLICLORETO DE ALUMINIO 18%", "28274921", "KG", 900, 15.99, 14391.00),
     ("82", "BARRILHA - CARBONATO DE SODIO", "28362010", "KG", 750, 29.85, 22387.50),
     ("9", "POLIMERO", "39069019", "KG", 80, 83.72, 6697.60),
     ("8", "CLORO GRANULADO", "28011000", "KG", 60, 48.10, 2886.00)]
assert len(L) == 12 and all(round(q * u, 2) == t for _, _, _, _, q, u, t in L)
assert round(sum(x[6] for x in L), 2) == 122131.74
UNP = {"UN": ("un", "UN"), "PC": ("pç", "PÇ"), "MT": ("m", "M"), "KG": ("kg", "KG")}
br = lambda v: f"{v:,.2f}".translate(str.maketrans(",.", ".,"))
venda = round(sum(round(round(u * F, 2) * q, 2) for _, _, _, _, q, u, _ in L), 2)

itens = []
for k, (cod, desc, ncm, un, q, vu, vt) in enumerate(L, 1):
    obs = (f"PRT-5066 R.1: 6.1 (LF-GSV-5066-26 R1, item 1.2 'Materiais e produtos para manutenção da ETEO', 1 UN × R$ {br(LF_12)} "
           f"= NF 1.038 inteira × 1,25 × 1,2825). Custo NF × 1,603125 (fator da LF)")
    itens.append(dict(ref=f"P{k}", cod_nf=cod, desc=desc, ncm=ncm, cfop="6102", un_nf=un, qtd_nf=q, preco_nf=vu, nfe="1038",
                      item_rom=k, item_rom_pq="-", desc_rom=desc, qtd_rom=q, un_rom=UNP[un][1], un_prt=UNP[un][0],
                      conv=dict(tipo="1:1"), item_prt="6.1", preco=dict(tipo="61", fator=F), obs=obs,
                      obs_rom="Sem romaneio: linha da NF-e 1.038 (CCLM). Fatura no 6.1 (LF-5066 R1 item 1.2)."))

spec = dict(
    romaneio="s-n", romaneio_txt="sem romaneio (NF-e 1.038 CCLM)", prt_txt="PRT_5066 - SERVIÇOS DE MANUTENÇÃO ETEO",
    data_rom="NF de compra de 01/12/2026",
    itens=itens, memoria=[],
    nf_titulo="NF-e 1.038 (CCLM Engenharia Sustentável) – materiais e produtos da ETEO (revenda) – PRT_5066",
    nf_subtitulo="Preços de compra conforme DANFE de 01/12/2026 (sem IPI; Simples Nacional). Descrição como na DANFE.",
    nf_total_texto="Valor total informado na NF:", nf_total=122131.74,
    premissas_nf=["1.038 (CCLM) – Série 1", "01/12/2026", "CCLM ENGENHARIA SUSTENTAVEL LTDA", "35.512.114/0001-03",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "Pedido 7603",
                  "20% de entrada e o restante 30/45 DDL (parcelas da DANFE somam material + serviço, faturado à parte)"],
    cadastro_notas=["Revenda, tudo no 6.1, como a LF-GSV-5066-26 R1 da PRT-5066 R.1 (aprovada pela Anglo em 17/11/2026): o item 1.2 "
                    f"(R$ {br(LF_12)}) é esta NF inteira × 1,25 × 1,2825.",
                    "Preço 6.1 = custo da NF × 1,603125 (fator da fórmula da LF), 2 casas. Item a item a soma dá "
                    f"R$ {br(venda)}, R$ {br(round(LF_12 - venda, 2))} abaixo da linha da LF (arredondamento do preço unitário)."],
    fat_notas=["NF de remessa / outras saídas (CFOP 5949, CST 041): material comprado da CCLM e repassado sem fabricação da GSV.",
               "Preço un. de venda = custo × 1,603125 (2 casas). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
               "Sem romaneio – NF de compra 1.038 (CCLM Engenharia, pedido 7603). Serviços da mesma compra são faturados à parte "
               "(LF item 1.1)."],
)
json.dump(spec, open(os.path.join(AQUI, "spec5066.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(itens), "itens | venda", br(venda), "| LF 1.2", br(LF_12))
