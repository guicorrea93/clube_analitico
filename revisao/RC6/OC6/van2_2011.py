# RC6/OC6: VAN2-002 e VAN2-004. Os 56 jogos de 2011/12 (fecham com a tabela da RSSSF?) e os jogos Tupuji Imere x ABM
# Galaxy de 2018/19 no pacote e no ogol. Só leitura.
import sys, collections, json, glob
sys.path.insert(0, "revisao/RC6/OC6"); sys.stdout.reconfigure(encoding="utf-8")
from lib import ler, fmt
P = [p for p in ler("van-2") if p["temporada"] == "2011/12"]
T = collections.defaultdict(lambda: [0]*7)
for p in P:
    if p["resultado_especial"]: print("esp", fmt(p)); continue
    a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
    for c, gp, gc in ((p["mandante"], a, b), (p["visitante"], b, a)):
        t = T[c]; t[0] += 1; t[4] += gp; t[5] += gc
        if gp > gc: t[1] += 1; t[6] += 3
        elif gp == gc: t[2] += 1; t[6] += 1
        else: t[3] += 1
print("jogos", len(P), "datas", min(p["data"] for p in P), max(p["data"] for p in P), "sem data", sum(not p["data"] for p in P))
print("fontes", collections.Counter(p["fonte"] for p in P), "obs", collections.Counter(p["observacao"][:60] for p in P))
for c in ler("van-2", "classificacao_final"):
    if c["temporada"] != "2011/12": continue
    pub = [int(c[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")]
    print(c["posicao"], c["clube"], "tabela", pub, "jogos", T[c["clube"]], "OK" if pub == T[c["clube"]] else "DIFERE", c["observacao"][:100])
print("clubes nos jogos fora da tabela:", set(T) - {c["clube"] for c in ler("van-2", "classificacao_final") if c["temporada"] == "2011/12"})
for p in P:
    if "Spirit" in p["mandante"] and "Teouma" in p["visitante"]: print("Spirit x Teouma:", fmt(p))
# repetidos / clube 2x no dia
d = collections.Counter((p["data"], c) for p in P for c in (p["mandante"], p["visitante"]))
print("clube 2x no mesmo dia:", [k for k, v in d.items() if v > 1])
print("--- 2018/19 Tupuji x Galaxy (pacote)")
for p in ler("van-2"):
    if p["temporada"] == "2018/19" and "Tupuji" in p["mandante"] + p["visitante"] and "Galaxy" in p["mandante"] + p["visitante"]: print(" ", fmt(p))
for f in glob.glob("revisao/VAN2/ogol_*.csv"):
    for l in open(f, encoding="utf-8"):
        if "Tupuji" in l and "Galaxy" in l and ("2019" in l or "2018" in l): print("  ogol", f, l.strip())
