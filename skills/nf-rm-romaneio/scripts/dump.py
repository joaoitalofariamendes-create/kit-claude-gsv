"""Despeja todas as abas de uma planilha NF-RM: fórmula e valor de cada célula não vazia.
Uso: dump.py arquivo.xlsx [aba]"""
import sys, openpyxl
sys.stdout.reconfigure(encoding="utf-8")
f = sys.argv[1]
wf = openpyxl.load_workbook(f)
wv = openpyxl.load_workbook(f, data_only=True)
for ws in wf.worksheets:
    if len(sys.argv) > 2 and ws.title != sys.argv[2]:
        continue
    vs = wv[ws.title]
    print(f"\n===== ABA {ws.title!r} dim={ws.dimensions} estado={ws.sheet_state} merges={len(ws.merged_cells.ranges)}")
    for row in ws.iter_rows():
        for c in row:
            if c.value is None:
                continue
            v = vs[c.coordinate].value
            if isinstance(c.value, str) and c.value.startswith("="):
                print(f"{c.coordinate}: {c.value}  => {v!r}")
            else:
                print(f"{c.coordinate}: {c.value!r}")
