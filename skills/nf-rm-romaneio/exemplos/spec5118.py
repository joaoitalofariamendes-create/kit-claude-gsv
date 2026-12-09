"""Spec da NF-RM-5118-5054 (J e J Comercial Elétrico NF-e 66.044 de 23/11/2026, 18 itens elétricos, revenda → NF de outras
saídas 5949/041). Decisões da Maraísa (25/11/2026): tudo no 6.1, como a PRT-5054 r0 aprovada (todos os itens estão na LF
com quantidade dentro); fator 1,6875 = o mesmo da LF-GSV-5054-26 (custo × 1,6875 em todas as linhas); NCM como na DANFE."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
F61 = 1.6875
#      cód, descrição (romaneio), NCM, UN NF, qtd, v. unit., v. total, item rom., (linha LF, qtd LF, preço LF)
L = [("9577", "5SL1 104-7MB DISJ UNIP 4A C - SIEMENS", "85362000", "PC", 96, 65.89, 6325.44, 1, ("Mini Disjuntor Bipolar 4A - Siemens", 150, 256.5)),
     ("11371", "FONTE ALIMENTACAO UNO PS/1AC/24DC/ 60W 2902992 - PHOENIX", "85044090", "PC", 75, 514.45, 38583.75, 2, ("Fonte 24Vcc UNO-PS/1AC/24DC/60W", 75, 868.14028125)),
     ("15508", "CONECTOR ELETRICO UT 4 HESILED 24V 5X20 3046090 - PHOENIX", "85369090", "PC", 150, 68.60, 10290.00, 3, ("Borne fusível com LED UT4-L/HESILED 24 (5X20)", 150, 115.69753125)),
     ("5090", "FUSIVEL VIDRO 5 X 20 2,5A - FUSIFORTE", "85361000", "PC", 132, 0.65, 85.80, 4, ("Fusível de vidro 5X20 - 2,5 A", 200, 1.10615625)),
     ("14846", "BORNE SAK UTTB 2,5 MM 3044636 - PHOENIX", "85369090", "PC", 400, 23.82, 9528.00, 5, ("Borne de interligação 2p UTTB 2,5", 400, 41.68125)),
     ("15509", "BASE RELE PLC BSC 24VDC/21/SO46 2980458 - PHOENIX", "85369090", "PC", 150, 97.85, 14677.50, 6, ("Terminal básico PLC-BSC-24DC/21/SO46", 250, 164.97759375)),
     ("7656", "RELE REL MR DIGITAL ELETROMECANICO 24DC/21 2961105 - PHOENIX", "85364100", "PC", 250, 53.00, 13250.00, 7, ("Relé de potência REL-MR-24DC/21", 250, 87.85125)),
     ("15510", "TAMPA PLASTICA P/CONECTOR D UTTB 2,5/4 3047293 - PHOENIX", "85389090", "PC", 100, 7.65, 765.00, 8, ("Tampa para bornes D-UTTB 2,5/4", 100, 10.067625)),
     ("15512", "POSTE SAK E/TB 3246966 - PHOENIX", "39269090", "PC", 145, 3.42, 495.90, 9, ("Postes E/TB", 145, 5.69109375)),
     ("3-PT", "CABINHO FLEXIVEL 1,5MM JJ - DVS (PT)", "85444900", "M", 600, 1.15, 690.00, 10, ("Fio comando 1,5mm2 Preto", 600, 2.5329375)),
     ("3-BC", "CABINHO FLEXIVEL 1,5MM JJ - DVS (BC)", "85444900", "M", 600, 1.72, 1032.00, 11, ("Fio comando 1,5mm2 Branco", 600, 2.5329375)),
     ("547", "TERMINAL TUB 1,5MM PT 10/15 E - INTELLI", "85369090", "PC", 5000, 0.11, 550.00, 12, ("Terminal ilhós simples 1,5mm", 5000, 0.192375)),
     ("551", "TERMINAL TUB DUPLO 2 X 1,5MM PT 10/15 E - INTELLI", "85369090", "PC", 4000, 0.20, 800.00, 13, ("Terminal ilhós duplo 1,5mm", 4000, 0.320625)),
     ("15511", "TRILHO DIN 35 X 7,5 ALUMINIO ZN UNPERF 1206434 - PHOENIX", "72166110", "BR", 15, 32.55, 488.25, 14, ("Trilho NS 35/7,5 ZN UNPERF 2000MM", 15, 42.066)),
     ("6167", "IDENTIFICADOR DE CABO US-WMT 15X4 - PHOENIX", "39199000", "PC", 70, 20.08, 1405.60, 15, ("Identificador de cabos US-WMT (15X4)", 70, 33.90609375)),
     ("3232", "PORTA ETIQUETA PATG 2/15 - PHOENIX", "39269090", "PC", 4000, 0.20, 800.00, 16, ("Porta identificador PATG 2/15", 4000, 0.3526875)),
     ("6172", "IDENTIFICADOR CHATO DE BORNE UCT - TM 06 - PHOENIX", "39199000", "PC", 10, 23.803, 238.03, 17, ("Identificador de bornes UCT-TM6", 10, 38.9559375)),
     ("15513", "IDENTIFICADOR CHATO DE BORNE UCT - TM 05 - PHOENIX", "39269090", "PC", 30, 28.06, 841.80, 18, ("Identificador de bornes UCT-TM5", 30, 47.37234375))]
assert len(L) == 18 and all(round(q * u, 2) == t for _, _, _, _, q, u, t, _, _ in L)
assert round(sum(x[6] for x in L), 2) == 100847.07
assert all(q <= lf[1] for _, _, _, _, q, _, _, _, lf in L)          # quantidade dentro da LF (condição da Maraísa)

itens = []
br = lambda v: f"{v:,.2f}".translate(str.maketrans(",.", ".,"))
for k, (cod, desc, ncm, un, q, vu, vt, irom, (lf_desc, lf_q, lf_p)) in enumerate(L, 1):
    venda = round(round(vu * F61, 2) * q, 2)
    obs = f"PRT-5054 r0: 6.1 (LF '{lf_desc}', {lf_q} × R$ {br(lf_p)}). Custo NF × 1,6875 (fator da LF)"
    if venda > round(lf_q * lf_p, 2):
        obs += f"; linha R$ {br(venda)} passa a da LF (R$ {br(lf_q * lf_p)}): custo da NF acima da cotação da LF"
    if irom == 1:
        obs += "; a NF é unipolar (5SL1 104-7MB) e a LF diz bipolar"
    it = dict(ref=f"P{k}", cod_nf=cod, desc=desc, ncm=ncm, cfop="5102", un_nf=un, qtd_nf=q, preco_nf=vu, nfe="66044",
              item_rom=irom, item_rom_pq="6.1", desc_rom=desc, qtd_rom=q, un_rom="M" if un == "M" else "PÇ",
              un_prt="m" if un == "M" else "pç", conv=dict(tipo="1:1"), item_prt="6.1", preco=dict(tipo="61", fator=F61),
              obs=obs)
    itens.append(it)

spec = dict(
    romaneio="5118", romaneio_txt="2026-5118", prt_txt="PRT_5054 - NR12 - ADEQUAÇÃO EXTRA BAIXA TENSÃO", data_rom="25/11/2026",
    itens=itens, memoria=[],
    nf_titulo="NF-e 66.044 (J e J Comercial Elétrico) – itens de revenda – Romaneio 2026-5118 / PRT_5054",
    nf_subtitulo="Preços de compra conforme DANFE de 23/11/2026 (sem IPI). Descrição sem a marca do fornecedor, como no romaneio.",
    nf_total_texto="Valor total informado na NF:", nf_total=100847.07,
    premissas_nf=["66.044 (J e J) – Série 1", "23/11/2026", "J E J COMERCIAL ELETRICO LTDA", "07.003.009/0001-03",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "não consta na DANFE",
                  "22/01, 21/02 e 23/03/27 (33.615,69 cada)"],
    cadastro_notas=["Revenda, tudo no 6.1, como a PRT-5054 r0 aprovada (6.1 vb R$ 374.475,82 itemizado na LF-GSV-5054-26). "
                    "Os 18 itens estão na LF, com quantidade dentro (decisão da Maraísa, 25/11/2026).",
                    "Preço 6.1 = custo da NF × 1,6875, o mesmo fator usado em todas as linhas da LF-GSV-5054-26 "
                    "(ex.: fonte 514,45 × 1,6875 = 868,14)."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): material comprado da J e J e repassado sem fabricação da GSV.",
               "Preço un. de venda = custo × 1,6875 (2 casas). Valor da linha = ROUND(Qtde × preço, 2), como na NF.",
               "Romaneio 2026-5118 (18 itens, 5 caixas) – NF de compra 66.044 (J e J Comercial Elétrico)."],
)
json.dump(spec, open(os.path.join(AQUI, "spec5118.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(itens), "itens | venda", round(sum(round(round(x[5] * F61, 2) * x[4], 2) for x in L), 2))
for it in itens:
    if "passa" in it["obs"] or "unipolar" in it["obs"]: print(" ", it["ref"], it["obs"][it["obs"].index(";") + 2:])
