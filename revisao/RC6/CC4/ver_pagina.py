"""RC6 / CC4: mostra linhas de uma página da RSSSF como o leitor da liga a vê (ler_rsssf.linhas, só leitura).
Uso: python revisao/RC6/CC4/ver_pagina.py <slug> <pagina> <ini> <fim>     (linhas 1-based, como no fonte_id)
     python revisao/RC6/CC4/ver_pagina.py <slug> <pagina> grep <regex>"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
slug, pag = sys.argv[1], sys.argv[2]
sys.path[:0] = [os.path.abspath(f"coleta/{slug}"), os.path.abspath("coleta/comum-concacaf")]
import ler_rsssf  # noqa: E402

ls = ler_rsssf.linhas(pag)
if sys.argv[3] == "grep":
    rx = re.compile(sys.argv[4], re.I)
    for i, l in enumerate(ls):
        if rx.search(l):
            print(f"{i + 1}: {l}")
else:
    a, b = int(sys.argv[3]), int(sys.argv[4])
    for i in range(max(a - 1, 0), min(b, len(ls))):
        print(f"{i + 1}: {ls[i]}")
