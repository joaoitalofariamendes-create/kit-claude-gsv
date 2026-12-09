"""Peso teórico do romaneio 26-5123 (PRT_5037) pela lista de material dos desenhos B240-13-21562/63/64 r0.
Aço 7850 kg/m3; W200x26,0 = 26,0 kg/m (lista do desenho). Parafusos/porcas/arruelas fora (não estão no romaneio)."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
POL = 25.4
RHO = 7850e-9  # kg/mm3


def ch(n, a, b, e):          # chapa a x b mm, espessura e (mm)
    return n * a * b * e * RHO


def w(n, L):                 # W200x26,0
    return n * L / 1000 * 26.0


def cant(n, aba, e, L):      # cantoneira abas iguais
    return n * (2 * aba * e - e * e) * L * RHO


def tubo(n, b, e, L):        # tubo quadrado b x b x e
    return n * (b * b - (b - 2 * e) ** 2) * L * RHO


T38, T14 = 3 / 8 * POL, 1 / 4 * POL
# (desenho, pos, qtd, descrição, kg, linha do romaneio)
P = []
def add(des, pos, n, desc, kg, lin):
    P.append(dict(des=des, pos=pos, n=n, desc=desc, kg=round(kg, 3), lin=lin))

D = "21562"
add(D, "A01", 2, "PERFIL W200X26,0 x 4310", w(2, 4310), 1)
add(D, "A02", 4, "CH. 100x75x3/8\"", ch(4, 100, 75, T38), 1)
add(D, "A03", 2, "CH. 360x220x3/8\" (chapa de base)", ch(2, 360, 220, T38), 1)
add(D, "A04", 8, "CH. 132x62x3/8\"", ch(8, 132, 62, T38), 1)
add(D, "A05", 6, "CANT. 1.1/2\"x3/16\" x 90 (sup. calha)", cant(6, 1.5 * POL, 3 / 16 * POL, 90), 2)
add(D, "A06", 12, "CH. 42x30x1/4\" (sup. calha)", ch(12, 42, 30, T14), 2)
add(D, "A07", 6, "CH. 315x42x2 mm (sup. calha)", ch(6, 315, 42, 2), 2)
add(D, "A09", 1, "PERFIL W200X26,0 x 5900 (tesoura)", w(1, 5900), 2)
add(D, "A10", 2, "CH. 80x55x3/8\"", ch(2, 80, 55, T38), 2)
add(D, "A11", 4, "CH. 110x85x3/8\"", ch(4, 110, 85, T38), 2)
add(D, "A12", 8, "CH. 150x130x1/4\" (sup. terças)", ch(8, 150, 130, T14), 2)
add(D, "A13", 8, "CH. 100x150x1/4\" (sup. terças)", ch(8, 100, 150, T14), 2)
add(D, "A14", 4, "CH. 160x90x3/8\" (lig. platibanda)", ch(4, 160, 90, T38), 2)
add(D, "A15", 4, "TUBO QUAD. 80x80x4 x 145 (lig. platibanda)", tubo(4, 80, 4, 145), 2)
add(D, "A16", 1, "PERFIL W200X26,0 x 1367", w(1, 1367), 3)
add(D, "A17", 1, "PERFIL W200X26,0 x 390", w(1, 390), 3)
add(D, "A18", 1, "PERFIL W200X26,0 x 550", w(1, 550), 3)
add(D, "A19", 1, "CH. 133x625x3/8\"", ch(1, 133, 625, T38), 3)
add(D, "A20", 4, "CH. 190x64x3/8\"", ch(4, 190, 64, T38), 3)
add(D, "A21", 1, "CH. 133x212x3/8\"", ch(1, 133, 212, T38), 3)
D = "21563"
add(D, "A09", 1, "PERFIL W200X26,0 x 5900 (tesoura)", w(1, 5900), 4)
add(D, "A10", 2, "CH. 80x55x3/8\"", ch(2, 80, 55, T38), 4)
add(D, "A11", 4, "CH. 110x85x3/8\"", ch(4, 110, 85, T38), 4)
add(D, "A12", 8, "CH. 150x130x1/4\" (sup. terças)", ch(8, 150, 130, T14), 4)
add(D, "A13", 8, "CH. 100x150x1/4\" (sup. terças)", ch(8, 100, 150, T14), 4)
add(D, "A16", 1, "PERFIL W200X26,0 x 1367", w(1, 1367), 5)
add(D, "A17", 1, "PERFIL W200X26,0 x 390", w(1, 390), 5)
add(D, "A18", 1, "PERFIL W200X26,0 x 550", w(1, 550), 5)
add(D, "A19", 1, "CH. 133x625x3/8\"", ch(1, 133, 625, T38), 5)
add(D, "A20", 4, "CH. 190x64x3/8\"", ch(4, 190, 64, T38), 5)
add(D, "A21", 1, "CH. 133x212x3/8\"", ch(1, 133, 212, T38), 5)
D = "21564"
add(D, "A09", 1, "PERFIL W200X26,0 x 5900 (tesoura)", w(1, 5900), 6)
add(D, "A10", 2, "CH. 80x55x3/8\"", ch(2, 80, 55, T38), 6)
add(D, "A11", 4, "CH. 110x85x3/8\"", ch(4, 110, 85, T38), 6)
add(D, "A12", 8, "CH. 150x130x1/4\" (sup. terças)", ch(8, 150, 130, T14), 6)
add(D, "A13", 8, "CH. 100x150x1/4\" (sup. terças)", ch(8, 100, 150, T14), 6)
add(D, "A16", 1, "PERFIL W200X26,0 x 1367", w(1, 1367), 7)
add(D, "A17", 1, "PERFIL W200X26,0 x 475", w(1, 475), 7)
add(D, "A18", 1, "PERFIL W200X26,0 x 671", w(1, 671), 7)
add(D, "A19", 1, "PERFIL W200X26,0 x 567", w(1, 567), 7)
add(D, "A20", 1, "CH. 133x625x3/8\"", ch(1, 133, 625, T38), 7)
add(D, "A21", 4, "CH. 190x64x3/8\" (lista diz 12 pç, mas peso total 3,60 kg = 4 pç)", ch(4, 190, 64, T38), 7)
add(D, "A22", 1, "CH. 133x212x3/8\"", ch(1, 133, 212, T38), 7)

lin = {}
for p in P:
    lin[p["lin"]] = lin.get(p["lin"], 0) + p["kg"]
tot = sum(p["kg"] for p in P)
wt = sum(p["kg"] for p in P if "PERFIL" in p["desc"])
for k in sorted(lin):
    print(f"linha {k}: {lin[k]:.2f} kg")
print(f"perfis W {wt:.2f} | chapas/outros {tot - wt:.2f} | TOTAL {tot:.2f} kg")
extra_a21 = ch(8, 190, 64, T38)
print(f"se A21 do 21564 fossem 12 pç: +{extra_a21:.2f} kg")
json.dump(dict(pecas=P, linhas={str(k): round(v, 2) for k, v in lin.items()}, total=round(tot, 2)),
          open("peso_teorico.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
