# -*- coding: utf-8 -*-
"""RC6/AS8: compara a data, o placar e o mando de uma temporada do pacote com o calendário do transfermarkt
(gesamtspielplan, HTML guardado). Uso: python -I tm_calendario.py <slug> <commit> <temporada> <html>. Só leitura."""
import csv, html, io, re, subprocess, sys, unicodedata
from collections import Counter

slug, commit, temp, arq = sys.argv[1:5]
r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
P = [p for p in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))) if p["temporada"] == temp]
s = open(arq, encoding="utf-8", errors="replace").read()

jogos = []; data = ""
for tr in re.findall(r"<tr>(.*?)</tr>", s, re.S):
    m = re.search(r"datum/(\d{4}-\d{2}-\d{2})", tr)
    if m: data = m.group(1)
    t = re.findall(r'hauptlink">(?:<span class="tabellenplatz">[^<]*</span>(?:&nbsp;)*)?<a title="([^"]+)"', tr)
    res = re.search(r'spielbericht/\d+">(\d+):(\d+)<', tr)
    if len(t) >= 2 and res:
        jogos.append((data, html.unescape(t[0]), html.unescape(t[1]), int(res.group(1)), int(res.group(2))))


def tk(x):
    x = unicodedata.normalize("NFKD", x); x = "".join(c for c in x if not unicodedata.combining(c)).lower()
    return set(w for w in re.split(r"[^a-z0-9]+", x) if len(w) >= 3 and w not in ("fc", "united", "city", "darul"))


clubes = sorted({p["mandante"] for p in P} | {p["visitante"] for p in P})
mapa = {}
apel = {"lionsxii": "Lions XII", "harimau": "Harimau Muda A", "johor": "Johor Darul Ta'zim", "pahang": "Sri Pahang",
        "kuala": "Kuala Lumpur City", "kedah": "Kedah Darul Aman", "tentera": "T-Team", "team": "T-Team"}
for n in {j[1] for j in jogos} | {j[2] for j in jogos}:
    cand = sorted(clubes, key=lambda c: -len(tk(c) & tk(n)))
    if cand and tk(cand[0]) & tk(n):
        mapa[n] = cand[0]
    else:
        for k, v in apel.items():
            if k in n.lower(): mapa[n] = v
print("mapa:", mapa)
pk = {}
for p in P:
    pk.setdefault(frozenset((p["mandante"], p["visitante"])), []).append(p)
c = Counter(); difs = []
for d, m, v, gm, gv in jogos:
    M, V = mapa.get(m), mapa.get(v)
    if not M or not V:
        c["sem mapa"] += 1; continue
    cand = pk.get(frozenset((M, V)), [])
    # o jogo do par com o mesmo mando; se não houver, o de mesma data
    p = next((q for q in cand if q["mandante"] == M), None)
    if not p:
        c["sem par no pacote"] += 1; difs.append(("sem par", d, M, gm, gv, V)); continue
    c["casados"] += 1
    if p["data"] == d: c["data igual"] += 1
    elif not p["data"]: c["pacote sem data"] += 1
    else:
        c["data diferente"] += 1; difs.append(("data", p["id"], p["data"], "tm", d, M, V))
    if (int(p["gols_mandante"]), int(p["gols_visitante"])) == (gm, gv): c["placar igual"] += 1
    else:
        c["placar diferente"] += 1; difs.append(("placar", p["id"], p["data"], M, p["gols_mandante"], p["gols_visitante"], V, "tm", gm, gv))
print(f"{temp}: {len(jogos)} jogos no transfermarkt, {len(P)} no pacote;", dict(c))
for x in difs[:40]: print("  ", x)
