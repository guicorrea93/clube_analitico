"""Mostra linhas de uma página da RSSSF em cache, sem tags. Uso: python -I ver.py <arquivo> <ini> <fim>"""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], encoding="latin-1").read()
L = html.unescape(re.sub(r"<[^>]+>", "", t)).split("\n")
for i in range(int(sys.argv[2]) - 1, min(int(sys.argv[3]), len(L))):
    print(i + 1, L[i])
