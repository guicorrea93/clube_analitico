"""BR29: dos jogos cujo gols_texto mudou (8e11eb4a8 -> 596e7d9d7), os suspeitos: o texto novo tem palavras que o antigo não
tinha (texto de outro jogo, público), ou palavras de autor do antigo sumiram sem ir para a observação."""
import sys, re
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR32")
from comum import *
W = lambda s: set(re.findall(r"[A-Za-zÀ-ÿ]{3,}", s or ""))
n = ok = 0
for s in LIGAS:
    a = {p["id"]: p for p in show(PREV, s, "partidas.csv")}; b = {p["id"]: p for p in show(ATUAL, s, "partidas.csv")}
    for i in sorted(set(a) & set(b)):
        x, y = a[i], b[i]
        if (x["mandante"], x["visitante"]) != (y["mandante"], y["visitante"]) or x["gols_texto"] == y["gols_texto"]: continue
        n += 1
        novo = W(y["gols_texto"]) - W(x["gols_texto"])
        sumiu = W(x["gols_texto"]) - W(y["gols_texto"]) - W(y["observacao"])
        if novo or sumiu:
            print(f"{s} {i} {y['data']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} {y['visitante']}\n    antes: {x['gols_texto'][:260]}\n    agora: {y['gols_texto'][:260]}\n    obs:   {y['observacao'][:200]}\n    novo={sorted(novo)[:8]} sumiu={sorted(sumiu)[:8]}")
        else: ok += 1
print("mudaram", n, "sem suspeita", ok)
