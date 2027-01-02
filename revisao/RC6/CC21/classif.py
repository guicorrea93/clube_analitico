"""python revisao/RC6/CC21/classif.py <slug> <temporada>: classificação do pacote (posição, clube, J, pts, situação, obs)."""
import sys, csv
s, t = sys.argv[1], sys.argv[2]
for r in csv.DictReader(open(f"data/coleta/{s}/pacote/classificacao_final.csv", encoding="utf-8")):
    if r["temporada"] == t:
        print(f"  {r['posicao']:>3} {r['clube'][:30]:30} J{r['jogos']:>3} P{r['pontos']:>3} {r['situacao']:9} {r['fonte'][:40]} | {r['observacao'][:110]}")
