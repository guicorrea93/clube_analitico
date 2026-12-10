"""RC5/CC2: linhas com 'relegat'/'descen' nas páginas RSSSF da coleta x rebaixados do pacote (por página).
Uso: python -I revisao/RC5/CC2/relegated_paginas.py slug [prefixo] -> imprime"""
import csv, html, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
d = f"data/coleta/{slug}/rsssf"
cls = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/classificacao_final.csv", encoding="utf-8", newline="")))
reb = {}
for c in cls:
    if c["situacao"] == "rebaixado":
        reb.setdefault(c["temporada"], []).append(c["clube"])
part = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8", newline="")))
pag_temp = {}
for p in part:
    m = re.match(r"rsssf:([^:]+):", p["fonte_id"])
    if m: pag_temp.setdefault(m.group(1), set()).add(p["temporada"])
def key(f):
    m = re.search(r"(\d+)", f); n = m.group(1) if m else "0"
    n = int(n); n = n if n > 1000 else (1900 + n if n > 20 else 2000 + n)
    return n
for f in sorted(os.listdir(d), key=key):
    b = open(os.path.join(d, f), "rb").read()
    try: t = b.decode("utf-8")
    except UnicodeDecodeError: t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    ls = [l.strip() for l in t.splitlines() if re.search(r"relegat|descend", l, re.I) and not re.search(r"Relegation Play-?off|Relegation Pool|Relegation Group|Relegation Round|relegation playoff", l, re.I)]
    temps = sorted(pag_temp.get(f[:-5], []))
    marcados = {t: reb.get(t, []) for t in temps if reb.get(t)}
    if ls or marcados:
        print(f"## {f}: temporadas {temps}")
        for l in ls: print("   página:", l[:110])
        print("   pacote:", marcados)
