from base import *
from collections import Counter
P = pac('ecu-1', 'partidas'); F = pac('ecu-1', 'fases'); G = pac('ecu-1', 'gols'); A = pac('ecu-1', 'artilheiros')
d = site('ecu-1'); S = {x['id']: x for x in d['EDS']}
for t in ['1999', '1963', '1966', '1997', '1984', '1986', '1994']:
    print(t, [(f['ordem'], f['fase'], f['tipo'], f['formato_serie']) for f in F if f['temporada'] == t], Counter(r['fase'] for r in P if r['temporada'] == t))
    print('   site', S[t]['disputa'])
# EC-008 duplicados: mesmo par, mesmo placar, mesma data
for t in ['1984', '1986', '1994']:
    c = Counter((r['data'], r['mandante'], r['visitante'], r['gols_mandante'], r['gols_visitante']) for r in P if r['temporada'] == t)
    print('EC-008', t, 'repetidos', [k for k, v in c.items() if v > 1])
# EC-009 datas
c = Counter()
for r in P:
    if r['data'] and r['fase'] not in ('Primeira fase',):
        c[(r['temporada'], r['fase'], frozenset((r['mandante'], r['visitante'])), r['data'])] += 1
print('EC-009 ida/volta mesma data', [(k[0], k[1], sorted(k[2]), k[3]) for k, v in c.items() if v > 1])
for t in ['2014', '2022', '1998', '2005 Apertura']:
    print('   ', t, [(r['fase'], r['data'], r['rodada'], r['mandante'], r['visitante'], r['fonte_id'][-14:]) for r in P if r['temporada'] == t and r['fase'] in ('Final', 'Quartas de final', 'Semifinal')][:8])
print('EC-010', [(r['fase'], r['data'], r['rodada']) for r in P if r['temporada'] == '1997' and 'rebaix' in r['fase'].lower()][:14])
print('EC-011', [(r['data'], r['gols_mandante'], r['gols_visitante'], r['observacao'][:50]) for r in P if r['temporada'] == '2005 Apertura' and r['mandante'] == 'Emelec' and r['visitante'] == 'LDU de Quito'])
print('EC-012', [(r['mandante'], r['gols_mandante'], r['gols_visitante'], r['visitante'], r['resultado_especial'], r['observacao'][:60]) for r in P if r['temporada'] == '1965' and 'Aucas' in (r['mandante'], r['visitante'])])
ids = [r['id'] for r in P if r['temporada'] == '2007' and r['mandante'] == 'LDU de Quito' and r['visitante'] == 'Deportivo Cuenca' and r['gols_mandante'] == '4']
print('EC-013', ids, [(g['clube'], g['jogador'], g['minuto']) for g in G if g['partida_id'] in ids])
for t in ['1988', '1996', '1999']: print('EC-014', t, [(a['jogador'], a['gols']) for a in A if a['temporada'] == t], S[t]['artof'][:1])
for t in ['1983', '1984', '1986', '1989', '1990', '1991', '1992', '1994', '1995', '1997']:
    fs = sorted([f for f in F if f['temporada'] == t], key=lambda f: int(f['ordem']))
    first = {f['fase']: min((r['data'] for r in P if r['temporada'] == t and r['fase'] == f['fase'] and r['data']), default='') for f in fs}
    print('EC-016', t, [(f['fase'], first[f['fase']]) for f in fs])
print('EC-017', [(r['temporada'], r['fase'], r['data'], r['mandante'], r['visitante']) for r in P if (r['temporada'] == '2006' and r['mandante'] == 'Barcelona de Guayaquil' and r['visitante'] == 'LDU de Quito') or (r['temporada'] == '1988' and r['data'] == '1988-04-20')])
print('EC-024', [(r['data'], r['mandante'], r['gols_mandante'], r['gols_visitante'], r['visitante']) for r in P if r['temporada'] == '1969' and r['visitante'] == 'LDU de Quito' and r['gols_visitante'] == '11'], d['CUR']['jogos'].get('goleada'), d['CUR']['jogos'].get('fora'))
