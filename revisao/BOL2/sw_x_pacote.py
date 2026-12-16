"""Revisão BOL2: jogos do Soccerway (feed da página de resultados, data/cache/revisao/BOL2/sw_*.html) x pacote da bol-2.
1) mapa de nomes Soccerway -> pacote por votos (jogo da mesma temporada, data a ±1 dia e mesmo placar, num sentido ou no
outro); 2) com o mapa, cada jogo do Soccerway procura o par de clubes no pacote (data mais próxima) e compara placar,
data e mando. Uso (na raiz): python -I revisao/BOL2/sw_x_pacote.py [-v]"""
import csv, sys, datetime as dt
from collections import Counter, defaultdict
sys.path.insert(0, "revisao/BOL2")
import sw_ler
sys.stdout.reconfigure(encoding="utf-8")
V = "-v" in sys.argv
ARQ = {"2012/13": "sw_nacb2013", "2013/14": "sw_nacb2013-2014", "2014/15": "sw_nacb2014-2015", "2015/16": "sw_nacb2015-2016",
       "2016/17": "sw_csb2016-2017"}
for a in range(2017, 2027):
    ARQ[str(a)] = f"sw_csb{a}"
P = defaultdict(list)
for r in csv.DictReader(open("data/coleta/bol-2/pacote/partidas.csv", encoding="utf-8")):
    P[r["temporada"]].append(r)
D = lambda s: dt.date.fromisoformat(s) if s else None
SW = {}
for t, f in ARQ.items():
    SW[t] = sw_ler.jogos(f"data/cache/revisao/BOL2/{f}.html")
# 1) votos
votos = defaultdict(Counter)
for t, js in SW.items():
    for j in js:
        if not j["g"] or not j["data"]: continue
        d = D(j["data"])
        for r in P[t]:
            if not r["data"] or r["gols_mandante"] == "": continue
            if abs((D(r["data"]) - d).days) > 1: continue
            g = (int(r["gols_mandante"]), int(r["gols_visitante"]))
            if g == j["g"]:
                votos[j["m"]][r["mandante"]] += 1; votos[j["v"]][r["visitante"]] += 1
            elif g == j["g"][::-1]:
                votos[j["m"]][r["visitante"]] += 0.5; votos[j["v"]][r["mandante"]] += 0.5
MAPA = {}
for n, c in votos.items():
    (best, x), *resto = c.most_common(2) + [(None, 0)]
    if x >= 2: MAPA[n] = best
MANUAL = {'23 de Marzo':'23 de Marzo', 'Academia Santa Cruz':'Academia FC de Santa Cruz', 'Amdecar':'AMDECAR', 'America de Villazon':'América de Villazón', 'Argentinos Juniors':'Argentinos Juniors de Santa Cruz', 'Atletico Warnes':'Atlético Warnes', 'Atletico de Padilla':'Atlético La U de Padilla', 'Blooming De Guayaramerin':'Blooming de Guayaramerín', 'C.A. Chocorosi':'Chocorosi', 'CD Ingenio':'Ingenio Fútbol', 'CM Poopo':'Cooperativa Minera Poopó', 'Caracollo':'22 de Octubre de Caracollo', 'Comercio Bermejo':'Comercio Bermejo', 'El Tejar':'Liga Deportiva El Tejar', 'Ferroviario':'Ferroviario de Santa Cruz', 'GAM Sica Sica':'GAM Sica Sica', 'Israel University':'Israel University', 'Los Almendros':'Los Almendros', 'Millonarios':'Millonarios de Cochabamba', 'Monteagudo':'Real Monteagudo', 'Morro Municipal':'Morro Municipal','Moto Club':'Moto Club de Cobija','Municipal Achocalla':'Achocalla','Municipal Challapata':'Municipal Challapata','Olympic FC':'Olympic de Cochabamba','Pucarani':'Municipal Pucarani','Real Candua':'Real Candúa','Rio San Juan':'Río San Juan Humi','River 66':'River 66','Sol Radiante':'Sol Radiante','Villa Real Sociedad':'Villa Real Sociedad'}   # nomes com poucos votos (conferidos à mão)
MAPA.update(MANUAL)
if V:
    for n in sorted(MAPA): print("mapa", n, "->", MAPA[n], dict(votos[n].most_common(3)))
    print("sem mapa:", sorted({x for js in SW.values() for j in js for x in (j["m"], j["v"])} - set(MAPA)))
# 2) comparação: por par de clubes, a combinação jogo a jogo de menor custo (placar, mando, data)
import itertools
def gp_de(r, m):
    """placar do pacote no sentido do Soccerway; o feed do Soccerway soma 1 gol ao vencedor dos pênaltis"""
    if r["gols_mandante"] == "": return None
    g = [int(r["gols_mandante"]), int(r["gols_visitante"])]
    if r["penaltis_mandante"] and r["penaltis_visitante"]:
        g[0 if int(r["penaltis_mandante"]) > int(r["penaltis_visitante"]) else 1] += 1
    g = tuple(g)
    return g if r["mandante"] == m else g[::-1]
def custo(j, r, m):
    d = D(j["data"]); dd = abs((D(r["data"]) - d).days) if r["data"] and d else 15
    c = (0 if (not j["g"] or gp_de(r, m) == j["g"]) else 10) + (0 if r["mandante"] == m else 3) + min(dd, 30) / 30
    return c
tot = Counter(); difs = []; porano = defaultdict(Counter)
for t, js in SW.items():
    grupos = defaultdict(list)
    for j in js:
        m, v = MAPA.get(j["m"]), MAPA.get(j["v"])
        if not m or not v: tot["sem mapa"] += 1; continue
        grupos[frozenset((m, v))].append((j, m, v))
    for par, sj in grupos.items():
        pr = [r for r in P[t] if frozenset((r["mandante"], r["visitante"])) == par]
        if not pr:
            for j, m, v in sj: tot["sem par no pacote"] += 1; difs.append((t, "sem par no pacote", j["data"], m, v, j["g"], j["rodada"]))
            continue
        n = min(len(sj), len(pr))
        melhor = None
        for perm in itertools.permutations(range(len(pr)), n):
            for comb in itertools.combinations(range(len(sj)), n):
                c = sum(custo(sj[a][0], pr[b], sj[a][1]) for a, b in zip(comb, perm))
                if melhor is None or c < melhor[0]: melhor = (c, comb, perm)
        _, comb, perm = melhor
        for a in range(len(sj)):
            if a not in comb:
                j, m, v = sj[a]; tot["sem par no pacote"] += 1; difs.append((t, "sem par no pacote (jogo a mais)", j["data"], m, v, j["g"], j["rodada"]))
        for a, b in zip(comb, perm):
            (j, m, v), r = sj[a], pr[b]
            tot["casados"] += 1; porano[t]["casados"] += 1
            d = D(j["data"]); mesmo = r["mandante"] == m; gp = gp_de(r, m)
            g0 = gp_de({**r, "penaltis_mandante": ""}, m)   # sem o gol a mais dos pênaltis
            if j["g"] and gp != j["g"] and g0 == j["g"]:
                tot["placar igual (pênaltis sem o +1)"] += 1
            elif j["g"] and gp != j["g"]:
                tot["placar diferente"] += 1; difs.append((t, "placar", j["data"], m, v, j["g"], f"pacote {r['id']} {r['data']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} ({r['fase']}; {r['fonte']}; {r['observacao']})"))
            if not mesmo:
                tot["mando trocado"] += 1; difs.append((t, "mando", j["data"], m, v, j["g"], f"pacote {r['id']} {r['data']} {r['mandante']} x {r['visitante']} ({r['fase']}; {r['fonte']}; {r['observacao']})"))
            if not r["data"]:
                tot["pacote sem data"] += 1; difs.append((t, "sem data no pacote", j["data"], m, v, j["g"], f"pacote {r['id']} {r['fase']} ({r['fonte']})"))
            elif d and abs((D(r["data"]) - d).days) > 1:
                tot["data diferente"] += 1; difs.append((t, "data", j["data"], m, v, j["g"], f"pacote {r['id']} {r['data']} ({r['fase']}; {r['fonte']})"))
            elif d and D(r["data"]) != d:
                tot["data +-1"] += 1
            else:
                tot["data igual"] += 1
            if j["g"] and gp == j["g"]: tot["placar igual"] += 1; porano[t]["placar igual"] += 1
            if d and r["data"] and abs((D(r["data"]) - d).days) <= 1: porano[t]["data igual ou +-1"] += 1
for x in difs: print("	".join(str(y) for y in x))
print(dict(tot), file=sys.stderr)
for t in porano: print(t, dict(porano[t]), file=sys.stderr)
