# Lê a aba Marcações do relatório de ponto (.xls) pelo Excel, só leitura -> json {nome: {"MM-DD": [batidas]}}.
import json, sys
import win32com.client as w
xl = w.DispatchEx("Excel.Application"); xl.Visible = False; xl.DisplayAlerts = False
res = {}
try:
    wb = xl.Workbooks.Open(sys.argv[1], UpdateLinks=0, ReadOnly=True)
    ws = [s for s in wb.Worksheets if s.Name.lower().startswith("marca")][0]
    v = ws.UsedRange.Value
    nome = dias = None
    for row in v:
        cel = [str(x).strip() for x in row if x not in (None, "")]
        txt = " ".join(cel)
        if "Nome:" in txt:
            nome = txt.split("Nome:")[1].split("Depto")[0].strip(); res[nome] = {}; dias = None; mes = 11; ult = 0; continue
        if nome is None: continue
        if cel and all(c.replace(".0", "").isdigit() for c in cel) and dias is None:
            dias = []
            for x in row:
                if x in (None, ""): dias.append(None); continue
                d = int(float(x))
                if d < ult: mes = 12
                ult = d; dias.append(f"{mes:02d}-{d:02d}")
            continue
        if dias is not None:
            for d, x in zip(dias, row):
                if d and x not in (None, ""): res[nome][d] = str(x).split()
            dias = None
    wb.Close(False)
finally:
    xl.Quit()
json.dump(res, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
print(len(res), "pessoas;", sum(1 for p in res.values() if "12-03" in p), "com batida 03/12;", sum(1 for p in res.values() if "12-04" in p), "com batida 04/12")
