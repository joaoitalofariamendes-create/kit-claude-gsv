"""Recalcula no Excel (COM) e confere as NF-RM geradas. Uso: recalc_conferir.py arq.xlsx [...]"""
import sys, os, win32com.client, openpyxl
sys.stdout.reconfigure(encoding="utf-8")
xl = win32com.client.DispatchEx("Excel.Application"); xl.Visible = False; xl.DisplayAlerts = False
try:
    for f in sys.argv[1:]:
        wb = xl.Workbooks.Open(os.path.abspath(f)); xl.CalculateFull(); wb.Save(); wb.Close(False)
finally:
    xl.Quit()
for f in sys.argv[1:]:
    wb = openpyxl.load_workbook(f, data_only=True)
    erros = [(ws.title, c.coordinate, c.value) for ws in wb for row in ws.iter_rows() for c in row
             if isinstance(c.value, str) and c.value.startswith("#")]
    fa, nfc, rs = wb["Faturamento Anglo"], wb["NF Compra"], wb["Resumo"]
    tot = next(r for r in range(6, fa.max_row + 1) if fa.cell(r, 1).value == "TOTAL")
    ntot = next(r for r in range(5, nfc.max_row + 1) if nfc.cell(r, 1).value == "TOTAL")
    print(f"## {os.path.basename(f)}: TOTAL NF venda = {fa.cell(tot, 21).value:,.2f} | custo NF compra = {nfc.cell(ntot, 8).value:,.2f} "
          f"| dif. NF compra = {nfc.cell(ntot + 3, 8).value} | conferência resumo = {rs['D22'].value} | erros = {erros[:5]}")
    acima = [fa.cell(r, 2).value for r in range(6, tot) if fa.cell(r, 23).value != "OK"]
    print("   linhas:", tot - 6, "| status ≠ OK:", acima)
    por = {}
    cad = {str(r[0]): str(r[10]) for r in wb["Cadastro Itens"].iter_rows(min_row=5, values_only=True) if r[0]}
    for r in range(6, tot):
        k = cad.get(fa.cell(r, 2).value)
        g = por.setdefault(k, [0, 0, fa.cell(r, 7).value, fa.cell(r, 16).value])
        g[0] += fa.cell(r, 8).value; g[1] += fa.cell(r, 21).value
    for k, (q, v, u, p) in sorted(por.items(), key=lambda x: -x[1][1]):
        print(f"   {k:<36} {q:>12,.4f} {u:<3} {v:>12,.2f}")
