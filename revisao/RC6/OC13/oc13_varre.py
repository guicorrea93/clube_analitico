# RC6/OC13: varreduras simples nas 11 (base x 7eba611be): clube com 2 jogos no mesmo dia, clube contra ele mesmo, jogo
# repetido (mesmo dia, mesmos clubes), data fora da temporada (ano fora de ano_ini..ano_fim+1). Só leitura.
import csv, io, subprocess
from collections import Counter
BASES = {"nzl-1":"7d95b2cfd","nzl-2":"7d95b2cfd","fij-1":"7d95b2cfd","tah-1":"7d95b2cfd","ncl-2":"7d95b2cfd",
         "ncl-copa":"7d95b2cfd","van-2":"7d95b2cfd","fij-copa":"16520fc98","cok-1":"16520fc98","sam-1":"16520fc98","fij-2":"fcad2ea49"}
def ler(s, rev):
    t = subprocess.run(["git","show",f"{rev}:data/coleta/{s}/pacote/partidas.csv"],capture_output=True).stdout.decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(t)))
def varre(P):
    c = Counter(); r = Counter(); auto = []; fora = []
    for p in P:
        if p["mandante"] == p["visitante"]: auto.append(p["id"])
        if p["data"]:
            c[(p["data"], p["mandante"])] += 1; c[(p["data"], p["visitante"])] += 1
            r[(p["data"], frozenset((p["mandante"], p["visitante"])))] += 1
            a = [int(x) for x in p["temporada"].replace("/", "-").split("-") if x.isdigit()]
            a0 = a[0]; a1 = a0 + 1 if len(a) > 1 else a0
            if not (a0 <= int(p["data"][:4]) <= a1): fora.append(p["id"])
    return {k for k, v in c.items() if v > 1}, {k for k, v in r.items() if v > 1}, set(auto), set(fora)
for s, b in BASES.items():
    A, B = varre(ler(s, b)), varre(ler(s, "7eba611be"))
    print(s, "| 2 jogos/dia", len(A[0]), "->", len(B[0]), sorted(B[0] - A[0]), "| repetido", len(A[1]), "->", len(B[1]), [tuple(sorted(x[1]))+(x[0],) for x in B[1]-A[1]],
          "| auto", len(B[2]), "| fora", len(A[3]), "->", len(B[3]), sorted(B[3] - A[3]))
