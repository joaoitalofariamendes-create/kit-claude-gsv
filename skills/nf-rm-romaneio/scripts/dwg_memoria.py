"""Gera script do AutoCAD (accoreconsole) que desenha as 11 peças da Memória de Peso da NF-RM-5110-5008, com cotas
em mm reais (desenho em escala K, DIMLFAC = 1/K), salva DWG e plota PDF para conferência.
Uso: dwg_memoria.py planilha.xlsx saida.dwg saida.pdf script.scr"""
import sys, math, json, openpyxl
xlsx, DWG, PDF, SCR = sys.argv[1:5]
K = 3.0
wb = openpyxl.load_workbook(xlsx, data_only=True)
mem = {r[0]: r for r in wb["Memória de Peso"].iter_rows(min_row=5, values_only=True) if r[0] and str(r[0]).startswith("P")}
L = []
put = L.append


def P(o, x, y):
    return f"{o[0] + K * x:.4f},{o[1] + K * y:.4f}"


def layer(n):
    put(f"(setvar \"CLAYER\" \"{n}\")")


def line(o, *pts):
    layer("CONTORNO")
    put("_.PLINE"); [put(P(o, *p)) for p in pts]; put("")


def closed(o, *pts):
    layer("CONTORNO")
    put("_.PLINE"); [put(P(o, *p)) for p in pts]; put("_C")


def rect(o, x1, y1, x2, y2):
    closed(o, (x1, y1), (x2, y1), (x2, y2), (x1, y2))


def circ(o, x, y, d):
    layer("CONTORNO"); put("_.CIRCLE"); put(P(o, x, y)); put(f"{K * d / 2:.4f}")


def hexa(o, x, y, s):
    r = s / math.sqrt(3)
    closed(o, *[(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 360, 60)])


def text(o, x, y, t, h=5.0):
    layer("TEXTO"); put("_.TEXT"); put(f"{o[0] + x:.4f},{o[1] + y:.4f}"); put(f"{h}"); put("0"); put(t)


def dim(o, p1, p2, loc, diam=False):
    layer("COTAS"); put("_.DIMLINEAR"); put(P(o, *p1)); put(P(o, *p2))
    if diam:
        put("_T"); put("%%c<>")
    put(P(o, *loc))


def cab(o, ref, titulo, d, modelo):
    r = mem[ref]
    text(o, 0, 228, f"{ref} - item rom. {r[1]} - {titulo}", 6.5)
    text(o, 0, 219, f"NF: {r[2]}", 4.5)
    text(o, 0, 30, f"Material: {r[4]}  |  densidade {r[5]} g/cm3", 4.5)
    text(o, 0, 21, f"Volume = {r[13]:,.1f} mm3  ->  peso un. = {r[14]:.3f} g".replace(",", "."), 4.5)
    text(o, 0, 12, f"Qtde NF: {r[15]:,} pc  ->  peso total = {r[16]:.4f} kg  (item PQ {r[3]})".replace(",", "."), 4.5)
    text(o, 0, 3, f"Modelo: {modelo}"[:120], 3.5)


SW, SH = 330, 245
celulas = [(c * SW, -r * SH) for r in range(3) for c in range(4)]
put("(setvar \"CMDECHO\" 0)"); put("(setvar \"FILEDIA\" 0)"); put("(setvar \"OSMODE\" 0)")
for n, cor in (("CONTORNO", 7), ("COTAS", 1), ("TEXTO", 3), ("MOLDURA", 8)):
    put("_.-LAYER"); put("_M"); put(n); put("_C"); put(str(cor)); put(n); put("")
for v, x in (("DIMTXT", 4.5), ("DIMASZ", 3.5), ("DIMEXO", 1.5), ("DIMEXE", 2), ("DIMGAP", 1), ("DIMDEC", 3), ("DIMLFAC", 1 / K), ("DIMTIH", 0), ("DIMTOH", 0)):
    put(f"(setvar \"{v}\" {x})")
put("(setvar \"DIMDSEP\" \",\")"); put("(setvar \"DIMZIN\" 8)")
text((0, 0), 0, 270, "MEMORIA DE PESO - ROMANEIO 2026-5110 / PRT-5008 - NF-RM-5110-5008 - peso teorico = volume x densidade", 10)
text((0, 0), 0, 256, f"Desenho em escala {K:g}:1; cotas em mm reais. Furos roscados no diametro primitivo; zincagem e rosca desprezadas. Gerado em 17/11/2026.", 6)

it = iter(celulas)


def nova():
    o = next(it)
    layer("MOLDURA"); put("_.RECTANG"); put(f"{o[0] - 5},{o[1] - 5}"); put(f"{o[0] + SW - 15},{o[1] + SH - 10}")
    return o


def arruela(ref, tit):
    o = nova(); De, Di, e = mem[ref][7:10]
    c = (o[0] + 0, o[1] + 60)
    circ(c, 20, 25, De); circ(c, 20, 25, Di)
    dim(c, (20 - De / 2, 25), (20 + De / 2, 25), (20, 25 - De / 2 - 6), True)
    dim(c, (20 - Di / 2, 25), (20 + Di / 2, 25), (20, 25 + De / 2 + 6), True)
    rect(c, 55, 25 - De / 2, 55 + e, 25 + De / 2)
    line(c, (55, 25 - Di / 2), (55 + e, 25 - Di / 2)); line(c, (55, 25 + Di / 2), (55 + e, 25 + Di / 2))
    dim(c, (55, 25 + De / 2), (55 + e, 25 + De / 2), (55 + e / 2, 25 + De / 2 + 6))
    text(o, 0, 207, "Vista de topo                     Corte lateral", 4.5)
    cab(o, ref, tit, mem[ref][7:13], "anel: pi/4 x (De^2 - Di^2) x e")


def porca(ref, tit):
    o = nova(); S, m, d = mem[ref][7:10]
    c = (o[0], o[1] + 60)
    hexa(c, 22, 25, S); circ(c, 22, 25, d)
    dim(c, (22, 25 - S / 2), (22, 25 + S / 2), (22 - S / 2 - 8, 25))
    dim(c, (22 - d / 2, 25), (22 + d / 2, 25), (22, 25 + S / 2 + 6), True)
    ac = 2 * S / math.sqrt(3)
    rect(c, 60, 25 - ac / 2, 60 + m, 25 + ac / 2)
    for y in (-S / 2 / math.sqrt(3), S / 2 / math.sqrt(3)):
        line(c, (60, 25 + y), (60 + m, 25 + y))
    dim(c, (60, 25 + ac / 2), (60 + m, 25 + ac / 2), (60 + m / 2, 25 + ac / 2 + 6))
    text(o, 0, 207, "Vista de topo (chave S)              Vista lateral (altura m)", 4.5)
    cab(o, ref, tit, None, "prisma sextavado: (raiz(3)/2 x S^2 - pi/4 x d^2) x m")


def losang(ref, tit):
    o = nova(); Lc, W, t, ch, d, dp = mem[ref][7:13]
    c = (o[0], o[1] + 60)
    x0, y0 = 4, 25 - W / 2
    closed(c, (x0 + ch, y0), (x0 + Lc, y0), (x0 + Lc, y0 + W - ch), (x0 + Lc - ch, y0 + W), (x0, y0 + W), (x0, y0 + ch))
    circ(c, x0 + Lc / 2, 25, d); circ(c, x0 + Lc * 0.8, 25, dp)
    dim(c, (x0, y0), (x0 + Lc, y0), (x0 + Lc / 2, y0 - 6))
    dim(c, (x0 + Lc, y0), (x0 + Lc, y0 + W), (x0 + Lc + 7, 25))
    dim(c, (x0 + Lc / 2 - d / 2, 25), (x0 + Lc / 2 + d / 2, 25), (x0 + Lc / 2, y0 + W + 6), True)
    dim(c, (x0, y0), (x0 + ch, y0), (x0 + ch / 2, y0 - 12))
    rect(c, 62, 25 - t / 2, 62 + Lc, 25 + t / 2)
    rect(c, 62 + Lc * 0.8 - dp / 2, 25 + t / 2, 62 + Lc * 0.8 + dp / 2, 25 + t / 2 + 3)
    dim(c, (62, 25 - t / 2), (62, 25 + t / 2), (58, 25))
    text(o, 0, 207, "Vista de topo (chanfros c x c em 2 cantos, pino)       Vista lateral (esp. t)", 4.5)
    cab(o, ref, tit, None, "chapa: (L x W - c^2 - pi/4 x d^2) x t + pino pi/4 x dp^2 x t")


def autobroc(ref, tit):
    o = nova(); dh, lh, S, h, da, ea = mem[ref][7:13]
    c = (o[0], o[1] + 60)
    x = 20; ytop = 38
    rect(c, x - S / 2, ytop - h, x + S / 2, ytop)
    rect(c, x - da / 2, ytop - h - ea, x + da / 2, ytop - h)
    yb = ytop - h - ea
    closed(c, (x - dh / 2, yb), (x + dh / 2, yb), (x + dh / 2, yb - lh + 3), (x, yb - lh), (x - dh / 2, yb - lh + 3))
    dim(c, (x - dh / 2, yb - 8), (x + dh / 2, yb - 8), (x + dh / 2 + 8, yb - 8), True)
    dim(c, (x + da / 2, yb), (x + da / 2, yb - lh), (x + da / 2 + 6, yb - lh / 2))
    dim(c, (x - S / 2, ytop), (x + S / 2, ytop), (x, ytop + 6))
    dim(c, (x - da / 2, yb), (x + da / 2, yb), (x, yb - lh - 6), True)
    hexa(c, 65, 25, S); circ(c, 65, 25, da)
    text(o, 0, 207, "Vista lateral (cabeca, arruela, haste)      Vista de topo", 4.5)
    cab(o, ref, tit, None, "haste pi/4 x d^2 x L + cabeca raiz(3)/2 x S^2 x h + arruela pi/4 x (Da^2 - d^2) x e")


def bucha(ref, tit):
    o = nova(); De, Di, Lb, Da, ea, fr = mem[ref][7:13]
    c = (o[0], o[1] + 60)
    x = 20; y1 = 36
    rect(c, x - Da / 2, y1, x + Da / 2, y1 + ea)
    rect(c, x - De / 2, y1 - Lb, x + De / 2, y1)
    line(c, (x - Di / 2, y1 + ea), (x - Di / 2, y1 - Lb)); line(c, (x + Di / 2, y1 + ea), (x + Di / 2, y1 - Lb))
    dim(c, (x + De / 2, y1), (x + De / 2, y1 - Lb), (x + De / 2 + 6, y1 - Lb / 2))
    dim(c, (x - De / 2, y1 - Lb), (x + De / 2, y1 - Lb), (x, y1 - Lb - 6), True)
    dim(c, (x - Da / 2, y1 + ea), (x + Da / 2, y1 + ea), (x, y1 + ea + 6), True)
    circ(c, 60, 25, Da); circ(c, 60, 25, De); circ(c, 60, 25, Di)
    dim(c, (60 - Di / 2, 25), (60 + Di / 2, 25), (60, 25 - Da / 2 - 6), True)
    text(o, 0, 207, f"Corte longitudinal (rasgos de expansao = {fr * 100:.0f}% do corpo)      Vista de topo", 4.5)
    cab(o, ref, tit, None, "tubo pi/4 x (De^2 - Di^2) x L x (1 - rasgos) + aba pi/4 x (Da^2 - Di^2) x e")


def term_comp(ref, tit):
    o = nova(); De, Di, Lb, W, Lp, ep = mem[ref][7:13]
    c = (o[0] + 20, o[1] + 75)
    y = 30
    rect(c, 2, y - De / 2, 2 + Lb, y + De / 2)
    line(c, (2, y - Di / 2), (2 + Lb, y - Di / 2)); line(c, (2, y + Di / 2), (2 + Lb, y + Di / 2))
    rect(c, 2 + Lb, y - ep / 2, 2 + Lb + Lp, y + ep / 2)
    dim(c, (2, y + De / 2), (2 + Lb, y + De / 2), (2 + Lb / 2, y + De / 2 + 6))
    dim(c, (2 + Lb, y + ep / 2), (2 + Lb + Lp, y + ep / 2), (2 + Lb + Lp / 2, y + De / 2 + 6))
    dim(c, (2, y - De / 2), (2, y + De / 2), (-4, y), True)
    dim(c, (2 + Lb + Lp, y - ep / 2), (2 + Lb + Lp, y + ep / 2), (2 + Lb + Lp + 6, y))
    y2 = 5
    rect(c, 2, y2 - De / 2, 2 + Lb, y2 + De / 2); rect(c, 2 + Lb, y2 - W / 2, 2 + Lb + Lp, y2 + W / 2)
    circ(c, 2 + Lb + Lp / 2, y2, 10.5)
    dim(c, (2 + Lb + Lp, y2 - W / 2), (2 + Lb + Lp, y2 + W / 2), (2 + Lb + Lp + 6, y2))
    text(o, 0, 207, "Vista lateral (barril + palma)  /  vista de topo (furo M10 = 10,5)", 4.5)
    cab(o, ref, tit, None, "barril pi/4 x (De^2 - Di^2) x L + palma (W x Lp - pi/4 x 10,5^2) x e")


def term_pres(ref, tit):
    o = nova(); a, Lc, dc, Ll, el, vp = mem[ref][7:13]
    c = (o[0] + 20, o[1] + 75)
    y = 28
    rect(c, 2, y - a / 2, 2 + Lc, y + a / 2); rect(c, 2 + Lc, y - a / 2, 2 + Lc + Ll, y + a / 2)
    circ(c, 2 + Lc + Ll / 2, y, 11)
    dim(c, (2, y + a / 2), (2 + Lc, y + a / 2), (2 + Lc / 2, y + a / 2 + 6))
    dim(c, (2 + Lc, y + a / 2), (2 + Lc + Ll, y + a / 2), (2 + Lc + Ll / 2, y + a / 2 + 6))
    dim(c, (2, y - a / 2), (2, y + a / 2), (-4, y))
    rect(c, 70, y - a / 2, 70 + a, y + a / 2); circ(c, 70 + a / 2, y, dc)
    dim(c, (70 + a / 2 - dc / 2, y), (70 + a / 2 + dc / 2, y), (70 + a / 2, y - a / 2 - 6), True)
    y2 = 2
    rect(c, 2, y2 - a / 2, 2 + Lc, y2 + a / 2); rect(c, 2 + Lc, y2 - a / 2, 2 + Lc + Ll, y2 - a / 2 + el)
    dim(c, (2 + Lc + Ll, y2 - a / 2), (2 + Lc + Ll, y2 - a / 2 + el), (2 + Lc + Ll + 6, y2 - a / 2 + el / 2))
    text(o, 0, 207, f"Topo (corpo + lingueta, furo 11)  /  frente (furo do cabo)  /  lateral (esp. lingueta). Parafuso M8x16 = {vp:.0f} mm3", 4.0)
    cab(o, ref, tit, None, "corpo a x a x L - furo do cabo + lingueta (a x Ll - pi/4 x 11^2) x e + parafuso")


arruela("P14", "ARRUELA LISA 3/8\" (ASME B18.22.1 tipo A N)")
arruela("P15", "ARRUELA LISA 1/4\" (ASME B18.22.1 tipo A N)")
porca("P54", "PORCA SEXT. 3/8\"-16 UNC (ASME B18.2.2)")
porca("P55", "PORCA SEXT. 1/4\"-20 UNC (ASME B18.2.2)")
porca("P53", "PORCA SEXT. 1/2\"-13 UNC (ASME B18.2.2)")
losang("P51", "PORCA LOSANGULAR C/ PINO 1/4\" (perfilado 38x38)")
losang("P52", "PORCA LOSANGULAR C/ PINO 3/8\" (perfilado 38x38)")
autobroc("P48", "PARAF. AUTOBROCANTE #12-14 x 3/4\" C/ ARRUELA")
bucha("P18", "BUCHA PLASTICA S6 C/ ABA (nailon PA6)")
term_comp("P63", "TERMINAL COMPRESSAO 50 mm2 M10 1 FURO (cobre)")
term_pres("P64", "TERMINAL PRESSAO TA-50 50 mm2 (latao)")

put("_.ZOOM"); put("_E")
put("_.SAVEAS"); put("2018"); put(f'"{DWG}"')
put("_.-PLOT"); put("_Y"); put("Model"); put("DWG To PDF.pc3"); put("ISO full bleed A3 (420.00 x 297.00 MM)")
put("_M"); put("_L"); put("_N"); put("_E"); put("_F"); put("_C"); put("_Y"); put("monochrome.ctb"); put("_Y"); put("_A")
put(f'"{PDF}"'); put("_N"); put("_Y")
put("_.QSAVE")
open(SCR, "w", encoding="cp1252", errors="replace").write("\n".join(L) + "\n")
print("linhas de script:", len(L))
