"""Revisão CHN1: jogos do pacote (commit eaf5088a) x Soccerway (feed da página de resultados, ~2º turno: 2002 a 2005, os anos que o
transfermarkt não tem). Nomes ligados automaticamente (par com a mesma data +-1 e o mesmo placar). Casa pelo par sem mando e
pela data mais perto. Saída: revisao/CHN1/comparar_sw.txt.  Uso (raiz): python -I revisao/CHN1/comparar_sw.py"""
import csv, sys
from collections import defaultdict, Counter
from datetime import date
from pathlib import Path
sys.path.insert(0, 'revisao/CHN1'); from pac import PAC
import sw_ler
P = list(csv.DictReader(open(PAC + 'partidas.csv', encoding='utf-8')))
dd = lambda a, b: abs((date.fromisoformat(a) - date.fromisoformat(b)).days)
out = []
for tp in ('2002', '2003', '2004', '2005'):
    js = [j for j in sw_ler.jogos(f'data/cache/revisao/CHN1/sw_{tp}.html') if j['g']]
    pac = [p for p in P if p['temporada'] == tp]
    cnt = defaultdict(Counter)
    for j in js:
        for p in pac:
            if p['data'] and dd(p['data'], j['data']) <= 1 and (int(p['gols_mandante']), int(p['gols_visitante'])) == j['g']:
                cnt[j['m']][p['mandante']] += 1; cnt[j['v']][p['visitante']] += 1
    mapa = {t: c.most_common(1)[0][0] for t, c in cnt.items()}
    out.append(f'{tp} nomes: ' + '; '.join(f'{a}={b}' for a, b in sorted(mapa.items())))
    n = ig = 0
    for j in js:
        m, v = mapa.get(j['m'], '?' + j['m']), mapa.get(j['v'], '?' + j['v'])
        cands = [p for p in pac if {p['mandante'], p['visitante']} == {m, v}]
        if not cands:
            out.append(f'{tp} sem par: {j}'); continue
        p = min(cands, key=lambda p: dd(p['data'], j['data']) if p['data'] else 999)
        n += 1
        pm, pv = int(p['gols_mandante']), int(p['gols_visitante'])
        mesmo = p['mandante'] == m
        a, b = (pm, pv) if mesmo else (pv, pm)
        prob = []
        if (a, b) != j['g']: prob.append('PLACAR')
        if not mesmo: prob.append('MANDO')
        if p['data'] != j['data']: prob.append(f"DATA {(date.fromisoformat(p['data']) - date.fromisoformat(j['data'])).days:+d}")
        if prob:
            out.append(f"{tp} {'/'.join(prob)}: pacote {p['data']} {p['mandante']} {pm}-{pv} {p['visitante']} [{p['fonte']}] | sw {j['data']} {m} {j['g'][0]}-{j['g'][1]} {v} ({j['rodada']})")
        else:
            ig += 1
    out.append(f'== {tp}: sw {len(js)} jogos, casados {n}, iguais {ig}')
Path('revisao/CHN1/comparar_sw.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
