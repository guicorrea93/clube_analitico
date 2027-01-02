# -*- coding: utf-8 -*-
"""RC6/AS28: grafias do mesmo jogador (D-313) no gols.csv do commit.
(1) no mesmo clube e temporada: nomes que só diferem em apóstrofo, hífen, espaço, ponto, maiúscula ou acento;
(2) entre temporadas seguidas no mesmo clube: as mesmas variantes em temporadas vizinhas (t e a seguinte da lista de edições).
Uso: python revisao/RC6/AS28/grafias.py <slug> <commit>  (só leitura, git show)"""
import csv, io, re, subprocess, sys, unicodedata
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug, c = sys.argv[1:3]


def ler(a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


def norm(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", n)


ts = [e["temporada"] for e in ler("edicoes")]
tp = {p["id"]: p["temporada"] for p in ler("partidas")}
g = defaultdict(Counter)
for x in ler("gols"):
    if x["jogador"]:
        g[(tp.get(x["partida_id"]), x["clube"], norm(x["jogador"]))][x["jogador"]] += 1
n1 = [(k, dict(v)) for k, v in g.items() if len(v) > 1]
print(f"== {slug} {c}: (1) grupos no mesmo clube e temporada: {len(n1)}")
for k, v in sorted(n1, key=lambda z: str(z[0]))[:30]:
    print("  ", k[0], "|", k[1], "|", v)
# (2) entre temporadas seguidas
idx = {t: i for i, t in enumerate(ts)}
por = defaultdict(dict)  # (clube, norm) -> {temporada: set(grafias)}
for (t, clube, k), v in g.items():
    por[(clube, k)][t] = set(v)
n2 = []
for (clube, k), d in por.items():
    tt = sorted(d, key=lambda t: idx.get(t, 999))
    for a, b in zip(tt, tt[1:]):
        if idx.get(b, -9) - idx.get(a, -99) == 1 and d[a] != d[b]:
            n2.append((clube, a, sorted(d[a]), b, sorted(d[b])))
print(f"   (2) grafias diferentes do mesmo nome em temporadas seguidas no mesmo clube: {len(n2)}")
for x in sorted(n2)[:30]:
    print("  ", x)
