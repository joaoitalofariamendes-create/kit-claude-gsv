"""Gera a planilha NF-RM-<romaneio>-<PRT>.xlsx no padrão do André (modelo: NF-RM-5102-5008.xlsx), a partir de um spec JSON.
Mantém abas, estilos e fórmulas do modelo; estende as faixas ao número de itens; acrescenta 'Romaneio <n>' e,
se houver itens em kg, 'Memória de Peso' (peso teórico = volume do sólido × densidade, medidas editáveis).
Uso: gerar_nfrm.py spec.json saida.xlsx"""
import sys, json, copy, re
import openpyxl, openpyxl.comments
from openpyxl.utils import get_column_letter as COL

sys.stdout.reconfigure(encoding="utf-8")
MODELO = r"G:\Drives compartilhados\GESTAO GSV-ANGLO\CONTRATO-4600034921\PRT - ANO 2026\PRT_5008 - CONCL OBRAS ELETROMEC FASE 2 DO PROJ EXPANS OFICINA DA MINA\PROPOSTA\NFS\NF-RM-5102-5008.xlsx"  # modelo do André (só leitura)
spec = json.load(open(sys.argv[1], encoding="utf-8"))
itens = spec["itens"]
N = len(itens)
# fat=False: linha da NF de compra que não vira linha da NF de venda; vai dentro das Ref. de 'incluso_em'
# (ex.: tampa cega comprada à parte, faturada no 'condulete com tampa' da PQ; o host leva 'custo_mais').
FAT = [k for k, it in enumerate(itens) if it.get("fat", True)]
NREF = {it["ref"]: k for k, it in enumerate(itens)}
wb = openpyxl.load_workbook(MODELO)


def estilo(src, dst):
    dst.font, dst.fill, dst.border = copy.copy(src.font), copy.copy(src.fill), copy.copy(src.border)
    dst.alignment, dst.number_format, dst.protection = copy.copy(src.alignment), src.number_format, copy.copy(src.protection)


def guarda_linha(ws, r, ncol):
    return [copy.copy(ws.cell(r, c)) for c in range(1, ncol + 1)]


def aplica_linha(ws, r, modelo):
    for c, src in enumerate(modelo, 1):
        estilo(src, ws.cell(r, c))


def limpa(ws, desde):
    for rng in list(ws.merged_cells.ranges):
        if rng.min_row >= desde:
            ws.unmerge_cells(str(rng))
    if ws.max_row >= desde:
        ws.delete_rows(desde, ws.max_row - desde + 1)


# ---------------------------------------------------------------- layout
NF0 = 5                      # NF Compra: dados 5..4+N
NF_TOT = NF0 + N
CAD0 = 5                     # Cadastro: revenda 5..4+N, industrializados (12) logo depois
IND0 = CAD0 + N + 1
CAD_FIM = IND0 + 11
FAT0 = 6                     # Faturamento: dados 6..5+N
FAT_FIM = FAT0 + len(FAT) - 1
FAT_TOT = FAT_FIM + 1
CONF_TOT = 5 + N
R = lambda col: f"'Cadastro Itens'!${col}$5:${col}${CAD_FIM}"
MATCH = lambda r: f"MATCH($B{r},'Cadastro Itens'!$A$5:$A${CAD_FIM},0)"
IDX = lambda col, r: f"INDEX({R(col)},{MATCH(r)})"

# ---------------------------------------------------------------- NF Compra
ws = wb["NF Compra"]
m_dado, m_tot, m_txt = guarda_linha(ws, 5, 10), guarda_linha(ws, 34, 10), guarda_linha(ws, 36, 10)
limpa(ws, 5)
ws["A1"] = spec["nf_titulo"]
ws["A2"] = spec["nf_subtitulo"]
for k, it in enumerate(itens):
    r = NF0 + k
    aplica_linha(ws, r, m_dado)
    ws.cell(r, 1, it["ref"]); ws.cell(r, 2, str(it["cod_nf"])); ws.cell(r, 3, it["desc"]); ws.cell(r, 4, str(it["ncm"]))
    ws.cell(r, 5, str(it["cfop"])); ws.cell(r, 6, it["un_nf"]); ws.cell(r, 7, it["qtd_nf"])
    ws.cell(r, 8, f"=ROUND(G{r}*I{r},2)"); ws.cell(r, 9, it["preco_nf"]); ws.cell(r, 10, str(it["nfe"]))
aplica_linha(ws, NF_TOT, m_tot)
ws.cell(NF_TOT, 1, "TOTAL"); ws.cell(NF_TOT, 7, f"=SUM(G{NF0}:G{NF_TOT-1})"); ws.cell(NF_TOT, 8, f"=SUM(H{NF0}:H{NF_TOT-1})")
aplica_linha(ws, NF_TOT + 2, m_txt); aplica_linha(ws, NF_TOT + 3, m_txt)
ws.cell(NF_TOT + 2, 1, spec["nf_total_texto"]); ws.cell(NF_TOT + 2, 8, spec["nf_total"])
ws.cell(NF_TOT + 2, 9, "Fonte: DANFEs – valor total das notas")
ws.cell(NF_TOT + 3, 1, "Diferença (deve ser zero):"); ws.cell(NF_TOT + 3, 8, f"=H{NF_TOT}-H{NF_TOT+2}")
for c in (8, 9):
    ws.cell(NF_TOT + 2, c).number_format = ws.cell(NF_TOT + 3, c).number_format = '#,##0.00'

# ---------------------------------------------------------------- Memória de Peso (itens em kg)
mem = spec.get("memoria", [])
MEM_LIN = {}
if mem:
    wm = wb.create_sheet("Memória de Peso", index=1)
    cab = ["Ref.", "Item rom.", "Descrição (NF)", "Item PQ", "Material", "Densidade (g/cm³)", "Modelo geométrico (medidas em mm)",
           "d1", "d2", "d3", "d4", "d5", "d6", "Volume (mm³)", "Peso un. (g)", "Qtde NF (pç)", "Peso total (kg)", "Fonte das medidas"]
    wm["A1"] = f"Memória de peso – Romaneio {spec['romaneio_txt']} ({spec['prt_txt']})"
    wm["A2"] = ("Peso teórico: o item é desenhado como sólidos simples (prisma sextavado, anel, chapa, cilindros), volume × densidade "
                "do material. Medidas em mm; colunas d1–d6 (amarelas) são editáveis – a quantidade em kg e a NF se recalculam.")
    hdr = wb["NF Compra"]["A4"]
    for c, t in enumerate(cab, 1):
        estilo(hdr, wm.cell(4, c)); wm.cell(4, c, t)
    for k, m in enumerate(mem):
        r = 5 + k
        MEM_LIN[m["ref"]] = r
        vals = [m["ref"], m["item_rom"], m["desc"], m["item_pq"], m["material"], m["dens"], m["modelo"]] + m["d"] + [None] * (6 - len(m["d"]))
        for c, v in enumerate(vals, 1):
            wm.cell(r, c, v)
            if 8 <= c <= 13 and v is not None:
                wm.cell(r, c).fill = openpyxl.styles.PatternFill("solid", fgColor="FFF2CC")
                wm.cell(r, c).font = openpyxl.styles.Font(color="0000FF")
        wm.cell(r, 14, "=" + m["vol"].format(r=r))           # fórmula do volume em H..M
        wm.cell(r, 15, f"=N{r}*F{r}/1000")
        pc = m.get("pc", 1)                                  # peças por unidade da NF (CT = 100)
        wm.cell(r, 16, f"='NF Compra'!G{NF0 + [i['ref'] for i in itens].index(m['ref'])}" + (f"*{pc}" if pc != 1 else ""))
        wm.cell(r, 17, f"=ROUND(P{r}*O{r}/1000*S{r},4)" if "grupo" in m else f"=ROUND(P{r}*O{r}/1000,4)")
        wm.cell(r, 18, m["fonte"])
        for c, f in ((14, "#,##0.0"), (15, "0.000"), (16, "#,##0"), (17, "#,##0.0000")):
            wm.cell(r, c).number_format = f
    # ajuste ao peso líquido declarado na NF de compra (por grupo de linhas contíguas): fator = peso NF / soma teórica
    grupos = {}
    for k, m in enumerate(mem):
        if "grupo" in m:
            g = grupos.setdefault(m["grupo"], dict(a=5 + k, b=5 + k, peso=m["peso_nf"]))
            g["b"] = 5 + k
    if grupos:
        estilo(hdr, wm.cell(4, 19)); wm.cell(4, 19, "Ajuste ao peso líquido da NF")
        wm.column_dimensions["S"].width = 14
        for g in grupos.values():
            for r in range(g["a"], g["b"] + 1):
                wm.cell(r, 19, f"={g['peso']}*1000/SUMPRODUCT(P{g['a']}:P{g['b']},O{g['a']}:O{g['b']})")
                wm.cell(r, 19).number_format = "0.000000"
    rt = 5 + len(mem)
    wm.cell(rt, 1, "TOTAL"); wm.cell(rt, 17, f"=SUM(Q5:Q{rt-1})"); wm.cell(rt, 17).number_format = "#,##0.0000"
    wm.cell(rt, 1).font = wm.cell(rt, 17).font = openpyxl.styles.Font(bold=True)
    for i, t in enumerate(spec.get("memoria_notas", []), rt + 2):
        wm.cell(i, 1, t)
    for c, w in zip("ABCDEFGHIJKLMNOPQR", (6, 8, 42, 16, 14, 10, 60, 7, 7, 7, 7, 7, 7, 11, 10, 10, 12, 70)):
        wm.column_dimensions[c].width = w

# ---------------------------------------------------------------- Cadastro Itens
ws = wb["Cadastro Itens"]
m_dado, m_ind, m_nota = guarda_linha(ws, 5, 15), guarda_linha(ws, 27, 15), guarda_linha(ws, 41, 15)
limpa(ws, 5)
for k, it in enumerate(itens):
    r, rn = CAD0 + k, NF0 + k
    aplica_linha(ws, r, m_dado)
    ws.cell(r, 1, f"='NF Compra'!A{rn}"); ws.cell(r, 2, "Revenda"); ws.cell(r, 3, f"='NF Compra'!B{rn}")
    ws.cell(r, 4, it.get("desc_fat") or f"='NF Compra'!C{rn}"); ws.cell(r, 5, f"='NF Compra'!D{rn}"); ws.cell(r, 6, it["un_prt"])
    cv = it["conv"]
    if cv["tipo"] == "1:1":
        ws.cell(r, 7, f"='NF Compra'!I{rn}" + "".join(f"+'NF Compra'!I{NF0 + NREF[x]}" for x in it.get("custo_mais", [])))
        ws.cell(r, 9, f"='NF Compra'!G{rn}")
    elif cv["tipo"] == "fator":                          # unidades da PRT por unidade da NF
        ws.cell(r, 7, f"='NF Compra'!I{rn}/{cv['f']}"); ws.cell(r, 9, f"=ROUND('NF Compra'!G{rn}*{cv['f']},4)")
    elif cv["tipo"] == "kg":
        ws.cell(r, 13, f"='Memória de Peso'!Q{MEM_LIN[it['ref']]}/'NF Compra'!G{rn}")   # kg por unidade da NF
        ws.cell(r, 7, f"='NF Compra'!I{rn}/M{r}"); ws.cell(r, 9, f"=ROUND('NF Compra'!G{rn}*M{r},4)")
        ws.cell(r, 13).number_format = "0.000000"
    elif cv["tipo"] == "qtd":                            # quantidade na UN da PRT informada (memória na observação)
        ws.cell(r, 9, cv["q"]); ws.cell(r, 7, f"='NF Compra'!H{rn}/I{r}")
    ws.cell(r, 10, f"NF-e {it['nfe']}"); ws.cell(r, 11, it["item_prt"])
    p = it["preco"]
    ws.cell(r, 12, p["valor"] if p["tipo"] == "pq" else f"=G{r}*{p['fator']}")
    ws.cell(r, 14, f"='NF Compra'!F{rn}"); ws.cell(r, 15, it["obs"])
for j in range(12):                                     # industrializados (vazios, mesma ligação do modelo)
    r, pi = IND0 + j, 6 + j
    aplica_linha(ws, r, m_ind)
    c = f"'Produtos Industrializados'!$C${pi}"
    ws.cell(r, 1, f'=IF({c}="","",\'Produtos Industrializados\'!A{pi})'); ws.cell(r, 2, f'=IF(A{r}="","","Industrializado")')
    ws.cell(r, 3, f'=IF({c}="","",\'Produtos Industrializados\'!B{pi}&"")'); ws.cell(r, 4, f'=IF({c}="","",\'Produtos Industrializados\'!C{pi})')
    ws.cell(r, 5, f'=IF({c}="","",\'Produtos Industrializados\'!D{pi}&"")'); ws.cell(r, 6, f'=IF({c}="","",\'Produtos Industrializados\'!E{pi}&"")')
    ws.cell(r, 7, f'=IF({c}="","",N(\'Produtos Industrializados\'!F{pi}))')
    ws.cell(r, 8, f'=IF({c}="","",IF(\'Produtos Industrializados\'!G{pi}="","",\'Produtos Industrializados\'!G{pi}))')
    ws.cell(r, 10, f'=IF(A{r}="","","Produto novo (sem NF)")')
for i, t in enumerate(spec["cadastro_notas"], CAD_FIM + 3):
    aplica_linha(ws, i, m_nota); ws.cell(i, 1, t)

# ---------------------------------------------------------------- Faturamento Anglo
ws = wb["Faturamento Anglo"]
m_dado, m_tot, m_nota = guarda_linha(ws, 6, 23), guarda_linha(ws, 38, 23), guarda_linha(ws, 40, 23)
limpa(ws, 6)
ws["A2"] = spec.get("fat_subtitulo", ws["A2"].value)
B, P = "Premissas!", "Premissas!"
for j, k in enumerate(FAT):
    r = FAT0 + j
    aplica_linha(ws, r, m_dado)
    ws.cell(r, 1, j + 1); ws.cell(r, 2, itens[k]["ref"])
    ws.cell(r, 3, f'=IF($B{r}="","",{IDX("B", r)})'); ws.cell(r, 4, f'=IF($B{r}="","",{IDX("D", r)})')
    ws.cell(r, 5, f'=IF($B{r}="","",{IDX("E", r)})')
    ws.cell(r, 6, f'=IF($B{r}="","",IF($C{r}="Revenda",Premissas!$B$28,Premissas!$C$28))')
    ws.cell(r, 7, f'=IF($B{r}="","",{IDX("F", r)})')
    ws.cell(r, 8, f"='Cadastro Itens'!I{CAD0 + k}")
    ws.cell(r, 9, f'=IF($B{r}="","",{IDX("G", r)})')
    ws.cell(r, 10, f'=IF($B{r}="","",K{r}-I{r})')
    ws.cell(r, 11, f'=IF($B{r}="","",IF($C{r}="Revenda",ROUND({IDX("L", r)}/Premissas!$B$30,Premissas!$B$24),ROUND(I{r},Premissas!$B$24)))')
    ws.cell(r, 12, f'=IF($B{r}="","",K{r}*IF($C{r}="Revenda",Premissas!$B$9,Premissas!$C$9))')
    ws.cell(r, 13, f'=IF($B{r}="","",K{r}*IF($C{r}="Revenda",Premissas!$B$10,Premissas!$C$10))')
    ws.cell(r, 14, f'=IF($B{r}="","",K{r}*IF($C{r}="Revenda",Premissas!$B$26,Premissas!$C$26))')
    ws.cell(r, 15, f'=IF($B{r}="","",IF($C{r}<>"Revenda",0,IF(Premissas!$B$22="Cascata",(K{r}+L{r}+M{r}+N{r})*Premissas!$B$7,K{r}*Premissas!$B$7)))')
    ws.cell(r, 16, f'=IF($B{r}="","",IF($C{r}="Revenda",ROUND({IDX("L", r)},Premissas!$B$24),ROUND(K{r}+L{r}+M{r}+N{r}+O{r},Premissas!$B$24)))')
    ws.cell(r, 17, f'=IF($B{r}="","",IF({IDX("H", r)}="",IF($C{r}="Revenda",Premissas!$B$14,Premissas!$C$14),{IDX("H", r)}))')
    ws.cell(r, 18, f'=IF($B{r}="","",ROUND(P{r}*Q{r},Premissas!$B$24))')
    ws.cell(r, 19, f'=IF($B{r}="","",ROUND(H{r}*P{r},2))'); ws.cell(r, 20, f'=IF($B{r}="","",ROUND(H{r}*R{r},2))')  # NF arredonda a linha
    if itens[k].get("ncm_fat"):                       # NCM do fornecedor errado: corrige só aqui (NF Compra fica = DANFE)
        ws.cell(r, 5, itens[k]["ncm_fat"][0]); ws.cell(r, 5).comment = openpyxl.comments.Comment(itens[k]["ncm_fat"][1], "Claude")
    ws.cell(r, 21, f'=IF($B{r}="","",S{r}+T{r})'); ws.cell(r, 22, f'=IF($B{r}="","",H{r}*I{r})')
    ws.cell(r, 23, f'=IF($B{r}="","",IF($C{r}="Industrializado","Produto novo",IF(SUMIF($B${FAT0}:$B${FAT_FIM},$B{r},$H${FAT0}:$H${FAT_FIM})>{IDX("I", r)},"Acima da NF","OK")))')
aplica_linha(ws, FAT_TOT, m_tot)
ws.cell(FAT_TOT, 1, "TOTAL")
for c in "HSTUV":
    ws[f"{c}{FAT_TOT}"] = f"=SUM({c}{FAT0}:{c}{FAT_FIM})"
for i, t in enumerate(spec["fat_notas"], FAT_TOT + 2):
    aplica_linha(ws, i, m_nota); ws.cell(i, 1, t)

# ---------------------------------------------------------------- Conferência Saldos
ws = wb["Conferência Saldos"]
m_dado, m_tot = guarda_linha(ws, 5, 9), guarda_linha(ws, 27, 9)
limpa(ws, 5)
for k in range(N):
    r = 5 + k
    aplica_linha(ws, r, m_dado)
    ws.cell(r, 1, f"=IF('Cadastro Itens'!A{r}=\"\",\"\",'Cadastro Itens'!A{r})")
    for c, col in ((2, "B"), (3, "D"), (4, "F"), (5, "I")):
        ws.cell(r, c, f"=IF(A{r}=\"\",\"\",'Cadastro Itens'!{col}{r})")
    hosts = itens[k].get("incluso_em") or [None]
    soma = "+".join(f"SUMIF('Faturamento Anglo'!$B${FAT0}:$B${FAT_FIM},{'A' + str(r) if h is None else chr(34) + h + chr(34)},'Faturamento Anglo'!$H${FAT0}:$H${FAT_FIM})" for h in hosts)
    ws.cell(r, 6, f"=IF(A{r}=\"\",\"\",{soma})")
    ws.cell(r, 7, f"=IF(A{r}=\"\",\"\",F{r}-E{r})")
    ws.cell(r, 8, f"=IF(A{r}=\"\",\"\",SUMIF('Faturamento Anglo'!$B${FAT0}:$B${FAT_FIM},A{r},'Faturamento Anglo'!$U${FAT0}:$U${FAT_FIM}))")
    ws.cell(r, 9, f"=IF(A{r}=\"\",\"\",IF(G{r}>0,\"Acima da NF\",IF(G{r}<0,\"Saldo em estoque\",\"OK\")))")
    if not itens[k].get("fat", True):
        ws.cell(r, 8, 0)
aplica_linha(ws, CONF_TOT, m_tot)
ws.cell(CONF_TOT, 1, "TOTAL"); ws.cell(CONF_TOT, 8, f"=SUM(H5:H{CONF_TOT-1})")

# ---------------------------------------------------------------- Resumo (faixas) e Premissas (dados da NF de compra)
ws = wb["Resumo"]
for row in ws.iter_rows():
    for c in row:
        if isinstance(c.value, str) and c.value.startswith("="):
            v = re.sub(r"\$(B|C|H|I|J|K|L|M|N|O|S|T|U)\$6:\$(\1)\$37", lambda m: f"${m[1]}${FAT0}:${m[1]}${FAT_FIM}", c.value)
            c.value = v.replace("'Faturamento Anglo'!U38", f"'Faturamento Anglo'!U{FAT_TOT}")
ws = wb["Premissas"]
for r, v in zip(range(34, 41), spec["premissas_nf"]):
    ws.cell(r, 2, v)
ws["B41"] = f"='NF Compra'!H{NF_TOT}"
# Tipo de NF que o Wagner emite (NFs 5006–5054): material comprado = outra saída 5949/CST 041 (sem ICMS/IPI);
# fabricado pela GSV = venda de produção 5101. O modelo do André dizia 5102 (desatualizado).
ws["B16"], ws["B17"] = "5949", "6949"
ws["D16"] = "5949 outra saída de mercadoria não especificada (CST 041, sem ICMS/IPI) – material comprado de fornecedor | 5101 venda de produção (fabricado pela GSV)"
ws["D17"] = "6949 outra saída (interestadual) | 6101 venda de produção (interestadual)"
for k, v in spec.get("premissas_extra", {}).items():
    ws[k] = v

# ---------------------------------------------------------------- Romaneio
wr = wb.create_sheet(f"Romaneio {spec['romaneio']}", index=1)
wr["A1"] = f"Romaneio de embarque {spec['romaneio_txt']} – {spec['prt_txt']} (contrato 4600034921) – emissão {spec['data_rom']}"
wr["A2"] = "Itens do romaneio × item faturado. Item proposta = o que consta no romaneio; Item PRT faturado = o que vai na NF."
cab = ["Item rom.", "Item proposta (romaneio)", "Descrição (romaneio)", "Qtde", "UN rom.", "Ref. faturamento", "Item PRT faturado", "Observação"]
hdr = wb["NF Compra"]["A4"]
for c, t in enumerate(cab, 1):
    estilo(hdr, wr.cell(4, c)); wr.cell(4, c, t)
for k, it in enumerate(itens):
    r = 5 + k
    for c, v in enumerate([it["item_rom"], it["item_rom_pq"], it["desc_rom"], it["qtd_rom"], it["un_rom"], it["ref"], it["item_prt"], it.get("obs_rom", "")], 1):
        wr.cell(r, c, v)
for c, w in zip("ABCDEFGH", (9, 14, 48, 9, 8, 10, 30, 90)):
    wr.column_dimensions[c].width = w

wb.save(sys.argv[2])
print("gerado", sys.argv[2], "itens", N, "NF tot linha", NF_TOT, "Fat tot linha", FAT_TOT, "Cad fim", CAD_FIM)
