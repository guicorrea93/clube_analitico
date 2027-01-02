"""BR29: os 103 jogos da lista do RC5-509 (BR26/notas_gols2.txt) no 596e7d9d7: gols_texto, observação e gols antes/depois.
Marca: FICOU (o texto da nota segue nos autores), NOTA-PERDIDA (palavras da nota não estão nem nos autores nem na observação),
AUTOR-PERDIDO (nomes de autor do antigo sumiram sem ir para o gols.csv), OUTRO-JOGO (o texto novo tem autores que não são deste jogo:
casados com os do jogo colado), OK."""
import sys, re
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR29")
from comum import *
W = lambda s: set(re.findall(r"[A-Za-zÀ-ÿ]{3,}", s or ""))
lista = [(lambda w: (w[0], w[1] + " " + w[2]) if w[2] == "LMDT-0064" else (w[0], w[1]))(l.split(" | ")[0].split()) for l in open("revisao/RC6/BR26/notas_gols2.txt", encoding="utf-8")]
res = Counter()
for s, i in lista:
    x = [r for r in show(PREV, s, "partidas.csv") if r["id"] == i][0]; y = [r for r in show(ATUAL, s, "partidas.csv") if r["id"] == i][0]
    gb = {g["jogador"] for g in show(ATUAL, s, "gols.csv") if g["partida_id"] == i}
    ga = {g["jogador"] for g in show(PREV, s, "gols.csv") if g["partida_id"] == i}
    print(f"{s} {i} {y['data']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} {y['visitante']} | gols {len(ga)}->{len(gb)}")
    print(f"    antes: {x['gols_texto'][:240]}\n    agora: {y['gols_texto'][:240]}\n    obs:   {y['observacao'][:240]}")
    res["linhas"] += 1
print(res)
