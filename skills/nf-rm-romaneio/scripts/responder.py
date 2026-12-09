"""Rascunho de RESPOSTA (mesma conversa) no Gmail da GSV, usando o gmail_gsv (só rascunho; nunca envia).
Uso: responder.py UID corpo.txt para cc anexo1 [anexo2 ...]"""
import sys
sys.path.insert(0, r"C:\Users\GSV\Desktop\Trabalho\_sistema\gmail_gsv")
import gmail_gsv as g
from email import policy

uid, corpo_arq, para, cc, anexos = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:]
c = g.conectar()
g.abrir_todos(c)
orig = g.baixar(c, uid)
corpo = open(corpo_arq, encoding="utf-8").read()
corpo += (f"\n\nEm {orig['Date']}, {orig['From']} escreveu:\n" + "\n".join("> " + l for l in g.texto(orig).splitlines()))
assunto = orig["Subject"] if str(orig["Subject"]).lower().startswith("re:") else f"RE: {orig['Subject']}"
m = g.montar_rascunho(para.split(","), cc.split(","), assunto, corpo, anexos)
m["In-Reply-To"] = orig["Message-ID"]
m["References"] = ((orig["References"] or "") + " " + orig["Message-ID"]).strip()
tipo, d = c.append(c.esp["\\Drafts"], "(\\Draft)", None, m.as_bytes(policy=policy.SMTP))
print({"rascunho": tipo == "OK", "assunto": m["Subject"], "para": m["To"], "cc": m["Cc"], "anexos": [p.get_filename() for p in g.anexos_de(m)]})
c.logout()
