"""Revisão VEN2: Soccerway x pacote ven-2 (2019-2026), casando por par de clubes + data (até 3 dias); sem data no pacote,
pelo par e pela fase de mata-mata. Uso (raiz): python -I revisao/VEN2/sw_x_pacote2.py > revisao/VEN2/sw_x_pacote2.txt"""
import csv, sys, datetime as dt, unicodedata
from collections import defaultdict, Counter
sys.path.insert(0, "revisao/VEN2")
sys.stdout.reconfigure(encoding="utf-8")
import sw_ler
N = {"Frontera": "Real Frontera", "Miranda": "Deportivo Miranda", "Llaneros": "Llaneros de Guanare", "El Vigia": "Atlético El Vigía",
     "Barquisimeto": "Barquisimeto SC", "Bolivar": "Bolívar SC", "Libertador": "Libertador FC", "Titanes": "Titanes FC",
     "Inter de Barinas": "Hermanos Colmenárez", "Lala": "LALA FC", "Gran Valencia": "GV Maracay", "Urena": "Ureña SC",
     "Anzoategui FC": "Anzoátegui FC", "Maritimo": "CS Marítimo", "Monagas B": "Monagas SC (reservas)",
     "Puerto Cabello B": "Academia Puerto Cabello (reservas)", "UCV": "Universidad Central", "Lara": "Deportivo Lara",
     "Mineros": "Mineros de Guayana", "Aragua": "Aragua FC", "Angostura": "Angostura FC", "Heroes de Falcon": "Héroes de Falcón",
     "Fundacion AIFI": "Fundación AIFI", "Nueva Esparta": "Nueva Esparta FC", "Atletico Barinas": "Atlético Barinas",
     "Avila": "Atlético Ávila", "Zamora 2": "Zamora FC (reservas)", "Chico de Guayana": "Chicó de Guayana", "Furrial": "Atlético Furrial",
     "JBL Zulia": "Deportivo JBL Zulia", "Petroleros de Anzoategui": "Petroleros de Anzoátegui", "Vinotinto": "Ciudad Vinotinto",
     "Yaracuy": "Yaracuy FC", "Atletico La Cruz": "Atlético La Cruz", "Minerven": "Minervén", "Rayo Zuliano": "Deportivo Rayo Zuliano",
     "Universidad Central": "Universidad Central", "Ucv": "Universidad Central", "Local Andina": "Universidad de Los Andes"}
P = defaultdict(list); usados = set(); clubes = defaultdict(set)
for r in csv.DictReader(open("data/coleta/ven-2/pacote/partidas.csv", encoding="utf-8")):
    P[(r["temporada"], r["mandante"], r["visitante"])].append(r); clubes[r["temporada"]] |= {r["mandante"], r["visitante"]}
for r in csv.DictReader(open("data/coleta/ven-2/pacote/classificacao_final.csv", encoding="utf-8")): clubes[r["temporada"]].add(r["clube"])
D = lambda a, b: abs((dt.date.fromisoformat(a) - dt.date.fromisoformat(b)).days)
for y in range(2019, 2027):
    t = str(y); js0 = sw_ler.jogos(f"data/cache/revisao/VEN2/sw_{y}_res.html"); vistos = set(); js = []
    for j in js0:
        k = (j["data"], j["m"], j["v"])
        if k not in vistos: vistos.add(k); js.append(j)
    semnome = sorted({N.get(x, x) for j in js for x in (j["m"], j["v"])} - clubes[t])
    if semnome: print(t, "NOMES SEM CLUBE NO PACOTE:", semnome)
    c = Counter()
    for j in js:
        m, v = N.get(j["m"], j["m"]), N.get(j["v"], j["v"])
        rs = [r for r in P.get((t, m, v), []) if r["id"] not in usados]
        cand = [r for r in rs if r["data"] and j["data"] and D(r["data"], j["data"]) <= 3]
        if not cand: cand = [r for r in rs if not r["data"]]
        if not cand:
            c["sem par"] += 1
            inv = [r for r in P.get((t, v, m), []) if r["data"] and j["data"] and D(r["data"], j["data"]) <= 3]
            print(t, "SEM PAR", j["data"], m, "x", v, j["g"], j["rodada"], "| mando invertido no pacote:" if inv else "", [(r["data"], r["gols_mandante"] + "-" + r["gols_visitante"]) for r in inv])
            continue
        r = min(cand, key=lambda r: D(r["data"], j["data"]) if r["data"] else 9); usados.add(r["id"]); c["casados"] += 1
        gp = (int(r["gols_mandante"]), int(r["gols_visitante"])) if r["gols_mandante"] else None
        if gp == j["g"]: c["placar igual"] += 1
        else: print(t, "PLACAR", r["data"] or "-", r["fase"], m, "x", v, "pacote", gp, r["resultado_especial"], "| soccerway", j["g"], j["data"], j["rodada"])
        if r["data"]:
            c["data igual" if r["data"] == j["data"] else "data dif"] += 1
            if r["data"] != j["data"]: print(t, "DATA", r["fase"], m, "x", v, "pacote", r["data"], "| sw", j["data"], j["rodada"])
        else: c["sem data no pacote"] += 1
    print("RESUMO", t, "sw", len(js), dict(c))
