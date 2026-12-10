"""Revisão PAR2: jogos do Soccerway (feed da página de resultados, ~120-136 jogos por ano: o 2º turno) x pacote, 2010-2024.
Uso: python -I revisao/PAR2/sw_x_pacote.py > SCRATCH/PAR2/sw_x_pacote.txt"""
import csv, sys, datetime as dt
from collections import defaultdict
sys.path.insert(0, "revisao/PAR2")
sys.stdout.reconfigure(encoding="utf-8")
import sw_ler
N = {"12 de Junio": "12 de Junio de Villa Hayes", "22 de Setiembre": "22 de Setiembre de Encarnación",
     "24 de Setiembre": "24 de Setiembre de Valle Pucú", "29 de Septiembre FBC": "29 de Setiembre", "Ameliano": "Sportivo Ameliano",
     "Atl. Tembetary": "Atlético Tembetary", "Atyra": "Atyrá FC", "Cerro Porteno PF": "Cerro Porteño PF", "Colegiales": "Atlético Colegiales",
     "Cora": "Cerro Corá", "Cristobal Colon FC": "Cristóbal Colón de Ñemby", "Dep. Capiata": "Deportivo Capiatá", "Deportivo Caacupe": "Caacupé FBC",
     "Deportivo Caaguazu": "Deportivo Caaguazú", "Deportivo Liberacion": "Liberación", "Deportivo Santani": "Deportivo Santaní", "Diaz": "General Díaz",
     "Encarnacion FC": "Encarnación FC", "General Caballero SC": "General Caballero", "Guairena": "Guaireña", "Guarani de Trinidad": "Guaraní de Trinidad",
     "Independiente FBC": "Independiente de Campo Grande", "Martin Ledesma": "Martín Ledesma", "Olimpia Ita": "Olimpia de Itá", "Ovetense FC": "Ovetense",
     "RI 3 Corrales": "R.I. 3 Corrales", "Recoleta": "Deportivo Recoleta", "River Plate": "River Plate de Asunción", "Rubio Nu": "Rubio Ñu",
     "San Lorenzo": "Sportivo San Lorenzo", "Sociedad D. P.": "Paranaense FC", "Sol de America": "Sol de América", "Sp. Carapegua": "Sportivo Carapeguá",
     "Sp. Luqueno": "Sportivo Luqueño", "Sportivo Iteno": "Sportivo Iteño"}
P = defaultdict(list)
for r in csv.DictReader(open("data/coleta/par-2/pacote/partidas.csv", encoding="utf-8")):
    P[(r["temporada"], r["mandante"], r["visitante"])].append(r)
res = {}
for y in [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023, 2024]:
    n = pl = d0 = d1 = sem = 0
    for j in sw_ler.jogos(f"data/cache/revisao/PAR2/sw_{y}_res.html"):
        m, v = N.get(j["m"], j["m"]), N.get(j["v"], j["v"])
        rs = P.get((str(y), m, v), [])
        if not rs:
            sem += 1; print(y, "SEM PAR", j["data"], m, "x", v, j["g"], j["rodada"]); continue
        r = min(rs, key=lambda r: abs((dt.date.fromisoformat(r["data"]) - dt.date.fromisoformat(j["data"])).days) if r["data"] and j["data"] else 99)
        n += 1
        gp = (int(r["gols_mandante"]), int(r["gols_visitante"])) if r["gols_mandante"] else None
        if gp == j["g"]: pl += 1
        else: print(y, "PLACAR", r["data"] or "-", m, "x", v, "pacote", gp, r["resultado_especial"], r["observacao"][:70], "| soccerway", j["g"], j["data"], j["rodada"])
        if r["data"] and j["data"]:
            dd = (dt.date.fromisoformat(j["data"]) - dt.date.fromisoformat(r["data"])).days
            if dd == 0: d0 += 1
            elif abs(dd) == 1: d1 += 1; print(y, "DATA±1", m, "x", v, "pacote", r["data"], "| sw", j["data"])
            else: print(y, "DATA", m, "x", v, "pacote", r["data"], "| sw", j["data"], j["rodada"])
        elif j["data"] and not r["data"]: print(y, "SEM DATA no pacote", m, "x", v, "| sw", j["data"], j["rodada"])
    res[y] = (n, pl, d0, d1, sem)
for y, (n, pl, d0, d1, sem) in res.items():
    print(f"RESUMO {y}: casados {n}; placar igual {pl}; data igual {d0}; ±1 dia {d1}; sem par {sem}")
