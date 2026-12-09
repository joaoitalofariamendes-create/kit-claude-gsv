"""Lê .xls antigo pelo Excel (COM, só leitura) e despeja todas as abas como texto. Uso: xls_txt.py arq.xls"""
import sys, os, win32com.client
sys.stdout.reconfigure(encoding="utf-8")
xl = win32com.client.DispatchEx("Excel.Application")
xl.Visible = False
xl.DisplayAlerts = False
try:
    wb = xl.Workbooks.Open(os.path.abspath(sys.argv[1]), ReadOnly=True, UpdateLinks=0)
    for ws in wb.Worksheets:
        ur = ws.UsedRange
        vals = ur.Value
        print(f"===== ABA {ws.Name!r} {ur.Address} visivel={ws.Visible}")
        if vals is None:
            continue
        if not isinstance(vals, tuple):
            vals = ((vals,),)
        r0 = ur.Row
        for i, row in enumerate(vals):
            cel = [("" if v is None else str(v).replace("\n", " ")) for v in row]
            if any(cel):
                print(r0 + i, " | ".join(cel))
    wb.Close(False)
finally:
    xl.Quit()
