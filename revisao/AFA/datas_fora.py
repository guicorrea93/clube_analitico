"""Datas de jogo fora da janela da temporada (ano_inicio-07-01 .. ano_fim-08-31, ou o ano civil quando ano_inicio=ano_fim)
e datas impossíveis (dia que não existe). Pacote de egy-1, mar-1, alg-1, tun-1.
Uso: python -I revisao/AFA/datas_fora.py"""
import csv, datetime, os, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

for slug in ["egy-1", "mar-1", "alg-1", "tun-1"]:
    eds = {e["temporada"]: e for e in csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "edicoes.csv"), encoding="utf-8"))}
    fora = defaultdict(list)
    imposs = []
    for p in csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "partidas.csv"), encoding="utf-8")):
        d = p["data"]
        if not d:
            continue
        try:
            dt = datetime.date.fromisoformat(d)
        except ValueError:
            imposs.append((p["temporada"], d, p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"]))
            continue
        e = eds[p["temporada"]]
        a, b = int(e["ano_inicio"]), int(e["ano_fim"])
        ini = datetime.date(a, 7, 1) if a != b else datetime.date(a, 1, 1)
        fim = datetime.date(b, 8, 31) if a != b else datetime.date(b, 12, 31)
        if a == 2010 and slug in ("egy-1", "tun-1"):
            fim = datetime.date(2011, 10, 31)   # temporada esticada pela revolução
        if a == 2019:
            fim = datetime.date(2020, 10, 31)   # Covid
        if a == 2020:
            ini = datetime.date(2020, 8, 1); fim = datetime.date(2021, 10, 31)
        if not (ini <= dt <= fim):
            fora[p["temporada"]].append((d, p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"], p["fonte"]))
    print("=" * 10, slug)
    for t, l in fora.items():
        anos = Counter(x[0][:7] for x in l)
        print(f"{t}: {len(l)} jogos fora da janela; meses {dict(sorted(anos.items()))}; ex.: {l[0]}")
    for x in imposs:
        print("DATA IMPOSSÍVEL:", x)
