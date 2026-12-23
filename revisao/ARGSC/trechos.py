"""Mostra as linhas da RSSSF (pelo leitor da coleta, so leitura) em volta de cada jogo das supercopas argentinas.
Uso: python revisao/ARGSC/trechos.py <slug>   (na raiz do projeto)"""
import csv, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "coleta" / "comum-sulamerica")); sys.path.insert(0, str(RAIZ / "coleta" / "arg-1"))
import ler_rsssf
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
for p in csv.DictReader(open(RAIZ / "data/coleta" / slug / "pacote/partidas.csv", encoding="utf-8")):
    f = p["fonte_id"].split(":")
    print("=====", p["temporada"], p["fase"], p["data"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"], p["observacao"])
    if f[0] != "rsssf": continue
    ls = ler_rsssf.linhas(f[1]); n = int(f[2])
    for i in range(max(0, n - 12), min(len(ls), n + 4)):
        print(f"  {i}{'>' if i == n else ' '} {ls[i][:160]}")
