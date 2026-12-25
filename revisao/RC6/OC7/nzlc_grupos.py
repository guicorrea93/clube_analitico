# RC6 / OC7: grupos da nzl-copa (RC5-166, NZLC-017): 80eeaa61 (1ª revisão) x c8258267a (24/12) x atual, por fase e
# os jogos cujo grupo mudou para um valor diferente do de 80eeaa61. Só leitura. python -I revisao/RC6/OC7/nzlc_grupos.py
import sys
from collections import Counter
sys.path.insert(0, "revisao/RC6/OC6")
from lib import ler
rev = {"80eeaa61": ler("nzl-copa", rev="80eeaa61"), "c8258267a": ler("nzl-copa", rev="c8258267a"), "atual": ler("nzl-copa")}
k = lambda p: (p["temporada"], p["fonte_id"].split("|")[0])
L = []
for nome, ps in rev.items():
    c = Counter(p["fase"] for p in ps if p["grupo"])
    L.append(f"{nome}: com grupo {sum(c.values())}; por fase {dict(sorted(c.items()))}")
base = {k(p): p for p in rev["80eeaa61"]}
ant = {k(p): p for p in rev["c8258267a"]}
dif = Counter()
for p in rev["atual"]:
    b = base.get(k(p))
    if not b:
        continue
    if p["grupo"] != b["grupo"]:
        tipo = ("perdeu" if not p["grupo"] else "ganhou" if not b["grupo"] else "trocou") + " (" + p["fase"] + ")"
        dif[(p["temporada"][:3] + "0s", tipo)] += 1
        if tipo.startswith(("ganhou", "trocou")) or p["fase"] not in ("Quartas de final", "4ª fase", "3ª fase", "5ª fase"):
            L.append(f"  {p['id']} {p['fase']}: {b['grupo']!r} (80eeaa61) -> {ant.get(k(p), {}).get('grupo')!r} (24/12) -> {p['grupo']!r} | {p['mandante']} x {p['visitante']}")
L.append("resumo das diferenças contra 80eeaa61: " + str(sorted(dif.items())))
open("revisao/RC6/OC7/nzlc_grupos_saida.txt", "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L[:3])); print(L[-1]); print(len(L) - 4, "linhas de jogos")
