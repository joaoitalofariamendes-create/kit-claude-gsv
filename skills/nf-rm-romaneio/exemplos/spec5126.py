# -*- coding: utf-8 -*-
"""Spec da NF-RM-5126-5008 (04/12/2026, João). Materiais elétricos da AJEL (NF-e 1.141.585 e 1.141.404 da AJEL Materiais Elétricos,
374.073 da AJEL Montagem e Automação, todas de 03/12/2026), comprados e repassados → NF de outras saídas 5949/041.
Referência: PRT-5008 R.4 (aprovada pelo Werley em 03/12, no Docusign), que já traz este romaneio (cabos 7.000/300/700 m, CAT6 800 m,
buchas 48/7, condulete T 17, emenda L fecha 164, caixa de inspeção fecha 12). Critérios:
- item da PQ que está na R.4 → preço da PQ (romaneio);
- prensa-cabo 3/4" (romaneio 3.2.2.12, nylon) → 3.2.2.17, o item que a R.4 usa para as 8 prensas (mesmo critério da 5117 e da
  telha da 5124: item da PRT aprovada);
- sem item na PQ/R.4 (botões, cabo 1,5 mm², grampo C, luminárias, plafons, projetores, relé, caixa de alumínio, interruptor 3 teclas,
  plugues, tomadas industriais) → 6.1 = custo × 1,3925 (LF-GSV-5008-26 r2 item 1.2: TX ADM 25% + PIS/COFINS 9,25% + ISS 5%).
Uso: spec5126.py danfes.txt rom.txt saida.json"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
danfe_txt, rom_txt, saida = sys.argv[1:4]
F5008 = "(1+0.25+0.0925+0.05)"
num = lambda s: float(s.replace(".", "").replace(",", "."))
br = lambda v: f"{v:,.2f}".translate(str.maketrans(",.", ".,"))

# ---------------------------------------------------------------- DANFEs (texto do pdfplumber)
LIN = re.compile(r"^(\d+) (.*?)(\d{8}) (\d{3}) (\d{4}) (PC|M) ([\d.]+) ([\d.]+,\d+) ([\d.]+,\d+) [\d.]+,\d+ [\d.]+,\d+ [\d.]+,\d+ [\d.]+,\d+ ([\d.]+,\d+) ")
nf_items, nf = [], None
TOT = {"1141585": 23382.31, "1141404": 19241.30, "374073": 4495.54}
for l in open(danfe_txt, encoding="utf-8"):
    l = l.rstrip("\n")
    m = re.match(r"^##### NF-e ([\d.]+) ", l)
    if m:
        nf = m.group(1).replace(".", "")
        continue
    l = l.replace("COBREC/CORFIO/8S5IL444900", "COBREC/CORFIO/SIL 85444900")     # NCM intercalado com a marca no texto
    m = LIN.match(l)
    if m:
        g = m.groups()
        nf_items.append(dict(nf=nf, cod=g[0], txt=g[1].strip(), ncm=g[2], cfop=g[4], un=g[5], qtd=num(g[6]), vunit=num(g[7]),
                             vtot=num(g[8]), ipi=num(g[9])))
for k, t in TOT.items():
    s = round(sum(i["vtot"] + i["ipi"] for i in nf_items if i["nf"] == k), 2)
    assert s == t, (k, s, t)
assert all(i["ipi"] == 0 for i in nf_items)

# ---------------------------------------------------------------- romaneio (xls_txt: campo 1 item, 2 item proposta, 7 qtd, 8 un, 13 desc)
rom = []
for l in open(rom_txt, encoding="utf-8"):
    c = [x.strip() for x in l.split("|")]
    if len(c) > 13 and re.match(r"^\d+\.0$", c[1]):
        assert c[13], l
        rom.append(dict(it=int(float(c[1])), pq=c[2], qtd=float(c[7]), un=c[8], desc=c[13]))
assert len(rom) == 37 == len(nf_items)

# casa romaneio × NF pela descrição E pela quantidade (romaneio 1-16 → 1.141.585; 17-35 → 1.141.404; 36-37 → 374.073)
ORDEM = {**{i: "1141585" for i in range(1, 17)}, **{i: "1141404" for i in range(17, 36)}, 36: "374073", 37: "374073"}
usados, pares = set(), []
for r in rom:
    cand = [k for k, n in enumerate(nf_items) if k not in usados and n["nf"] == ORDEM[r["it"]] and n["txt"].startswith(r["desc"])
            and n["qtd"] == r["qtd"]]
    assert len(cand) == 1, (r, cand)
    usados.add(cand[0])
    pares.append((r, nf_items[cand[0]]))

PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
R4 = {"3.3.2.1": 7000, "3.3.2.2": 300, "3.3.2.4": 700, "3.3.4.4": 85, "3.3.4.17": 800, "3.2.2.7": 48, "3.2.2.8": 7,
      "3.2.1.22": 17, "3.2.1.82": 164, "3.2.2.17": 8, "3.1.2.5": 12}
ANTES = {"3.2.1.82": 154, "3.1.2.5": 6}                   # já faturado na NF-RM-5110
TROCA = {"3.2.2.12": ("3.2.2.17", "Romaneio 3.2.2.12 (prensa nylon 3/4\"); faturado no 3.2.2.17 (prensa 3/4\"), o item em que a "
                                  "PRT-5008 R.4 prevê as 8 prensas (critério da 5117: item da PRT aprovada)")}
itens = []
for k, (r, n) in enumerate(pares, 1):
    cod_rom = r["pq"]
    if cod_rom in TROCA:
        cod, obs = TROCA[cod_rom]
    elif cod_rom != "-":
        cod = cod_rom
        obs = f"OK – romaneio {cod_rom}; preço da PQ contratual; PRT-5008 R.4 prevê {R4[cod]:g} {PQ[cod]['und']}"
        if cod in ANTES:
            obs += f" ({ANTES[cod]:g} já faturados na NF-RM-5110)"
    else:
        cod = "6.1"
    if cod == "6.1":
        preco, un = dict(tipo="f61", fator=F5008), {"M": "m"}.get(n["un"], "pç")
        obs = ("Sem item na PQ/PRT-5008 R.4 – fornecimento diverso 6.1 (LF-GSV-5008-26 r2 item 1.2): preço = custo NF × (1 + TX ADM 25% "
               "+ PIS/COFINS 9,25% + ISS 5%) = × 1,3925")
        if r["it"] == 28:
            obs += ". Interruptor 3 teclas: a PQ só tem 1 seção (3.2.1.46) e duplo (3.2.1.47), já esgotados na R.4 (11 + 11, NF-RM-5110)"
        if r["it"] == 3:
            obs += ". A PQ de cabo 450/750 V (3.3.2) começa em 2,5 mm²"
    else:
        assert cod in R4, cod
        preco, un = dict(tipo="pq", valor=PQ[cod]["preco"]), PQ[cod]["und"]
    itens.append(dict(ref=f"P{k}", cod_nf=n["cod"], desc=r["desc"], ncm=n["ncm"], cfop=n["cfop"], un_nf=n["un"], qtd_nf=n["qtd"],
                      preco_nf=n["vunit"], nfe=n["nf"], un_prt=un, conv=dict(tipo="1:1"), item_prt=cod, preco=preco, obs=obs,
                      item_rom=r["it"], item_rom_pq=cod_rom, desc_rom=r["desc"], qtd_rom=r["qtd"], un_rom=r["un"], obs_rom=obs))
# fecha as quantidades da R.4 nos itens da PQ
q = {}
for i in itens:
    if i["item_prt"] != "6.1":
        q[i["item_prt"]] = q.get(i["item_prt"], 0) + i["qtd_nf"]
for c, v in q.items():
    assert v + ANTES.get(c, 0) <= R4[c], (c, v)
custo61 = round(sum(round(i["qtd_nf"] * i["preco_nf"], 2) for i in itens if i["item_prt"] == "6.1"), 2)
spec = dict(
    romaneio="5126", romaneio_txt="2026-5126", prt_txt="PRT_5008 - CONCL OBRAS ELETROMEC FASE 2 DO PROJ EXPANS OFICINA DA MINA",
    data_rom="04/12/2026", itens=itens, memoria=[],
    nf_titulo="NF-e 1.141.585 e 1.141.404 (AJEL Materiais Elétricos) e NF-e 374.073 (AJEL Montagem e Automação) – itens de revenda – "
              "Romaneio 2026-5126 / PRT_5008",
    nf_subtitulo="Preços de compra conforme DANFEs de 03/12/2026 – CFOP 5102 – sem IPI e sem desconto",
    nf_total_texto="Valor total das NFs (23.382,31 + 19.241,30 + 4.495,54):", nf_total=47119.15,
    premissas_nf=["1.141.585 | 1.141.404 (AJEL Mat. Elétricos) | 374.073 (AJEL Montagem) – Série 1", "03/12/2026",
                  "AJEL MATERIAIS ELETRICOS LTDA | AJEL MONTAGEM E AUTOMACAO IND. LTDA", "01.816.875/0001-29 | 09.533.616/0001-00",
                  "GSV MONTAGENS INDUSTRIAIS LTDA – CNPJ 11.225.183/0001-60", "49103686 | 49103685 | 49103772",
                  "24/12/26, 31/12/26 e 14/01/27 (3 parcelas em cada nota)"],
    cadastro_notas=["Revenda: preço de venda = preço unitário da PQ contratual, já com impostos, na unidade da PQ (PRT-5008 R.4).",
                    "Itens sem PQ: 6.1 pela LF-GSV-5008-26 r2 item 1.2 (TX ADM 25% + PIS/COFINS 9,25% + ISS 5% sobre o custo) = × 1,3925. "
                    "A LF não itemiza nenhum material deste romaneio."],
    fat_notas=["NF de outras saídas (CFOP 5949, CST 041): material elétrico comprado da AJEL e repassado sem fabricação.",
               "Revenda: preço un. de venda = preço da PQ contratual (PRT-5008 R.4). Itens sem PQ (6.1): custo NF × 1,3925.",
               f"Custo dos itens no 6.1: R$ {br(custo61)}.",
               "Prensa-cabo 3/4\" (romaneio 3.2.2.12) faturada no 3.2.2.17, onde a R.4 prevê as 8 prensas.",
               "Romaneio 2026-5126 (37 itens) – NFs de compra 1.141.585, 1.141.404 e 374.073 (AJEL)."],
)
json.dump(spec, open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok | itens", len(itens), "| PQ", sorted(q.items()), "| custo 6.1", custo61, "| n 6.1", sum(i["item_prt"] == "6.1" for i in itens))
