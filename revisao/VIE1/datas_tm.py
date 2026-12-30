"""Revisão VIE1 (30/12/2026; cópia de revisao/VIE1/datas_tm.py): datas e mandos dos jogos do pacote (extraído do commit 3b733cb9c; datas da RSSSF) contra as
páginas de rodada do transfermarkt guardadas pela coleta (data/coleta/vie-1/transfermarkt/gols_<saison>.json; a coleta
usou o transfermarkt só para os autores e para conferir os placares). Casa os nomes pelos jogos de mesmo placar em até 1 dia. Só leitura.
Uso (raiz): python -I revisao/VIE1/datas_tm.py <pasta do pacote>"""
import csv, json, sys, glob, datetime as dt
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
pk = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['data'] and j['gols_mandante'] != '':
        pk[j['temporada']].append(j)
D = lambda s: dt.date.fromisoformat(s)
def temporada(saison, datas):
    anos = Counter(d[:4] for d in datas)
    for t in pk:
        if all(any(j['data'] == d for j in pk[t]) for d in list(datas)[:0]):
            pass
    best = max(pk, key=lambda t: sum(1 for j in pk[t] if j['data'][:4] in anos))
    return best
tot = Counter(); difs = []
for f in sorted(glob.glob('data/coleta/vie-1/transfermarkt/gols_*.json')):
    tm = json.load(open(f, encoding='utf-8'))
    if not tm: continue
    datas = {g['data'] for g in tm if g.get('data')}
    # temporada do pacote com mais jogos casando placar e data exata
    t = max(pk, key=lambda t: sum(1 for g in tm for j in pk[t] if j['data'] == g.get('data') and (int(j['gols_mandante']), int(j['gols_visitante'])) == (g['gm'], g['gv'])))
    votos = defaultdict(Counter)
    for g in tm:
        if not g.get('data') or g['gm'] is None: continue
        for j in pk[t]:
            if abs((D(j['data']) - D(g['data'])).days) <= 1 and (int(j['gols_mandante']), int(j['gols_visitante'])) == (g['gm'], g['gv']):
                votos[g['m']][j['mandante']] += 1; votos[g['v']][j['visitante']] += 1
    mapa = {k: v.most_common(1)[0][0] for k, v in votos.items()}
    usados = set()
    for g in tm:
        if g['gm'] is None or g['m'] not in mapa or g['v'] not in mapa: tot['sem nome'] += 1; continue
        m, v = mapa[g['m']], mapa[g['v']]
        cand = [j for j in pk[t] if {j['mandante'], j['visitante']} == {m, v} and j['id'] not in usados]
        if not cand: tot['sem jogo'] += 1; continue
        j = min(cand, key=lambda j: (abs((D(j['data']) - D(g['data'])).days) if g.get('data') else 0, j['mandante'] != m))
        usados.add(j['id']); tot['casados'] += 1
        igual_data = j['data'] == g.get('data'); igual_mando = j['mandante'] == m
        igual_placar = (int(j['gols_mandante']), int(j['gols_visitante'])) == ((g['gm'], g['gv']) if igual_mando else (g['gv'], g['gm']))
        tot['data igual' if igual_data else 'data diferente'] += 1
        if not igual_mando: tot['mando diferente'] += 1
        if not igual_placar: tot['placar diferente'] += 1
        if not (igual_data and igual_mando and igual_placar):
            difs.append(f"{t} {j['id']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} | tm {g.get('data')} {g['m']} {g['gm']}-{g['gv']} {g['v']} (rodada {g['rodada']}, id {g.get('id', g.get('tm_id'))})")
print(dict(tot))
for d in difs: print(d)
