"""arg-copa-liga 2020 (Copa Maradona, out/2020 a jan/2021): procura na ESPN (cache da arg-1) cada jogo do pacote com o mesmo
par de clubes e o mesmo dia e mês em 2020 ou 2021 (o pacote tem anos 2021 e 2022). Uso: python -I revisao/ARGCL/datas_2020.py"""
import csv, json, sys, datetime as dt
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent)); from espn import nm
sys.stdout.reconfigure(encoding="utf-8")
espn = []
for a in (2020, 2021):
    for x in json.load(open(RAIZ / f"data/coleta/arg-1/espn/arg1_{a}.json", encoding="utf-8")):
        t = dt.datetime.strptime(x["data_hora"], "%Y-%m-%dT%H:%MZ") - dt.timedelta(hours=3)
        espn.append((t.date(), nm(x["mandante"]), nm(x["visitante"]), x["gols_mandante"], x["gols_visitante"], x["situacao"]))
cont = {}
for p in csv.DictReader(open(RAIZ / "data/coleta/arg-copa-liga/pacote/partidas.csv", encoding="utf-8")):
    if p["temporada"] != "2020": continue
    d = dt.date.fromisoformat(p["data"])
    ok = d <= dt.date(2021, 1, 31)
    achou = [e for e in espn if {e[1], e[2]} == {p["mandante"], p["visitante"]} and abs((e[0] - d.replace(year=e[0].year)).days) <= 1
             and e[0].year in (2020, 2021)]
    chave = ("data certa" if ok else "ANO ERRADO", "espn acha" if achou else "espn não tem")
    cont[chave] = cont.get(chave, 0) + 1
    if not ok:
        print(p["fase"], p["grupo"], p["data"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"], "| ESPN:",
              [(str(e[0]), e[1], e[3], e[4], e[2], e[5]) for e in achou])
print(cont)
