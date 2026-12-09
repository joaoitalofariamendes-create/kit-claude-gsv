"""Confere NF-RM de produção já recalculada no Excel: total, linhas, preço = PQ, qtd 4 casas, Resumo = 0, sem #erro,
e soma do romaneio = soma faturada. Uso: conferir_ind.py arq.xlsx esperado_total [...pares]"""
import sys, json, openpyxl
sys.stdout.reconfigure(encoding="utf-8")
PQ = json.load(open(r"C:\Users\GSV\Desktop\Trabalho\_sistema\_codex\1911_extracao\pq_contrato.json", encoding="utf-8"))
args = sys.argv[1:]
ok_geral = True
for f, esperado in zip(args[::2], args[1::2]):
    wb = openpyxl.load_workbook(f, data_only=True)
    erros = [(ws.title, c.coordinate, c.value) for ws in wb for row in ws.iter_rows() for c in row
             if isinstance(c.value, str) and c.value.startswith("#")]
    fa, rs = wb["Faturamento Anglo"], wb["Resumo"]
    item = {r[0]: r[8] for r in wb["Produtos Industrializados"].iter_rows(min_row=6, max_row=20, values_only=True) if r[2]}
    rom = next(ws for ws in wb if ws.title.startswith("Romaneio "))
    peso = {}
    for r in rom.iter_rows(min_row=5, values_only=True):
        if r[6]:
            peso[r[6]] = peso.get(r[6], 0) + r[5]
    tot, probs = 0, []
    for r in range(6, 35):
        ref = fa.cell(r, 2).value
        if not ref:
            continue
        q, un, p, s, cfop, ncm = (fa.cell(r, c).value for c in (8, 7, 16, 21, 6, 5))
        cod = item[ref]
        print(f"   {ref} {cod:<7} {q:>8.4f} {un:<2} × {p:>10,.2f} = {s:>12,.2f}  CFOP {cfop} NCM {ncm}  {fa.cell(r, 4).value[:60]}")
        if abs(p - round(PQ[cod]["preco"], 2)) > 1e-9: probs.append(f"{ref} preço {p} ≠ PQ {PQ[cod]['preco']}")
        if abs(q - round(peso[ref] / (1000 if un == "t" else 1), 4)) > 1e-12: probs.append(f"{ref} qtd {q} ≠ romaneio {peso[ref]}")
        if abs(s - round(q * p, 2)) > 1e-9: probs.append(f"{ref} linha {s} ≠ ROUND(q×p)")
        if str(cfop) != "5101": probs.append(f"{ref} CFOP {cfop}")
        tot += s
    total = fa["U35"].value
    if abs(total - tot) > 1e-6: probs.append(f"total {total} ≠ soma {tot}")
    if abs(round(total, 2) - float(esperado)) > 1e-6: probs.append(f"total {total} ≠ esperado {esperado}")
    if abs(rs["D22"].value or 0) > 1e-6: probs.append(f"Resumo D22 = {rs['D22'].value}")
    if erros: probs.append(f"erros {erros[:5]}")
    ok_geral &= not probs
    print(f"## {f}: TOTAL NF = {total:,.2f} | Resumo D22 = {rs['D22'].value} | {'OK' if not probs else probs}")
sys.exit(0 if ok_geral else 1)
