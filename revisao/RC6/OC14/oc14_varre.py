# RC6/OC14: varreduras simples (clube 2x no dia, clube x ele mesmo, jogo repetido) base x atual, nas 19. Só leitura.
import csv, io, subprocess
from collections import defaultdict
LIGAS = "nzl-1 nzl-2 nzl-copa asa-1 asa-2 fij-1 fij-2 fij-copa cok-1 tah-1 tah-2 ncl-1 ncl-2 ncl-copa van-1 van-2 sam-1 sol-1 png-1".split()
def ler(s, rev):
    r = subprocess.run(["git","show",f"{rev}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
def varre(P):
    d = defaultdict(list); out = set()
    for p in P:
        if p["mandante"] == p["visitante"]: out.add(("mesmo", p["id"]))
        if p["data"]:
            for c in (p["mandante"], p["visitante"]): d[(c, p["data"])].append(p["id"])
    for k, v in d.items():
        if len(v) > 1: out.add(("2x", k, tuple(v)))
    return out
L = []
for s in LIGAS:
    a, b = varre(ler(s, "e3b124fb2~1")), varre(ler(s, "e3b124fb2"))
    L.append(f"{s}: base {len(a)}, atual {len(b)}; novos {sorted(b - a)}; sumiram {len(a - b)}")
open("revisao/RC6/OC14/oc14_varre_saida.txt", "w", encoding="utf-8").write("\n".join(L))
