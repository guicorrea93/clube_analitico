"""BR32: restos no gols_texto (data solta, W.O./placar de outro jogo, público, nota '[n]', frase em inglês), no commit dado; conta por liga."""
import sys, re
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR32")
from comum import *
c = sys.argv[1] if len(sys.argv) > 1 else ATUAL
M = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
PADS = {"data": re.compile(r"\[" + M + r"\.? ?\d|\[\d\d?[-/.]\d\d?\]|\b\d\d?\.\d\d\.\d{4}\b"),
        "outro_jogo": re.compile(r"\b[A-Z][\w.]+ +(\d+ ?[-x] ?\d+|wo-0|0-wo|W-O|w/o)\b +[A-Z]", re.I),
        "publico": re.compile(r"Att\.?:", re.I), "nota_n": re.compile(r"\[\d\]|\[\*\]|\[[a-e]\]"),
        "frase": re.compile(r"\b(cancel|annul|not played|postponed|abandoned|awarded|withdrew|interrupted|suspended|forfeit|replay|points|date non)\w*", re.I)}
tot = Counter()
for s in LIGAS:
    cc = SITE[s] if c == "site" else c
    for p in show(cc, s, "partidas.csv"):
        g = p["gols_texto"]
        if not g: continue
        for k, rx in PADS.items():
            if rx.search(g):
                tot[(s, k)] += 1
                if c == ATUAL: print(f"{s} {k} {p['id']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | {g[:200]}")
for k, v in sorted(tot.items()): print("TOTAL", k, v)
