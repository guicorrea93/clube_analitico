"""RC6/AS5: clubes com jogos em dias seguidos/mesmo dia no pacote chn-1 atual; horas de 1995 e fonte."""
import csv, sys, datetime, collections
sys.stdout.reconfigure(encoding="utf-8")
pa = list(csv.DictReader(open("data/coleta/chn-1/pacote/partidas.csv", encoding="utf-8")))
por = collections.defaultdict(list)
for j in pa:
    if j["data"]:
        d = datetime.date.fromisoformat(j["data"])
        for c in (j["mandante"], j["visitante"]):
            por[c].append((d, j["temporada"], f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}"))
n = 0
for c, l in por.items():
    l.sort()
    for a, b in zip(l, l[1:]):
        if (b[0] - a[0]).days <= 1 and a[1] >= "1994":
            n += 1; print("dias seguidos/mesmo dia:", c, a, b)
print("total", n)
h = collections.Counter((j["fonte"], j["hora"]) for j in pa if j["temporada"] == "1995" and j["hora"])
print("1995 com hora:", h)
print("fontes 1995:", collections.Counter(j["fonte"] for j in pa if j["temporada"] == "1995"))
