"""Autores de gol com lixo no nome (minuto, colchete, asterisco, sublinhado) nos pacotes da letra b."""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
for s in sys.argv[1:]:
    for r in csv.DictReader(open(f"data/coleta/{s}/pacote/gols.csv", encoding="utf-8")):
        if re.search(r"[\d\(\)\[\]_\*;]|\bpen\b|\bog\b", r["jogador"]) or r["minuto"] == "": print(s, r["partida_id"], repr(r["jogador"]), r["minuto"], r["tipo"])
