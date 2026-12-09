# -*- coding: utf-8 -*-
r"""Lê RDOs (xlsx) pelo Excel em modo SÓ LEITURA, com as fórmulas recalculadas (o openpyxl devolve fórmula sem valor:
cargo, horas e HE ficam vazios). Despeja as células não vazias das abas VISÍVEIS (pula Listas e fotos).
Uso: python -X utf8 ler_rdo.py "<glob dos xlsx>" <saida.txt>
Ex.: python -X utf8 ler_rdo.py "%USERPROFILE%\Downloads\RDO_575*.xlsx" rdos.txt
Nunca salva o RDO (Close(False)). Arquivo do Drive: copiar antes para uma pasta local (o G: é lento)."""
import glob, os, sys
import win32com.client as w


def fmt(v):
    if isinstance(v, float) and 0 <= v < 1:
        m = round(v * 1440); return f"{m // 60:02d}:{m % 60:02d}"
    if isinstance(v, float) and v == int(v): return str(int(v))
    return str(v).replace("\n", " ")[:160]


def col(c):
    s = ""
    while c: c, r = divmod(c - 1, 26); s = chr(65 + r) + s
    return s


xl = w.DispatchEx("Excel.Application"); xl.Visible = False; xl.DisplayAlerts = False
out = []
try:
    for f in sorted(glob.glob(os.path.expandvars(os.path.expanduser(sys.argv[1])))):
        wb = xl.Workbooks.Open(f, UpdateLinks=0, ReadOnly=True); xl.Calculate()
        out.append(f"##### {os.path.basename(f)}")
        for ws in wb.Worksheets:
            out.append(f"=== {ws.Name} | visivel={ws.Visible == -1} | imagens={ws.Shapes.Count}")
            if ws.Visible != -1 or ws.Name == "Listas" or "FOTO" in ws.Name.upper(): continue
            ur = ws.UsedRange; v = ur.Value
            if not isinstance(v, tuple): continue
            for i, row in enumerate(v):
                cel = [f"{col(ur.Column + j)}{ur.Row + i}={fmt(x)}" for j, x in enumerate(row) if x not in (None, "")]
                if cel: out.append(" | ".join(cel))
        wb.Close(False)
finally:
    xl.Quit()
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out))
print(f"{len(out)} linhas -> {sys.argv[2]}")
