"""Despeja uma aba como TSV (valores). Uso: tsv.py arq.xlsx aba > saida.tsv"""
import sys, openpyxl
sys.stdout.reconfigure(encoding="utf-8")
wb = openpyxl.load_workbook(sys.argv[1], data_only=True, read_only=True)
for i, r in enumerate(wb[sys.argv[2]].iter_rows(values_only=True), 1):
    if any(v is not None for v in r):
        print(i, *["" if v is None else str(v).replace("\n", " ").replace("\t", " ") for v in r], sep="\t")
