"""OC10: diferença dos gols da FTF por jogo (base x novo) e dos campos de partida, com a página da FTF do jogo.
Uso: python -I oc10_gols_diff.py <dir_base> <dir_novo>"""
import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
B, N = Path(sys.argv[1]), Path(sys.argv[2])


def ler(d, s, f):
    return list(csv.DictReader(open(d / s / f, encoding="utf-8")))


def ftf(p):
    return [x.rsplit(":", 1)[-1] for x in re.findall(r"ftf:([^|]+)", p["fonte_id"])]


for s in ["tah-1", "tah-2", "tah-copa"]:
    print("=" * 20, s)
    pa = {p["id"]: p for p in ler(B, s, "partidas.csv")}
    pn = {p["id"]: p for p in ler(N, s, "partidas.csv")}
    ga, gn = defaultdict(list), defaultdict(list)
    for g in ler(B, s, "gols.csv"):
        if g["fonte"] == "FTF":
            ga[g["partida_id"]].append(g)
    for g in ler(N, s, "gols.csv"):
        if g["fonte"] == "FTF":
            gn[g["partida_id"]].append(g)
    cnt = Counter()
    nomes = Counter()
    for i in sorted(set(ga) | set(gn)):
        a, b = ga.get(i, []), gn.get(i, [])
        p, q = pa[i], pn[i]
        ka = Counter((x["clube"], x["minuto"], x["tipo"]) for x in a)
        kb = Counter((x["clube"], x["minuto"], x["tipo"]) for x in b)
        if not a:
            cnt["novo com autores"] += 1
            cnt["gols novos"] += len(b)
            print("  + ", i, q["data"], q["mandante"], q["gols_mandante"], q["gols_visitante"], q["visitante"], ftf(q), len(b))
        elif not b:
            cnt["perdeu autores"] += 1
            cnt["gols perdidos"] += len(a)
            print("  - ", i, q["data"], q["mandante"], q["gols_mandante"], q["gols_visitante"], q["visitante"], "base", ftf(p), "novo", ftf(q), len(a))
        elif ka != kb:
            # pode ser só mando trocado (clube igual) -> mesma chave; se mudou é outro motivo
            cnt["mudou clube/minuto/tipo"] += 1
            print("  ~ ", i, q["data"], q["mandante"], q["gols_mandante"], q["gols_visitante"], q["visitante"], ftf(q),
                  "sai", sorted((ka - kb).elements()), "entra", sorted((kb - ka).elements()))
        else:
            na = Counter(x["jogador"] for x in a)
            nb = Counter(x["jogador"] for x in b)
            if na != nb:
                cnt["só nome mudou"] += 1
                for x, y in zip(sorted(a, key=lambda g: (g["clube"], int(g["minuto"]), g["jogador"])),
                                sorted(b, key=lambda g: (g["clube"], int(g["minuto"]), g["jogador"]))):
                    if x["jogador"] != y["jogador"]:
                        nomes[(x["jogador"], y["jogador"])] += 1
    print(dict(cnt))
    print("trocas de nome (base -> novo):", len(nomes), "pares,", sum(nomes.values()), "gols")
    for (x, y), n in sorted(nomes.items(), key=lambda kv: -kv[1]):
        print("    ", repr(x), "->", repr(y), n)
