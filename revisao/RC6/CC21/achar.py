"""python revisao/RC6/CC21/achar.py <slug> <temporada-prefixo> <pedaço clube A> [<pedaço clube B>]: jogos do pacote."""
import sys, csv
s, t, a = sys.argv[1], sys.argv[2], sys.argv[3].lower()
b = sys.argv[4].lower() if len(sys.argv) > 4 else ""
for j in csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")):
    if not j["temporada"].startswith(t):
        continue
    par = (j["mandante"] + " | " + j["visitante"]).lower()
    if a in par and b in par:
        print(j["id"], j["temporada"], j["fase"], j["rodada"], j["data"], j["mandante"], j["gols_mandante"], "x", j["gols_visitante"], j["visitante"],
              j["resultado_especial"], j["fonte_id"], "|", j["observacao"][:120])
