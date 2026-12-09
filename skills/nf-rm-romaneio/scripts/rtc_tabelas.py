"""Tabelas oficiais da Reforma Tributária (CBS/IBS) para conferir NF de material, sem subir a API Java da Receita.

Fonte: github.com/ReceitaFederal/calculadora-rtc-regime-regular (migrações Flyway -> SQLite local).

  python rtc_tabelas.py atualizar                 clona/atualiza o repositório e gera o banco
  python rtc_tabelas.py cst                       lista CST de IBS/CBS
  python rtc_tabelas.py classtrib <termo|código> [55|91]   cClassTrib (55 = NF-e, 91 = NFS-e)
  python rtc_tabelas.py ncm <ncm>                 tratamento especial do NCM (vazio = tributação integral)
  python rtc_tabelas.py aliquotas                 alíquotas de referência (só 2026 cadastrado)
  python rtc_tabelas.py grupo2026 vProd [vFrete vOutro vDesc vPIS vCOFINS vICMS]   CBS/IBS de teste de um item
"""
import glob, os, re, sqlite3, subprocess, sys

PASTA = os.path.join(os.path.expanduser("~"), "Tools", "receita-rtc")
REPO = os.path.join(PASTA, "calculadora-rtc-regime-regular")
DB = os.path.join(PASTA, "rtc.db")
URL = "https://github.com/ReceitaFederal/calculadora-rtc-regime-regular"


def atualizar():
    os.makedirs(PASTA, exist_ok=True)
    if os.path.isdir(os.path.join(REPO, ".git")):
        subprocess.run(["git", "-C", REPO, "pull", "-q", "--ff-only"], check=True)
    else:
        # só precisamos do SQL; checkout esparso evita nomes de arquivo longos que falham no Windows
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", URL, REPO], check=True)
        subprocess.run(["git", "-C", REPO, "sparse-checkout", "set", "flyway/sql"], check=True)
    sql = os.path.join(REPO, "flyway", "sql")
    arqs = [f"{sql}/criacao/beforeMigrate.sql", f"{sql}/criacao/B0001__sistema_tributario_completo.sql"]
    arqs += sorted(glob.glob(f"{sql}/manutencao/V*.sql"), key=lambda p: int(re.search(r"V(\d+)__", p).group(1)))
    arqs.append(f"{sql}/criacao/afterMigrate.sql")
    tmp = DB + ".novo"
    if os.path.exists(tmp):
        os.remove(tmp)
    c = sqlite3.connect(tmp)
    fk = re.compile(r"(?i)pragma\s+foreign_keys\s*=\s*on")  # Flyway desliga FK dentro das cargas; aqui fica desligada
    for a in arqs:
        c.executescript(fk.sub("PRAGMA foreign_keys=OFF", open(a, encoding="utf-8").read()))
    c.commit()
    assert not c.execute("pragma foreign_key_check").fetchall(), "banco gerado com FK quebrada"
    c.close()
    os.replace(tmp, DB)  # só troca o banco se a carga inteira passou
    print("banco:", DB)


def con():
    if not os.path.exists(DB):
        sys.exit("banco não existe: rode  python rtc_tabelas.py atualizar")
    return sqlite3.connect(DB)


def grupo2026(vProd, vFrete=0, vOutro=0, vDesc=0, vPIS=0, vCOFINS=0, vICMS=0):
    """Base RG 2026 (ElementoBaseCalculo do repo): soma vProd/vFrete/vOutro, tira vDesc/PIS/COFINS/ICMS.
    Alíquotas de teste 2026: CBS 0,9%, IBS UF 0,1%, IBS Mun 0%."""
    base = round(vProd + vFrete + vOutro - vDesc - vPIS - vCOFINS - vICMS, 2)
    return {"vBC": base, "vCBS": round(base * 0.009, 2), "vIBSUF": round(base * 0.001, 2), "vIBSMun": 0.0}


def _demo():
    g = grupo2026(1000, vPIS=16.5, vCOFINS=76, vICMS=190)
    assert g == {"vBC": 717.5, "vCBS": 6.46, "vIBSUF": 0.72, "vIBSMun": 0.0}, g


if __name__ == "__main__":
    _demo()
    a = sys.argv[1:] or ["-h"]
    cmd = a[0]
    if cmd == "atualizar":
        atualizar()
    elif cmd == "cst":
        for r in con().execute("select SITR_CD, SITR_DESCRICAO, SITR_INICIO_VIGENCIA from SITUACAO_TRIBUTARIA "
                               "where SITR_INICIO_VIGENCIA='2026-01-01' order by 1"):
            print(*r, sep=" | ")
    elif cmd == "classtrib":
        termo = a[1] if len(a) > 1 else ""
        q = ("select s.SITR_CD, t.CLTR_CD, t.CLTR_DESCRICAO, t.CLTR_TIPO_ALIQUOTA from CLASSIFICACAO_TRIBUTARIA t "
             "join SITUACAO_TRIBUTARIA s on s.SITR_ID=t.CLTR_SITR_ID where (t.CLTR_CD=? or t.CLTR_DESCRICAO like ?) "
             "and t.CLTR_FIM_VIGENCIA is null")
        p = [termo, f"%{termo}%"]
        if len(a) > 2:
            q += (" and t.CLTR_ID in (select TDCL_CLTR_ID from TIPO_DFE_CLASSIFICACAO d "
                  "join TIPO_DFE f on f.TPDF_ID=d.TDCL_TPDF_ID where f.TPDF_TIPO=?)")
            p.append(int(a[2]))
        for r in con().execute(q + " order by 2", p):
            print(*r, sep=" | ")
    elif cmd == "ncm":
        rows = con().execute("select n.NCMA_NCM_CD, t.CLTR_CD, t.CLTR_DESCRICAO from NCM_APLICAVEL n "
                             "join CLASSIFICACAO_TRIBUTARIA t on t.CLTR_ID=n.NCMA_CLTR_ID "
                             "where ? like n.NCMA_NCM_CD || '%' and n.NCMA_FIM_VIGENCIA is null",
                             [a[1].replace(".", "")]).fetchall()
        print(*(" | ".join(map(str, r)) for r in rows), sep="\n") if rows else print(
            "sem tratamento especial: CST 000 / cClassTrib 000001 (tributação integral)")
    elif cmd == "aliquotas":
        for r in con().execute("select b.TBTO_SIGLA, a.ALRE_VALOR, a.ALRE_INICIO_VIGENCIA, a.ALRE_FIM_VIGENCIA "
                               "from ALIQUOTA_REFERENCIA a join TRIBUTO b on b.TBTO_ID=a.ALRE_TBTO_ID"):
            print(*r, sep=" | ")
    elif cmd == "grupo2026":
        print(grupo2026(*map(float, a[1:])))
    else:
        print(__doc__)
