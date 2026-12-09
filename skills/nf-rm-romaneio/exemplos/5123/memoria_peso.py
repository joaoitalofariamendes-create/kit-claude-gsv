"""Acrescenta a aba 'Memória de Peso' (peso teórico peça a peça, com fórmula) à NF-RM-5123-5037 e liga a coluna Peso
da aba 'Romaneio 5123' a ela. Uso: memoria_peso.py arq.xlsx"""
import sys, json, copy, os
import openpyxl
from openpyxl.styles import Font, PatternFill

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
arq = sys.argv[1]
wb = openpyxl.load_workbook(arq)
P = json.load(open(os.path.join(AQUI, "peso_teorico.json"), encoding="utf-8"))["pecas"]
POL = 25.4
T38, T14, T316 = 3 / 8 * POL, 1 / 4 * POL, 3 / 16 * POL

# (tipo, d1, d2, d3) por (desenho, pos) — mesmas medidas do peso_teorico.py
MED = {}
for des in ("21562", "21563"):
    MED[(des, "A10")] = ("CH", 80, 55, T38); MED[(des, "A11")] = ("CH", 110, 85, T38)
    MED[(des, "A12")] = ("CH", 150, 130, T14); MED[(des, "A13")] = ("CH", 100, 150, T14)
    MED[(des, "A09")] = ("W", 5900, None, None); MED[(des, "A16")] = ("W", 1367, None, None)
    MED[(des, "A17")] = ("W", 390, None, None); MED[(des, "A18")] = ("W", 550, None, None)
    MED[(des, "A19")] = ("CH", 133, 625, T38); MED[(des, "A20")] = ("CH", 190, 64, T38)
    MED[(des, "A21")] = ("CH", 133, 212, T38)
MED.update({("21562", "A01"): ("W", 4310, None, None), ("21562", "A02"): ("CH", 100, 75, T38),
            ("21562", "A03"): ("CH", 360, 220, T38), ("21562", "A04"): ("CH", 132, 62, T38),
            ("21562", "A05"): ("CANT", 1.5 * POL, T316, 90), ("21562", "A06"): ("CH", 42, 30, T14),
            ("21562", "A07"): ("CH", 315, 42, 2), ("21562", "A14"): ("CH", 160, 90, T38),
            ("21562", "A15"): ("TUBO", 80, 4, 145)})
for pos, m in {"A09": ("W", 5900), "A16": ("W", 1367), "A17": ("W", 475), "A18": ("W", 671), "A19": ("W", 567)}.items():
    MED[("21564", pos)] = (m[0], m[1], None, None)
MED.update({("21564", "A10"): ("CH", 80, 55, T38), ("21564", "A11"): ("CH", 110, 85, T38),
            ("21564", "A12"): ("CH", 150, 130, T14), ("21564", "A13"): ("CH", 100, 150, T14),
            ("21564", "A20"): ("CH", 133, 625, T38), ("21564", "A21"): ("CH", 190, 64, T38),
            ("21564", "A22"): ("CH", 133, 212, T38)})

ws = wb.create_sheet("Memória de Peso", index=2)
ws["A1"] = "Memória de peso teórico – romaneio 2026-5123 (PRT_5037) – lista de material dos desenhos B240-13-21562/21563/21564 r0"
ws["A2"] = ("Aço 7.850 kg/m³ (B2 abaixo). CH = chapa d1 × d2 × esp. d3 (mm); W = perfil W200x26,0, comprimento d1 (mm) × kg/m; "
            "CANT = cantoneira abas iguais d1, esp. d2, compr. d3; TUBO = tubo quadrado d1, esp. d2, compr. d3. "
            "Parafusos/porcas/arruelas fora (não estão no romaneio). Medidas em azul = editáveis.")
ws["A3"], ws["B3"] = "Densidade (kg/m³)", 7850
ws["C3"], ws["D3"] = "W200 kg/m", 26.0
hdr = wb["NF Compra"]["A4"]
cab = ["Desenho", "Pos.", "Qtd", "Descrição (lista do desenho)", "Tipo", "d1 (mm)", "d2 (mm)", "d3 (mm)", "Peso total (kg)",
       "Linha romaneio"]
for c, t in enumerate(cab, 1):
    x = ws.cell(5, c, t)
    x.font, x.fill, x.border, x.alignment = copy.copy(hdr.font), copy.copy(hdr.fill), copy.copy(hdr.border), copy.copy(hdr.alignment)
azul, amarelo = Font(color="0000FF"), PatternFill("solid", fgColor="FFF2CC")
r = 6
for p in P:
    tipo, d1, d2, d3 = MED[(p["des"], p["pos"])]
    vals = [f"B240-13-{p['des']}", p["pos"], p["n"], p["desc"], tipo, d1, d2, d3]
    for c, v in enumerate(vals, 1):
        ws.cell(r, c, v)
    for c in (3, 6, 7, 8):
        ws.cell(r, c).font, ws.cell(r, c).fill = azul, amarelo
        ws.cell(r, c).number_format = "0.###"
    f = {"CH": f"=C{r}*F{r}*G{r}*H{r}*$B$3/1E9",
         "W": f"=C{r}*F{r}/1000*$D$3",
         "CANT": f"=C{r}*(2*F{r}*G{r}-G{r}^2)*H{r}*$B$3/1E9",
         "TUBO": f"=C{r}*(F{r}^2-(F{r}-2*G{r})^2)*H{r}*$B$3/1E9"}[tipo]
    ws.cell(r, 9, f).number_format = "#,##0.000"
    ws.cell(r, 10, str(p["lin"]))
    r += 1
ws.cell(r, 1, "TOTAL").font = Font(bold=True)
ws.cell(r, 9, f"=SUM(I6:I{r-1})").number_format = "#,##0.00"
ws.cell(r, 9).font = Font(bold=True)
ws.cell(r + 2, 1, "Conferência com a lista do desenho: as somas 'TOTAL' impressas nos desenhos têm erros (ex.: A12 8 × 0,897 = "
                   "7,18 kg e não 24,20 kg; A21 do 21562 1 × 2,10 kg e não 12,6 kg); por isso o peso foi refeito pelas medidas.")
ws.cell(r + 3, 1, "21564 A21 (CH 190 x 64 x 3/8\"): a lista diz 12 pç, mas o peso total impresso (3,60 kg) é de 4 pç, como "
                   "nos desenhos 21562/21563: considerado 4 pç (se forem 12, +7,27 kg).")
for c, wdt in zip("ABCDEFGHIJ", (16, 7, 6, 58, 7, 9, 9, 9, 14, 10)):
    ws.column_dimensions[c].width = wdt

wr = wb["Romaneio 5123"]
rr = 5
while wr.cell(rr, 1).value not in (None, "TOTAL"):
    wr.cell(rr, 6, f"=ROUND(SUMIF('Memória de Peso'!$J:$J,A{rr},'Memória de Peso'!$I:$I),2)")
    rr += 1
wr["A2"] = ("Linha do romaneio × item faturado. Peso = peso TEÓRICO de cada peça (aba Memória de Peso), decisão do João "
            "em 03/12. A quantidade de cada Ref. na aba Faturamento Anglo = soma desta aba ÷ 1000, com 4 casas.")
wb.save(arq)
print("Memória de Peso:", len(P), "peças; romaneio ligado nas linhas 5 a", rr - 1)
