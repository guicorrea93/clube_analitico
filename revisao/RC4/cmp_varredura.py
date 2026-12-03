"""Compara a varredura e as datas repetidas de hoje (db/futebol.db) com as de 22/11 (cópia do banco em SCRATCH/RC/futebol.db).
Uso: python -I revisao/RC4/cmp_varredura.py <pasta com varredura_2211.txt, varredura_atual.txt, datas_2211.txt, datas_atual.txt>"""
import sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = sys.argv[1]
def ler(n, k=4):
    return [tuple(l.rstrip("\r\n").split("\t", k - 1)) for l in open(f"{P}/{n}", encoding="utf-8") if l.count("\t") >= k - 1]
v, a = ler("varredura_2211.txt"), ler("varredura_atual.txt")
cv, ca = Counter((x[0], x[2]) for x in v), Counter((x[0], x[2]) for x in a)
print("== Varredura: contagem por competição e tipo (22/11 -> hoje)")
for k in sorted(set(cv) | set(ca)):
    if cv[k] != ca[k]: print(f"   {k[0]:20} {k[1]:35} {cv[k]:4} -> {ca[k]:4}{'   PIOROU' if ca[k] > cv[k] else ''}")
sv = {(x[0], x[1], x[2]) for x in v}
print("\n== Linhas novas (competição, edição e tipo que não apareciam em 22/11)")
for x in a:
    if (x[0], x[1], x[2]) not in sv: print("   +", " | ".join(x)[:260])
d0, d1 = ler("datas_2211.txt"), ler("datas_atual.txt")
m0 = {(x[0], x[1]): int(x[2]) for x in d0}; m1 = {(x[0], x[1]): (int(x[2]), x[3]) for x in d1}
print("\n== Datas repetidas (clube com 2 jogos no mesmo dia): por competição, jogos envolvidos 22/11 -> hoje")
t0, t1 = Counter(), Counter()
for (s, e), n in m0.items(): t0[s] += n
for (s, e), (n, _) in m1.items(): t1[s] += n
for s in sorted(set(t0) | set(t1)): print(f"   {s:20} {t0[s]:5} -> {t1[s]:5}{'   PIOROU' if t1[s] > t0[s] else ''}")
print("\n== Edições que pioraram ou apareceram nas datas repetidas")
for k, (n, ex) in sorted(m1.items()):
    if n > m0.get(k, 0): print(f"   {k[0]} {k[1]}: {m0.get(k, 0)} -> {n} ({ex})")
