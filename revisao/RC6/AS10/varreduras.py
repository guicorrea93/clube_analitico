# AS10 (29/12): varreduras simples no pacote chn-1 do commit. Uso: python -I varreduras.py <dir_pacote>
import csv, sys, collections, re
sys.stdout.reconfigure(encoding="utf-8")
D = sys.argv[1]
P = list(csv.DictReader(open(f"{D}/partidas.csv", encoding="utf-8", newline="")))
E = list(csv.DictReader(open(f"{D}/edicoes.csv", encoding="utf-8", newline="")))
C = list(csv.DictReader(open(f"{D}/classificacao_final.csv", encoding="utf-8", newline="")))
print("contra ele mesmo:", [p["id"] for p in P if p["mandante"] == p["visitante"]])
k = collections.Counter((p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"]))) for p in P if p["data"])
print("repetido mesmo dia:", [x for x, n in k.items() if n > 1][:10])
k2 = collections.Counter((p["data"], c) for p in P if p["data"] for c in (p["mandante"], p["visitante"]))
print("2 jogos no mesmo dia:", [x for x, n in k2.items() if n > 1][:10])
print("vice sem campeão:", [e["temporada"] for e in E if e["vice"] and not e["campeao"]])
fora = []
for p in P:
    if p["data"]:
        e = next(x for x in E if x["temporada"] == p["temporada"])
        a = int(p["data"][:4])
        if not (int(e["ano_inicio"]) <= a <= int(e["ano_fim"])): fora.append((p["id"], p["data"]))
print("data fora da temporada:", fora[:10])
nomes = {p["mandante"] for p in P} | {p["visitante"] for p in P} | {c["clube"] for c in C}
print("nome só dígitos / quebrado:", [n for n in nomes if re.fullmatch(r"\d+", n) or "\ufffd" in n or "Ã" in n])
print("ano 0000:", [p["id"] for p in P if p["data"].startswith("0000")])
clubes = {r[list(r)[0]] for r in csv.DictReader(open(f"{D}/clubes.csv", encoding="utf-8", newline=""))}
print("clube sem cadastro:", sorted(nomes - clubes))
# pódio da edição x classificação
for e in E:
    t = e["temporada"]; cl = {c["posicao"]: c["clube"] for c in C if c["temporada"] == t}
    if cl and (cl.get("1") != e["campeao"] or (e["vice"] and cl.get("2") != e["vice"])):
        print("pódio x classificação:", t, e["campeao"], e["vice"], cl.get("1"), cl.get("2"))
# clube 2x na mesma classificação
for t in {c["temporada"] for c in C}:
    n = collections.Counter(c["clube"] for c in C if c["temporada"] == t)
    if any(v > 1 for v in n.values()): print("clube 2x na classificação:", t, [x for x, v in n.items() if v > 1])
