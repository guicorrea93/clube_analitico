"""Acha na página da RSSSF as linhas com as duas palavras (mandante e visitante) e mostra o contexto.
Uso: python -I revisao/RC6/CC16/achar.py <slug> <pag> <palavra1> <palavra2> [antes] [depois]"""
import sys, glob, re
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
slug, pag, p1, p2 = sys.argv[1:5]
a = int(sys.argv[5]) if len(sys.argv) > 5 else 6
d = int(sys.argv[6]) if len(sys.argv) > 6 else 2
f = (glob.glob(f"data/coleta/{slug}/rsssf/{pag}.htm*") + glob.glob(f"data/coleta/{slug}/**/{pag}.htm*", recursive=True))[0]
raw = open(f, "rb").read()
try:
    txt = raw.decode("utf-8")
except UnicodeDecodeError:
    txt = raw.decode("latin-1")
L = txt.split("\n")
for i, l in enumerate(L):
    if re.search(p1, l, re.I) and re.search(p2, l, re.I):
        print("-----")
        for k in range(max(0, i - a), min(len(L), i + d + 1)):
            print(f"{k+1:5d}{'>' if k == i else ' '} {L[k]}")
