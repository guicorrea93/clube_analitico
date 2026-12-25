# RC6 / OC7: nzl-copa, jogos só da RSSSF (fonte_id sem unzs) que repetem um jogo do Ultimate NZ Soccer da mesma edição
# (mesmo placar, um clube igual e o outro com uma palavra em comum). Só leitura. python -I revisao/RC6/OC7/nzlc_duplicados.py
import sys, re
sys.path.insert(0, "revisao/RC6/OC6")
from lib import ler, fmt
ps = ler("nzl-copa")
pal = lambda n: {w for w in re.findall(r"[a-z]+", n.lower()) if len(w) > 3 and w not in ("united", "city", "rovers", "town", "athletic", "wanderers", "club", "sports")}
L = []
for p in ps:
    refs = p["fonte_id"].split("|")
    if not refs[0].startswith("rsssf:") or any(r.startswith("unzs:") for r in refs):
        continue
    for q in ps:
        if q is p or q["temporada"] != p["temporada"] or not any(r.startswith("unzs:") for r in q["fonte_id"].split("|")):
            continue
        for (a, b), (c, d), (ga, gb), (gc, gd) in [((p["mandante"], p["visitante"]), (q["mandante"], q["visitante"]), (p["gols_mandante"], p["gols_visitante"]), (q["gols_mandante"], q["gols_visitante"]))]:
            if (ga, gb) != (gc, gd) or ga == "":
                continue
            if (a == c and b != d and pal(b) & pal(d)) or (b == d and a != c and pal(a) & pal(c)):
                L.append(f"{p['id']} {p['fase']} [{p['fonte_id']}] {fmt(p)[:90]}\n    = {q['id']} {q['fase']} [{q['fonte_id']}] {fmt(q)[:90]}")
open("revisao/RC6/OC7/nzlc_duplicados_saida.txt", "w", encoding="utf-8").write("\n".join(L) + f"\n{len(L)} pares")
print("\n".join(L)); print(len(L), "pares")
