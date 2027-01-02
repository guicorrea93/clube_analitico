"""BR32: palavras de nota (observacao + gols_texto que não são autores) do PREV que sumiram de toda a edição no ATUAL
(observação de jogos e da edição). Casando por id com mesmos clubes; jogos que saíram também contam."""
import sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR35")
from comum import *
W = lambda s: set(w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ]{4,}", s or ""))
for s in LIGAS:
    A = show(PREV, s, "partidas.csv"); B = show(ATUAL, s, "partidas.csv")
    EB = {e["temporada"]: e.get("observacao", "") for e in show(ATUAL, s, "edicoes.csv")}
    tb = defaultdict(set)
    for p in B: tb[p["temporada"]] |= W(p["observacao"]) | W(p["gols_texto"])
    for t, o in EB.items(): tb[t] |= W(o)
    ib = {p["id"]: p for p in B}
    for x in A:
        y = ib.get(x["id"])
        mesmo = y and (y["mandante"], y["visitante"]) == (x["mandante"], x["visitante"])
        if mesmo and x["observacao"] == y["observacao"] and x["gols_texto"] == y["gols_texto"]: continue
        txt = x["observacao"] + " " + x["gols_texto"]
        if not re.search(r"[a-z]{4,} [a-z]{3,} [a-z]{3,}", txt): continue   # só frases
        perd = W(txt) - tb[x["temporada"]]
        frase = {w for w in perd if w in W(re.sub(r"\[[^\]]*\]", lambda m: m.group(0) if re.search(r"[a-z]{4,} [a-z]{3,} [a-z]{3,}", m.group(0)) else "", txt))}
        if len(frase) >= 2:
            print(f"{s} {x['id']} {x['data']} {x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']} | perdeu: {sorted(frase)[:10]}\n    antes OB: {x['observacao'][:230]}\n    antes GT: {x['gols_texto'][:230]}")
