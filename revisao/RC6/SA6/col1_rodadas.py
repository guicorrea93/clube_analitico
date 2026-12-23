"""RC6/SA6: col-1, datas e rodadas que mudaram entre 8c2778dd e o pacote atual (CO-020), por edição.
Jogos casados por temporada + fase + mandante + visitante + nº da ocorrência. Uso: python -I revisao/RC6/SA6/col1_rodadas.py"""
import csv, io, subprocess
from collections import Counter, defaultdict
def ler(txt):
    return list(csv.DictReader(io.StringIO(txt)))
ref = ler(subprocess.run(["git", "show", "8c2778dd:data/coleta/col-1/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8"))
atu = ler(open("data/coleta/col-1/pacote/partidas.csv", encoding="utf-8").read())
def chave(ps):
    o, m = Counter(), {}
    for p in ps:
        k = (p["temporada"], p["fase"], p["mandante"], p["visitante"]); o[k] += 1; m[k + (o[k],)] = p
    return m
r, a = chave(ref), chave(atu)
dn, rn, dm, rm = Counter(), Counter(), Counter(), Counter()
for k in set(a):
    v = a[k]; u = r.get(k)
    if u is None:
        if v["data"]: dn[k[0]] += 1
        if v["rodada"]: rn[k[0]] += 1
        continue
    if v["data"] != u["data"]:
        (dn if not u["data"] else dm)[k[0]] += 1
    if v["rodada"] != u["rodada"]:
        (rn if not u["rodada"] else rm)[k[0]] += 1
print("datas novas:", sum(dn.values()), dict(sorted(dn.items())))
print("datas trocadas (havia outra):", sum(dm.values()), dict(sorted(dm.items())))
print("rodadas novas:", sum(rn.values()), dict(sorted(rn.items())))
print("rodadas trocadas:", sum(rm.values()), dict(sorted(rm.items())))
