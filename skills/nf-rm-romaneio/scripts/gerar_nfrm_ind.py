"""Gera a NF-RM de material FABRICADO pela GSV (NF de venda de produção, CFOP 5101) no padrão do André.
Modelo: NF-RM-5108-5043.xlsx (só industrializados). Uso: gerar_nfrm_ind.py spec.json saida.xlsx

Diferenças para o modelo, para a NF sair igual à planilha:
- preço un. de venda = preço da PQ (ROUND 2) direto; o modelo calculava ROUND(valor/1,2825,2)×1,2825 e dava
  34.840,07 no 2.11.1 (PQ 34.840,08);
- quantidade = ROUND(peso do romaneio / 1000, 4): o Omie emite a quantidade com 4 casas;
- valor da linha = ROUND(qtd × preço, 2), como a NF.
Quantidade de cada Ref. = soma da aba "Romaneio <n>" (peso por linha do romaneio)."""
import sys, json, copy
import openpyxl
from openpyxl.styles import Font, PatternFill

sys.stdout.reconfigure(encoding="utf-8")
MODELO = (r"G:\Drives compartilhados\GESTAO GSV-ANGLO\CONTRATO-4600034921\PRT - ANO 2026"
          r"\PRT-5043-FORNECIMENTO DE ESTRUTURA METALICA\PROPOSTA\NFs\NF-RM-5108-5043.xlsx")  # só leitura
spec = json.load(open(sys.argv[1], encoding="utf-8"))
prods, linhas = spec["produtos"], spec["linhas_rom"]
assert 1 <= len(prods) <= 12, "o Cadastro do modelo comporta I1 a I12"
refs = [p["ref"] for p in prods]
assert all(l["ref"] in refs for l in linhas) and all(l["desc"].strip() for l in linhas)
wb = openpyxl.load_workbook(MODELO)
ROM = f"Romaneio {spec['romaneio']}"

# ---------------------------------------------------------------- Produtos Industrializados (I1..I15 nas linhas 6..20)
ws = wb["Produtos Industrializados"]
for r in range(6, 21):
    for c in range(2, 11):
        ws.cell(r, c).value = None
for k, p in enumerate(prods):
    r = 6 + k
    assert ws.cell(r, 1).value == p["ref"], "Ref. fora de ordem (I1, I2, …)"
    ws.cell(r, 3, p["desc"]); ws.cell(r, 4, p["ncm"]); ws.cell(r, 5, p["un"])
    ws.cell(r, 6, f"=J{r}/Premissas!$C$30"); ws.cell(r, 7, 0); ws.cell(r, 8, p["obs"])
    ws.cell(r, 9, p["item"]); ws.cell(r, 10, p["preco"])

# ---------------------------------------------------------------- Faturamento Anglo (linhas 6..34, total 35)
ws = wb["Faturamento Anglo"]
M = "MATCH($B{r},'Cadastro Itens'!$A$5:$A$38,0)"
for r in range(6, 35):
    k = r - 6
    if k < len(prods):
        ref = prods[k]["ref"]
        ws.cell(r, 2, ref)
        div = "/1000" if prods[k]["un"] == "t" else ""          # t: peso kg ÷ 1000; un/m: a aba Romaneio já traz a qtde
        ws.cell(r, 8, f"=ROUND(SUMIF('{ROM}'!$G:$G,$B{r},'{ROM}'!$F:$F){div},4)")
        ws.cell(r, 8).number_format = "0.0000" if div else "0.##"
    else:
        ws.cell(r, 2).value = ws.cell(r, 8).value = None
    m = M.format(r=r)
    ws.cell(r, 11, f'=IF($B{r}="","",IF($C{r}="Revenda",ROUND(INDEX(\'Cadastro Itens\'!$L$5:$L$38,{m})/Premissas!$B$30,'
                   f'Premissas!$B$24),P{r}/Premissas!$C$30))')
    ws.cell(r, 16, f'=IF($B{r}="","",ROUND(INDEX(\'Cadastro Itens\'!$L$5:$L$38,{m}),Premissas!$B$24))')
    ws.cell(r, 19, f'=IF($B{r}="","",ROUND(H{r}*P{r},2))')
    ws.cell(r, 20, f'=IF($B{r}="","",ROUND(H{r}*R{r},2))')
ws["H35"].number_format = "0.0000"
for r in range(36, 46):
    ws.cell(r, 1).value = None
for i, t in enumerate(spec["fat_notas"], 36):
    ws.cell(i, 1, t)

# ---------------------------------------------------------------- textos das outras abas
wb["NF Compra"]["A1"] = f"NF de compra – não se aplica (romaneio {spec['romaneio_txt']}: produtos fabricados pela GSV)"
wc = wb["Cadastro Itens"]
wc["A40"] = f"Romaneio {spec['romaneio']}: somente produtos industrializados (sem NF de compra) – linhas de revenda vazias."
wc["A41"] = ("Industrializado: preço de venda = preço unitário da PQ contratual / PRT (R$/t, já com impostos). "
             "Quantidade = peso do romaneio em toneladas (aba Romaneio).")
wp = wb["Premissas"]
wp["B16"], wp["B17"] = "5949", "6949"
wp["D16"] = ("5101 venda de produção (fabricado pela GSV: material que passou por fabricação = NF de venda, Maraísa 23/11) | "
             "5949 outra saída (material comprado e repassado sem fabricação, CST 041)")
wp["D17"] = "6101 venda de produção (interestadual) | 6949 outra saída (interestadual)"

# ---------------------------------------------------------------- Romaneio (de onde sai a quantidade)
wr = wb.create_sheet(ROM, index=1)
wr["A1"] = f"Romaneio de embarque {spec['romaneio_txt']} – {spec['prt_txt']} (contrato 4600034921) – {spec['data_rom']}"
wr["A2"] = ("Linha do romaneio × item faturado. O peso é o do romaneio (Mateus). A quantidade de cada Ref. na aba "
            "Faturamento Anglo = soma desta aba ÷ 1000, com 4 casas.")
hdr = wb["NF Compra"]["A4"]
cab = ["Item rom.", "Item proposta (romaneio)", "Descrição (romaneio)", "Qtde", "UN rom.", "Peso (kg)", "Ref. faturamento",
       "Item PQ faturado", "Observação"]
for c, t in enumerate(cab, 1):
    x = wr.cell(4, c, t)
    x.font, x.fill, x.border, x.alignment = copy.copy(hdr.font), copy.copy(hdr.fill), copy.copy(hdr.border), copy.copy(hdr.alignment)
item_ref = {p["ref"]: p["item"] for p in prods}
for k, l in enumerate(linhas):
    r = 5 + k
    for c, v in enumerate([l["item_rom"], l["item_rom_pq"], l["desc"], l["qtd"], l["un"], l["peso"], l["ref"],
                           item_ref[l["ref"]], l.get("obs", "")], 1):
        wr.cell(r, c, v)
    wr.cell(r, 6).number_format = "#,##0.00"
    wr.cell(r, 6).fill = PatternFill("solid", fgColor="FFF2CC"); wr.cell(r, 6).font = Font(color="0000FF")
rt = 5 + len(linhas)
wr.cell(rt, 1, "TOTAL"); wr.cell(rt, 6, f"=SUM(F5:F{rt-1})"); wr.cell(rt, 6).number_format = "#,##0.00"
wr.cell(rt, 1).font = wr.cell(rt, 6).font = Font(bold=True)
for i, t in enumerate(spec.get("rom_notas", []), rt + 2):
    wr.cell(i, 1, t)
for c, w in zip("ABCDEFGHI", (14, 14, 62, 8, 8, 12, 10, 12, 90)):
    wr.column_dimensions[c].width = w

if any(p["un"] != "t" for p in prods):                      # itens da PQ em un/m (tubos e conexões 2.13)
    wb["Produtos Industrializados"]["J5"] = "Preço un. PRT (R$ por UN da PQ, c/ impostos)"
    wr["F4"] = "Peso (kg) ou Qtde (un/m)"
    wr["A2"] = ("Linha do romaneio × item faturado. Item em t: peso do romaneio (Mateus) ÷ 1000, com 4 casas. "
                "Item em un/m: a quantidade do romaneio.")
    wc["A41"] = ("Industrializado: preço de venda = preço unitário da PQ contratual / PRT (já com impostos), na UN da PQ. "
                 "Quantidade: peso em t ou quantidade em un/m (aba Romaneio).")
wb.save(sys.argv[2])
print("gerado", sys.argv[2], "| produtos", len(prods), "| linhas do romaneio", len(linhas),
      "| peso romaneio kg", round(sum(l["peso"] for l in linhas), 2))
