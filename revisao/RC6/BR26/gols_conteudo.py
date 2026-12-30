"""BR26: gols por jogo (casado por data+clubes+placar), base x 8e11eb4a8, nas edições em que os partida_id mudaram."""
import sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR26")
from comum import *
def mapa(c, slug, ano):
    p = {r["id"]: r for r in show(c, slug, "partidas.csv")}
    k = Counter()
    for g in show(c, slug, "gols.csv"):
        if g["partida_id"][:4] != ano: continue
        r = p[g["partida_id"]]
        k[(r["data"], r["mandante"], r["visitante"], r["gols_mandante"], r["gols_visitante"], g["clube"], g["jogador"], g["minuto"], g["tipo"])] += 1
    return k
for base, slug, ano in [(F0, "bra-pe-1", "2020"), (F0, "bra-se-1", "2017"), (F0, "bra-rn-1", "2018"), (F0, "bra-sc-1", "2022"),
                        ("6121ddd97", "bra-se-1", "2011"), (F0, "bra-se-1", "2011")]:
    a, b = mapa(base, slug, ano), mapa(ATUAL, slug, ano)
    print(slug, ano, base, "iguais" if a == b else f"saíram {list((a-b).elements())[:5]} entraram {list((b-a).elements())[:5]}")
