"""BR32: jogadores com colchete, 'og', data ou dígito no nome no gols.csv (commit ATUAL, e PREV/site p/ comparar)."""
import sys, re
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR35")
from comum import *
c = sys.argv[1] if len(sys.argv) > 1 else ATUAL
PAD = re.compile(r"[\[\]\(\)]|\bog\b|own goal|\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b|\d|\?|�", re.I)
tot = Counter()
for s in LIGAS:
    cc = SITE[s] if c == "site" else c
    for g in show(cc, s, "gols.csv"):
        if PAD.search(g["jogador"]): tot[s] += 1; print(s, g["partida_id"], g["clube"], repr(g["jogador"]), g["tipo"])
print("TOTAL", dict(tot))
