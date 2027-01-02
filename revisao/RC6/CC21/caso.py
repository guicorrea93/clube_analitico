"""python revisao/RC6/CC21/caso.py <slug> <temporada> <clube> [<clube>...]: fases jogadas, jogos por fase e pontos da
fase de liga de cada clube, e a linha da tabela publicada da 1ª fase (tabelas_publicadas)."""
import sys, csv, collections
s, t, clubes = sys.argv[1], sys.argv[2], sys.argv[3:]
js = [j for j in csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")) if j["temporada"] == t]
tp = [r for r in csv.DictReader(open(f"data/coleta/{s}/pacote/tabelas_publicadas.csv", encoding="utf-8")) if r["temporada"] == t]
for c in clubes:
    por = collections.Counter(j["fase"] for j in js if c in (j["mandante"], j["visitante"]))
    print(c, dict(por))
    for r in tp:
        if r["clube"] == c:
            print("   tabela:", r["fase"], r["grupo"], r["posicao"], r["jogos"], r["pontos"], r["fonte"])
    for j in js:
        if c in (j["mandante"], j["visitante"]) and j["fase"] not in ("Primeira fase", "Fase única", "Apertura", "Clausura"):
            print("     ", j["fase"], j["data"], j["mandante"], j["gols_mandante"], "x", j["gols_visitante"], j["visitante"], j["penaltis_mandante"], j["penaltis_visitante"])
