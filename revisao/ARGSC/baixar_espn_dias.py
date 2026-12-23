"""Baixa da ESPN (placar do dia, liga arg.supercopa, onde a ESPN põe as supercopas) os dias dos jogos dos pacotes das
supercopas argentinas e o dia seguinte. Cache: data/cache/revisao/ARGCL/espn/<liga>/<dia>.json (o mesmo do baixar_espn_dias.py
da copa da liga). Uso: python revisao/ARGSC/baixar_espn_dias.py <liga> <slug> [<slug> ...]"""
import csv, sys, datetime as dt
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "revisao/ARGCL"))
from baixar_espn_dias import baixar
liga = sys.argv[1]; dias = set()
for s in sys.argv[2:]:
    for p in csv.DictReader(open(RAIZ / "data/coleta" / s / "pacote/partidas.csv", encoding="utf-8")):
        d = dt.date.fromisoformat(p["data"]); dias |= {d, d + dt.timedelta(days=1)}
print(len(dias), "dias", flush=True); baixar(liga, dias); print("fim")
