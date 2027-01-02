"""BR26: varredura de gols_texto que parecem nota da página ou outro jogo (palavras em inglês de nota; placar 'n-n' dentro)."""
import sys, re
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR35")
from comum import *
NOTA = re.compile(r"\b(match|matches|points?|played|awarded|abandoned|league|quit|interrupted|withdr\w+|replay\w*|annulled|suspended|result|dates?)\b", re.I)
JOGO = re.compile(r"[A-Za-zÀ-ú\.]+\s+\d{1,2}\s*[-x]\s*\d{1,2}\s+[A-ZÀ-Ú]")
for s in LIGAS:
    for r in show(ATUAL, s, "partidas.csv"):
        g = r["gols_texto"] or ""
        if not g: continue
        if re.search(r"unknown scorers|scorers unknown", g, re.I) and not JOGO.search(g): continue
        if NOTA.search(g) or JOGO.search(g):
            print(s, r["id"], r["data"], r["mandante"], r["gols_mandante"], "-", r["gols_visitante"], r["visitante"], "|", g[:170])
