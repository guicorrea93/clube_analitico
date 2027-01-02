"""Mesmo jogador (nome sem acento/apóstrofo/hífen/espaço) com grafias diferentes no mesmo clube e temporada, juntando gols,
cartões e artilheiros de um commit. Uso: gols_x_cartoes.py slug commit"""
import csv, io, subprocess, sys, unicodedata, re
from collections import defaultdict, Counter
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
sys.stdout.reconfigure(encoding="utf-8")
slug, c = sys.argv[1:3]
def ler(a):
    t = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], cwd=RAIZ, capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t))) if t else []
def norm(s):
    s = unicodedata.normalize("NFKD", s); s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]", "", s.lower())
P = {r["id"]: r["temporada"] for r in ler("partidas")}
g = defaultdict(Counter)
for arq in ("gols", "cartoes"):
    for r in ler(arq):
        g[(P.get(r["partida_id"]), r.get("clube", ""), norm(r["jogador"]))][(arq, r["jogador"])] += 1
for r in ler("artilheiros"):
    g[(r["temporada"], r["clube"], norm(r["jogador"]))][("artilheiros", r["jogador"])] += 1
n = 0
for k, v in sorted(g.items(), key=lambda x: str(x[0])):
    nomes = {nm for (_, nm) in v}
    if len(nomes) > 1:
        n += 1
        print(k[0], k[1], dict(v))
print("grupos com mais de uma grafia:", n)
odd = Counter()
for arq in ("gols", "cartoes"):
    for r in ler(arq):
        for ch in r["jogador"]:
            if ch in "`\u2018\u2019\u02bb\u02bc":
                odd[(arq, ch, r["jogador"])] += 1
print("nomes com ` ‘ ’ ʻ ʼ:", len(odd))
for k, v in list(odd.items())[:30]:
    print("  ", k, v)
