"""BR25: ES 1976 e 1977 (caso da D-247): pontos por jogo, saldo por jogo e gols pró por jogo na Segunda fase (grupos de
tamanhos diferentes) contra a ordem do f0a64d701. Saída na tela."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
def show(c):
    r = subprocess.run(["git", "show", f"f0a64d701:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
ps = show("data/coleta/bra-es-1/pacote/partidas.csv")
cf = show("data/coleta/bra-es-1/pacote/classificacao_final.csv")
for ano in ("1976", "1977"):
    st = defaultdict(lambda: [0, 0, 0, 0, ""])
    for p in ps:
        if p["temporada"] != ano or p["fase"] != "Segunda fase" or not p["gols_mandante"]: continue
        a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
        for c, x, y in ((p["mandante"], a, b), (p["visitante"], b, a)):
            s = st[c]; s[0] += 1; s[1] += 2 if x > y else (1 if x == y else 0); s[2] += x - y; s[3] += x; s[4] = p["grupo"]
    print("##", ano)
    for l in sorted((l for l in cf if l["temporada"] == ano), key=lambda l: int(l["posicao"])):
        s = st.get(l["clube"])
        if s: print(f"  {l['posicao']:>2} {l['clube']:<32} {s[4]:<20} {s[0]} J {s[1]} p  p/j {s[1]/s[0]:.3f}  saldo/j {s[2]/s[0]:+.3f}  gp/j {s[3]/s[0]:.3f} | campanha {l['pontos']} p")
