# -*- coding: utf-8 -*-
"""RC6/AS28 (D-319): (1) rebaixados que jogam a edição seguinte; (2) linhas sem a marca com nota de ampliação,
revogação, readmissão, desistência ou "ficou"; (3) linhas com "D-18" ou "D-319" na nota. Só leitura (git show).
Uso: python revisao/RC6/AS28/readmitidos.py <slug> <commit>"""
import csv, io, re, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug, c = sys.argv[1:3]
def ler(a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
ed = [e["temporada"] for e in ler("edicoes")]
cl = ler("classificacao_final")
por = defaultdict(set)
for r in cl:
    por[r["temporada"]].add(r["clube"])
print("==", slug, c)
for r in cl:
    i = ed.index(r["temporada"])
    seg = ed[i + 1] if i + 1 < len(ed) else None
    joga = seg and r["clube"] in por[seg]
    o = r["observacao"]
    if "rebaix" in r["situacao"] and joga:
        print(f"  (1) {r['temporada']} {r['posicao']} {r['clube']} rebaixado e joga {seg} | {o[:230]}")
    elif "rebaix" not in r["situacao"] and re.search(r"(?i)amplia|revog|readmit|anula|D-319|D-18|ficou na 1|mantid|salvo|perman", o):
        print(f"  (2) {r['temporada']} {r['posicao']} {r['clube']} sem a marca{' (joga '+seg+')' if joga else ''} | {o[:230]}")
