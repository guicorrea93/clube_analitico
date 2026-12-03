"""Revisão SAB: placares do pacote contra as linhas "A  x-y  B" de um trecho de página da RSSSF (amostra independente).
Uso: python -I revisao/SAB/amostra_rsssf.py <slug> <temporada> <arquivo .html da RSSSF> <linha inicial> [linha final]"""
import csv, difflib, html, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
slug, temp, arq, l0 = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
l1 = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9
t = open(arq, encoding="latin-1").read()
t = html.unescape(re.sub(r"<[^>]+>", "", t))
L = t.split("\n")[l0:l1]
norm = lambda s: " ".join(re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()))
pac = [r for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")) if r["temporada"] == temp]
clubes = {r["clube"]: r for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/clubes.csv", encoding="utf-8"))}
alias = {}
for c in {r["mandante"] for r in pac} | {r["visitante"] for r in pac}:
    alias[norm(c)] = c
    for x in clubes[c]["nomes_fonte"].split("|"):
        p = x.split(":")
        if len(p) >= 2: alias.setdefault(norm(p[1]), c)
def acha(n):
    k = norm(n)
    if k in alias: return alias[k]
    b = difflib.get_close_matches(k, list(alias), n=1, cutoff=0.6)
    return alias[b[0]] if b else None
ok = dif = sem = 0; out = []
for l in L:
    m = re.match(r"^\s*([A-Za-zÀ-ÿ .'()&-]+?)\s{2,}(\d+)\s*-\s*(\d+)\s{1,}([A-Za-zÀ-ÿ .'()&-]+?)(\s{2,}.*)?$", l)
    if not m: continue
    a, b = acha(m.group(1)), acha(m.group(4))
    gm, gv = m.group(2), m.group(3)
    if not a or not b: sem += 1; continue
    c = [r for r in pac if r["mandante"] == a and r["visitante"] == b]
    if not c: sem += 1; out.append(f"  SEM JOGO: {a} {gm}-{gv} {b}"); continue
    if any((r["gols_mandante"], r["gols_visitante"]) == (gm, gv) for r in c): ok += 1
    else: dif += 1; out.append(f"  PLACAR: {a} x {b}: rsssf {gm}-{gv} | pacote " + "; ".join(f"{r['data']} {r['gols_mandante']}-{r['gols_visitante']}" for r in c))
print(f"{slug} {temp}: {ok+dif+sem} jogos na página; iguais {ok}; placar diferente {dif}; sem par {sem}")
print("\n".join(out[:25]))
