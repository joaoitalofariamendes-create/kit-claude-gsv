import json, re, unicodedata, sys
S = sys.argv[1]
def nz(s): return re.sub(r"[^A-Z ]", " ", unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().upper()).split()
ponto = json.load(open(f"{S}/ponto.json", encoding="utf-8"))
# RDO engenharia: nome, bloco, ini, fim
rdo = []
for arq, pref in [("rdos0312.txt","ENG"), ("prep0312.txt","PREP")]:
    aba = None; bloco = None
    for l in open(f"{S}/{arq}", encoding="utf-8"):
        if l.startswith("=== "): aba = l[4:].split("|")[0].strip()
        if l.startswith("#####"): f = l[6:].strip()
        m = re.search(r"A(?:1[45]|5[146]|51)=(PRT-[^|]+)", l)
        if m: bloco = m.group(1)[:40].strip()
        m = re.match(r"B(\d+)=([^|]+)\|\s*[GF]\d+=([^|]+)\|\s*I\d+=([^|]+)\|\s*J\d+=([^|]+)", l)
        if m and not m.group(2).strip().startswith(("Colab","Descri")):
            rdo.append(dict(nome=m.group(2).strip(), fonte=f"{f[:22]}|{aba}|{bloco or ''}", ini=m.group(4).strip(), fim=m.group(5).strip()))
grupo = json.load(open(f"{S}/grupo_listas.json", encoding="utf-8"))
for eq, nomes in grupo.items():
    for n in nomes: rdo.append(dict(nome=n, fonte="GRUPO "+eq, ini="", fim=""))
def casa(curto, longo):
    a, b = nz(curto), nz(longo)
    if not a or not b or a[0] != b[0]: return False
    for t in a[1:]:
        if t in ("DA","DE","DO","DOS","DAS","E"): continue
        if len(t) == 1:
            if not any(x[0] == t for x in b[1:]): return False
        elif not any(x.startswith(t[:4]) for x in b[1:]): return False
    return True
FORA = json.load(open(f"{S}/fora.json", encoding="utf-8"))
res_p = {}
for p, dias in ponto.items():
    hits = [r for r in rdo if casa(r["nome"], p)]
    res_p[p] = hits
print("### 1. BATEU PONTO 03/12 E NAO ESTA EM RDO NEM EM LISTA DO GRUPO")
for p, dias in sorted(ponto.items()):
    if "12-03" in dias and not res_p[p]: print(f"  {p}: {' '.join(dias['12-03'])}")
print("\n### 2. EM RDO/GRUPO 03/12 SEM BATIDA NO DIA (ou sem cadastro achado)")
for r in rdo:
    ps = [p for p in ponto if casa(r["nome"], p)]
    if not ps: print(f"  {r['nome']:28} [{r['fonte']}] -> sem nome no ponto"); continue
    if len(ps) > 1: print(f"  {r['nome']:28} [{r['fonte']}] -> AMBIGUO {ps}")
    for p in ps:
        if "12-03" not in ponto[p]: print(f"  {r['nome']:28} [{r['fonte']}] -> {p}: sem batida 03/12 (02:{ponto[p].get('12-02')} 04:{ponto[p].get('12-04')})")
print("\n### 3. RDO ENG: FIM NO RDO x ULTIMA BATIDA 03/12 (dif > 40 min, saida com >=3 batidas)")
def mi(h): h=h.replace(";",":"); return int(h[:2])*60+int(h[3:5])
for r in rdo:
    if not r["fim"] or r["ini"] == "19:00": continue
    for p in [p for p in ponto if casa(r["nome"], p)]:
        b = ponto[p].get("12-03")
        if not b: continue
        ult = b[-1]
        if len(b) >= 3 and abs(mi(ult) - mi(r["fim"])) > 40:
            print(f"  {r['nome']:28} RDO {r['ini']}-{r['fim']} [{r['fonte'][:40]}] ponto: {' '.join(b)}")
        if len(b) < 3: print(f"  (so entrada) {r['nome']:24} RDO {r['ini']}-{r['fim']} ponto: {' '.join(b)}")
print("\n### 4. NOTURNO RDO 5803 / Josiclei: batidas 03 e 04")
for r in rdo:
    if r["ini"] == "19:00" or "JOSICLEI" in r["fonte"].upper():
        for p in [p for p in ponto if casa(r["nome"], p)]:
            print(f"  {r['nome']:26} 03:{ponto[p].get('12-03')} 04:{ponto[p].get('12-04')}")
