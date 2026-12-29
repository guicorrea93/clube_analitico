"""BR17: imprime a tabela geral da página (Final standings / Overall table / Classificação final) das edições pedidas.
Uso: python -I revisao/RC6/BR17/geral_pagina.py <uf> <ano> [<ano>...]"""
import re, sys, html
sys.stdout.reconfigure(encoding="utf-8")
uf = sys.argv[1]
for ano in sys.argv[2:]:
    try:
        t = open(f"data/coleta/bra-{uf}-1/rsssfbrasil/{uf}{ano}.htm", encoding="latin-1").read()
    except FileNotFoundError:
        print("==", uf, ano, "sem página"); continue
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    achou = False
    for m in re.finditer(r"(Final standings|Overall [Tt]able|Overall standings|Classifica[^\n]{0,20}(geral|final)|Standings with known data|Final [Tt]able|Aggregate [Tt]able)", t):
        achou = True
        print("==", uf, ano, m.group(0)); print("\n".join(t[m.end():m.end() + 900].splitlines()[:9]))
    if not achou:
        print("==", uf, ano, "sem tabela geral")
