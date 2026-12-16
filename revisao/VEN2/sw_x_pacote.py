"""Revisão VEN2: jogos do Soccerway (feed da página de resultados: ~120 jogos mais recentes de cada ano) x pacote ven-2, 2019-2026.
O nome do Soccerway é casado com o clube do pacote da mesma temporada (mapa N à mão + semelhança). Uso (raiz):
python -I revisao/VEN2/sw_x_pacote.py > revisao/VEN2/sw_x_pacote.txt"""
import csv, sys, datetime as dt, difflib, unicodedata
from collections import defaultdict
sys.path.insert(0, "revisao/VEN2")
sys.stdout.reconfigure(encoding="utf-8")
import sw_ler
N = {"Frontera": "Real Frontera", "Miranda": "Deportivo Miranda", "Llaneros": "Llaneros de Guanare", "El Vigia": "Atlético El Vigía",
     "Barquisimeto": "Barquisimeto SC", "Bolivar": "Bolívar SC", "Libertador": "Libertador FC", "Titanes": "Titanes FC",
     "Inter de Barinas": "Hermanos Colmenárez", "Lala": "LALA FC", "Gran Valencia": "GV Maracay", "Urena": "Ureña SC",
     "Anzoategui FC": "Anzoátegui FC", "Local Andina": "Local Andina", "Marítimo": "CS Marítimo", "Maritimo": "CS Marítimo",
     "Monagas B": "Monagas SC (reservas)", "Academia Puerto Cabello B": "Academia Puerto Cabello (reservas)",
     "Puerto Cabello B": "Academia Puerto Cabello (reservas)", "Ucv": "Universidad Central", "UCV": "Universidad Central",
     "Lara": "Deportivo Lara", "Dep. Lara": "Deportivo Lara", "Mineros": "Mineros de Guayana", "Aragua": "Aragua FC",
     "Trujillanos": "Trujillanos", "Angostura": "Angostura FC", "Yaracuyanos": "Yaracuyanos", "Heroes de Falcon": "Héroes de Falcón",
     "Fundacion AIFI": "Fundación AIFI", "Nueva Esparta": "Nueva Esparta FC", "Dynamo Puerto": "Dynamo Puerto"}
s = lambda x: "".join(c for c in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(c) != "Mn")
P = defaultdict(list); clubes = defaultdict(set)
for r in csv.DictReader(open("data/coleta/ven-2/pacote/partidas.csv", encoding="utf-8")):
    P[(r["temporada"], r["mandante"], r["visitante"])].append(r); clubes[r["temporada"]] |= {r["mandante"], r["visitante"]}
for r in csv.DictReader(open("data/coleta/ven-2/pacote/classificacao_final.csv", encoding="utf-8")): clubes[r["temporada"]].add(r["clube"])
mapa = {}
def nome(y, x):
    if x in N and N[x] in clubes[y]: return N[x]
    c = {s(k): k for k in clubes[y]}
    m = difflib.get_close_matches(s(x), list(c), n=1, cutoff=0.5)
    sub = [k for k in clubes[y] if s(x) in s(k)]
    r = sub[0] if len(sub) == 1 else (c[m[0]] if m else x)
    mapa.setdefault((y, x), r); return r
res = {}
for y in range(2019, 2027):
    n = pl = d0 = d1 = sem = 0
    for j in sw_ler.jogos(f"data/cache/revisao/VEN2/sw_{y}_res.html"):
        m, v = nome(str(y), j["m"]), nome(str(y), j["v"])
        rs = P.get((str(y), m, v), [])
        if not rs:
            sem += 1; print(y, "SEM PAR", j["data"], m, "x", v, j["g"], j["rodada"]); continue
        r = min(rs, key=lambda r: abs((dt.date.fromisoformat(r["data"]) - dt.date.fromisoformat(j["data"])).days) if r["data"] and j["data"] else 99)
        n += 1
        gp = (int(r["gols_mandante"]), int(r["gols_visitante"])) if r["gols_mandante"] else None
        if gp == j["g"]: pl += 1
        else: print(y, "PLACAR", r["data"] or "-", r["fase"], m, "x", v, "pacote", gp, r["resultado_especial"], r["observacao"][:70], "| soccerway", j["g"], j["data"], j["rodada"])
        if r["data"] and j["data"]:
            dd = (dt.date.fromisoformat(j["data"]) - dt.date.fromisoformat(r["data"])).days
            if dd == 0: d0 += 1
            elif abs(dd) == 1: d1 += 1; print(y, "DATA±1", m, "x", v, "pacote", r["data"], "| sw", j["data"])
            else: print(y, "DATA", r["fase"], m, "x", v, "pacote", r["data"], "| sw", j["data"], j["rodada"])
        elif j["data"] and not r["data"]: d1 += 0; print(y, "SEM DATA no pacote", r["fase"], m, "x", v, "| sw", j["data"], j["rodada"]) if y != 2026 else None
    res[y] = (n, pl, d0, d1, sem)
print("MAPA", sorted((k, v) for k, v in mapa.items() if k[1] != v))
for y, (n, pl, d0, d1, sem) in res.items():
    print(f"RESUMO {y}: casados {n}; placar igual {pl}; data igual {d0}; ±1 dia {d1}; sem par {sem}")
