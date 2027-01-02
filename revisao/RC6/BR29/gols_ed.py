"""BR29: nº de linhas do gols.csv por liga e edição: base (site), 8e11eb4a8 e 596e7d9d7; mostra as edições que mudaram do 8e11 ao 596e."""
import sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR29")
from comum import *
for s in LIGAS:
    c = {}
    for k in ("site", "prev", "atual"):
        cm = {"site": SITE[s], "prev": PREV, "atual": ATUAL}[k]
        c[k] = Counter(g["partida_id"][:4] for g in show(cm, s, "gols.csv"))
    tot = {k: sum(v.values()) for k, v in c.items()}
    dif = [f"{t} {c['prev'][t]}->{c['atual'][t]}" for t in sorted(set(c["prev"]) | set(c["atual"])) if c["prev"][t] != c["atual"][t]]
    print(f"{s}: site {tot['site']} | 8e11 {tot['prev']} | 596e {tot['atual']} | " + "; ".join(dif))
