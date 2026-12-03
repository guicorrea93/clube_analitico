"""Resumo do datas_rsssf: por edição, quantos jogos têm data do banco a mais de 3 dias da data escrita na página da RSSSF.
Uso: python -I revisao/SAA/datas_rsssf_resumo.py <slug>"""
import sys, runpy, io, contextlib, re, datetime
slug = sys.argv[1]
sys.argv = ["x", slug]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("revisao/SAA/datas_rsssf.py")
import sqlite3
from collections import Counter, defaultdict
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
r = defaultdict(Counter); ex = defaultdict(list)
for temp, data, fid, m, v, gm, gv, fase in c.execute(g["q"], (slug,)):
    pag, n = fid.split(":")[1], int(re.match(r"\d+", fid.split(":")[2]).group())
    d = g["data_antes"](pag, n)
    if d is None or not data: continue
    a = datetime.date(int(data[:4]), int(data[5:7]), int(data[8:10]))
    best = min(abs((datetime.date(a.year + k, d[0], min(d[1], 28 if d[0] == 2 else d[1])) - a).days) for k in (-1, 0, 1))
    if best > 3:
        r[temp]["> 3 dias"] += 1; ex[temp].append(f"{fase}: {nome[m]} {gm}-{gv} {nome[v]} banco={data} página={d[0]:02d}-{d[1]:02d} ({fid})")
    else: r[temp]["ok"] += 1
for t in r:
    if r[t]["> 3 dias"]:
        print(t, dict(r[t])); [print("   ", x) for x in ex[t][:3]]
