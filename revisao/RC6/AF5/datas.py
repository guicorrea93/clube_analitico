"""Datas: D-228 ("data entre") e jogos que perderam/trocaram a data desde a 1ª revisão."""
import sys, re, collections
from pac import ler, BASE
slug = sys.argv[1]
p0 = ler(slug, "partidas", BASE[slug]); p1 = ler(slug, "partidas")
def k(p): return (p["temporada"], p["fase"], frozenset((p["mandante"], p["visitante"])), p["gols_mandante"]+":"+p["gols_visitante"] if False else 0)
m0 = collections.defaultdict(list)
for p in p0: m0[k(p)].append(p)
cat = collections.Counter(); ex = collections.defaultdict(list)
entre = [p for p in p1 if "data entre" in p["observacao"]]
print("D-228: jogos com 'data entre':", len(entre), "sem data:", sum(1 for p in entre if not p["data"]), "com data:", sum(1 for p in entre if p["data"]))
for p in entre:
    if p["data"]:
        print("   com data:", p["temporada"], p["data"], p["mandante"], p["visitante"], "|", p["fonte"], "|", p["observacao"][:200])
for p in p1:
    l = m0.get(k(p))
    if not l: continue
    q = l.pop(0)
    if q["data"] == p["data"]: continue
    o = p["observacao"]
    if not p["data"]:
        c = "D-228 data entre" if "data entre" in o else "played later/later" if re.search(r"later|mais tarde|depois", o, re.I) else "dois dias (or)" if " or " in o or " ou " in o else "outro"
    else:
        c = "trocou"
    cat[(p["temporada"], c)] += 1
    ex[(p["temporada"], c)].append(f"{q['data']}->{p['data'] or '(sem)'} {p['mandante']} x {p['visitante']} r{p['rodada']} | {o[:150]}")
tot = collections.Counter()
for (t, c), n in sorted(cat.items()):
    tot[c] += n
    print(f"{t:8} {c:22} {n}")
    for e in ex[(t, c)][:3 if c.startswith("D-228") else 12]: print("      ", e)
print("TOTAL", dict(tot))
