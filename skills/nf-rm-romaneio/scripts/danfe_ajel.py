"""Itens das DANFEs da AJEL (texto do pdfplumber) -> json. Uso: danfe_ajel.py saida.json txt1 txt2 ..."""
import sys, re, json
sys.stdout.reconfigure(encoding="utf-8")
# linha da bucha plástica sai embaralhada no texto do PDF (NCM/CST/CFOP colados): trata à parte
BUCHA = re.compile(r"^(30565) (BUCHA PLASTICA S6 C/ABA) .*?5102 (PC) (\d+) ([\d.]+,\d+) ([\d.]+,\d+) ")
LIN = re.compile(r"^(\d+) (.+?) ?(\d{8}) (\d{3}) (\d{4}) ([A-Z]{1,3}) ([\d.]+(?:,\d+)?) ([\d.]+,\d+) ([\d.]+,\d+) ([\d.]+,\d+) ([\d.]+,\d+) ([\d.]+,\d+) ([\d.]+,\d+) ([\d.]+,\d+) ([\d.]+,\d+) ([\d.]+,\d+)")
num = lambda s: float(s.replace(".", "").replace(",", "."))
itens = []
for arq in sys.argv[2:]:
    t = open(arq, encoding="utf-8").read()
    nf = re.search(r"Nº\. (\d+) SÉRIE", t).group(1)
    tot = num(re.search(r"VALOR TOTAL DA NOTA\n.*?R\$ ?[\d.,]+ R\$[\d.,]+ R\$[\d.,]+ R\$[\d.,]+ R\$([\d.,]+)", t).group(1))
    soma = 0
    for l in t.splitlines():
        b = BUCHA.match(l)
        if b:
            g = b.groups()
            itens.append(dict(nf=nf, cod=g[0], desc=g[1], ncm="39259090", cst="020", cfop="5102", un=g[2], qtd=num(g[3]),
                              vunit=num(g[4]), vtot=num(g[5]), ipi=0.0, aliq_ipi=0.0, obs="NCM 39259090 decodificado do texto embaralhado (dígitos intercalados com a marca); confere com a NF 5008 (bucha S8)"))
            soma += num(g[5])
            continue
        m = LIN.match(l)
        if m:
            g = m.groups()
            it = dict(nf=nf, cod=g[0], desc=g[1], ncm=g[2], cst=g[3], cfop=g[4], un=g[5], qtd=num(g[6]),
                      vunit=num(g[7]), vtot=num(g[8]), ipi=num(g[13]), aliq_ipi=num(g[15]))
            itens.append(it)
            soma += it["vtot"] + it["ipi"]
    print(nf, "itens", sum(1 for i in itens if i["nf"] == nf), "soma", round(soma, 2), "total NF", tot)
    assert abs(soma - tot) < 0.02, (nf, soma, tot)
json.dump(itens, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
