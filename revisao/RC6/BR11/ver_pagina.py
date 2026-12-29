"""Mostra trechos da página RSSSF (texto puro) de um estadual: python ver_pagina.py <uf> <arquivo> <regex> [contexto]"""
import html, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
uf, arq, padrao = sys.argv[1], sys.argv[2], sys.argv[3]
ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 3
p = Path(f"data/coleta/bra-{uf}-1/rsssfbrasil") / arq
b = p.read_bytes()
try: t = b.decode("utf-8")
except UnicodeDecodeError: t = b.decode("latin-1")
t = re.sub(r"(?i)<br\b[^>]*>", "\n", t); t = re.sub(r"(?i)</t[dh]>", "  ", t); t = re.sub(r"(?i)</tr>", "\n", t)
t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").expandtabs(8)
ls = t.split("\n")
vistos = set()
for i, l in enumerate(ls):
    if re.search(padrao, l, re.I):
        for j in range(max(0, i - ctx), min(len(ls), i + ctx + 1)):
            if j not in vistos:
                print(f"{j:5d}: {ls[j]}"); vistos.add(j)
        print("-----")
