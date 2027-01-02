"""Mostra as linhas de uma página da RSSSF pelo índice do leitor comum: python -I revisao/RC6/CC21/linha.py <slug> <pag> <i> [antes] [depois]"""
import sys
sys.path.insert(0, "coleta/comum-concacaf")
from pathlib import Path
from rsssf_concacaf import texto
s, pag, i = sys.argv[1], sys.argv[2], int(sys.argv[3])
a = int(sys.argv[4]) if len(sys.argv) > 4 else 6
d = int(sys.argv[5]) if len(sys.argv) > 5 else 3
ls = texto(Path(f"data/coleta/{s}/rsssf/{pag}.html"))
for k in range(max(0, i - a), min(len(ls), i + d + 1)):
    print(f"{k:5d}{'>' if k == i else ' '} {ls[k]}")
