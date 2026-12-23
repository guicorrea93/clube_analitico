"""Jogos com gol depois dos 100 minutos (prorrogação certa) sem 'prorrogação' na observação, nos pacotes da letra b."""
import csv, sys
sys.stdout.reconfigure(encoding="utf-8")
for s in sys.argv[1:]:
    P = f"data/coleta/{s}/pacote/"
    js = {j["id"]: j for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8"))}
    et = {}
    for g in csv.DictReader(open(P + "gols.csv", encoding="utf-8")):
        if g["minuto"] and int(g["minuto"]) > 100 and not g["acrescimo"]: et.setdefault(g["partida_id"], []).append(f"{g['jogador']} {g['minuto']}")
    for i, gs in et.items():
        j = js[i]
        if "prorroga" not in j["observacao"].lower(): print(f"{s} {i} {j['data']} {j['fase']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} pen {j['penaltis_mandante']}-{j['penaltis_visitante']} | obs={j['observacao'][:40]!r} | {gs}")
