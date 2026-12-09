"""Rascunho de RESPOSTA a um e-mail que está na Lixeira do Gmail GSV (só lê de lá; não restaura; nunca envia).
Uso: responder_lixeira.py "assunto exato do original" corpo.txt para cc anexo1 [anexo2 ...]"""
import sys
sys.path.insert(0, r"C:\Users\GSV\Desktop\Trabalho\_sistema\gmail_gsv")
import gmail_gsv as g
from email import policy
from email.header import decode_header, make_header

sys.stdout.reconfigure(encoding="utf-8")
assunto_orig, corpo_arq, para, cc, anexos = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:]
c = g.conectar()
tipo, _ = c.select(c.esp.get("\\Trash", "\"[Gmail]/Lixeira\""), readonly=True)
assert tipo == "OK", "não abriu a Lixeira"
chave = [w for w in assunto_orig.split() if w.isascii() and any(ch.isdigit() for ch in w)][0]   # ex.: 26-5123
tipo, d = c.uid("search", None, "SUBJECT", f'"{chave}"')
uids = d[0].split()
orig = None
for u in uids:
    m = g.baixar(c, int(u))
    s = str(make_header(decode_header(m["Subject"] or "")))
    de = str(m["From"] or "")
    if s.strip() == assunto_orig and "mateus.henrique" in de.lower():
        orig = m
        print("original:", int(u), m["Date"], de)
        break
assert orig is not None, f"original não achado na Lixeira ({len(uids)} candidatos)"
corpo = open(corpo_arq, encoding="utf-8").read()
corpo += (f"\n\nEm {orig['Date']}, {orig['From']} escreveu:\n" + "\n".join("> " + l for l in g.texto(orig).splitlines()))
assunto = f"RE: {assunto_orig}"
m = g.montar_rascunho(para.split(","), cc.split(","), assunto, corpo, anexos)
m["In-Reply-To"] = orig["Message-ID"]
m["References"] = ((orig["References"] or "") + " " + orig["Message-ID"]).strip()
tipo, d = c.append(c.esp["\\Drafts"], "(\\Draft)", None, m.as_bytes(policy=policy.SMTP))
print({"rascunho": tipo == "OK", "assunto": m["Subject"], "para": m["To"], "cc": m["Cc"],
       "anexos": [p.get_filename() for p in g.anexos_de(m)]})
c.logout()
