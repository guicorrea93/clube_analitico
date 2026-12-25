"""Mostra as linhas da página da RSSSF (data/coleta/<slug>/rsssf/<pag>.html) ao redor de uma linha.
Uso: python -I revisao/RC6/CC14/linha.py <slug> <pag> <linha> [antes] [depois]"""
import sys, glob, os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
slug, pag, ln = sys.argv[1], sys.argv[2], int(sys.argv[3])
a = int(sys.argv[4]) if len(sys.argv) > 4 else 6
d = int(sys.argv[5]) if len(sys.argv) > 5 else 3
cands = glob.glob(f"data/coleta/{slug}/rsssf/{pag}.htm*") + glob.glob(f"data/coleta/{slug}/**/{pag}.htm*", recursive=True)
f = cands[0]
L = open(f, encoding="utf-8", errors="replace").read().split("\n")
for i in range(max(1, ln - a), min(len(L), ln + d) + 1):
    print(f"{i:5d}{'>' if i == ln else ' '} {L[i-1]}")
