from base import *
from collections import Counter, defaultdict
P = pac('per-1', 'partidas'); C = pac('per-1', 'classificacao_final'); A = pac('per-1', 'artilheiros'); E = pac('per-1', 'edicoes'); F = pac('per-1', 'fases')
d = site('per-1'); S = {x['id']: x for x in d['EDS']}
print('PE-001', [(e['temporada'], e['vice']) for e in E if e['temporada'] in ('1918', '1921')], [x for x in d['ED'] if x['ano'] in (1918, 1921)])
c = Counter()
for r in P:
    if r['data'] and r['fase'] not in ('Primeira fase', 'Fase única'):
        c[(r['temporada'], r['fase'], frozenset((r['mandante'], r['visitante'])), r['data'])] += 1
print('PE-009 ida/volta mesma data:', [(k[0], k[1], sorted(k[2]), k[3]) for k, v in c.items() if v > 1])
for t, f in [('2023', 'Final'), ('2015', 'Semifinal'), ('2015', 'Final'), ('2011', 'Final'), ('2001', None)]:
    print('  ', t, [(r['fase'], r['data'], r['mandante'], r['visitante'], r['rodada']) for r in P if r['temporada'] == t and (r['fase'] == f or (f is None and ('Final' in r['fase'] or 'Desempate' in r['fase'])))])
print('PE-010', [(r['fase'], r['data'], r['mandante'], r['gols_mandante'], r['gols_visitante'], r['visitante']) for r in P if r['temporada'] == '1990' and (r['data'] < '1990-04' or r['data'] > '1990-12-31' or 'Final' in r['fase'])])
print('PE-011', {t: Counter((r['fase'], r['grupo']) for r in P if r['temporada'] == t) for t in ['1987', '1988']})
print('   playoff 1987', [(r['fase'], r['data'], r['mandante'], r['visitante']) for r in P if r['temporada'] == '1987' and 'playoff' in (r['fase'] + r['observacao']).lower() or (r['temporada'] == '1987' and r['mandante'] == 'Universitario' and r['visitante'] == 'Unión Huaral')])
print('PE-012', Counter(r['fase'] for r in P if r['temporada'] == '1988' and r['data'] >= '1988-12'))
for t in ['2017', '2018']:
    print('PE-013', t, [(r['fase'], r['data'], r['mandante'], r['visitante']) for r in P if r['temporada'] == t and 'Final' in r['fase']])
print('PE-015', [(a['jogador'], a['clube'], a['gols']) for a in A if a['temporada'] == '1996'], S['1996']['artof'][:2])
for t in ['1934', '1977', '1980', '1981', '1986', '1987', '1988']:
    print('PE-016', t, [(a['jogador'], a['gols']) for a in A if a['temporada'] == t])
for t, m, v in [('1932', 'Ciclista Lima', 'Sporting Tabaco'), ('1933', 'Sportivo Unión', 'Sportivo Tarapacá Ferrocarril'), ('1941', 'Telmo Carbajo', 'Atlético Chalaco'), ('1975', 'Melgar', 'Alianza Lima'), ('1981', 'Atlético Torino', 'Melgar'), ('1995', 'Deportivo San Agustín', 'Alianza Lima'), ('1999', 'Juan Aurich', 'Alianza Atlético'), ('2000', 'Deportivo Wanka', 'Alianza Lima'), ('2000', 'Deportivo Wanka', 'Universitario'), ('2004', 'Cienciano', 'Universitario')]:
    print('PE-017', t, m, v, [(r['fase'], r['gols_mandante'] + '-' + r['gols_visitante'], r['resultado_especial'], r['observacao'][:60]) for r in P if r['temporada'] == t and r['mandante'] == m and r['visitante'] == v])
print('PE-018', [(r['clube'], r['pontos'], r['ajuste_pontos'], r['observacao'][:80]) for r in C if r['temporada'] == '2022' and r['clube'] in ('Alianza Lima', 'Ayacucho', 'César Vallejo')])
for t in [str(y) for y in range(1912, 1922)]:
    rs = [r for r in C if r['temporada'] == t]
    print('PE-019', t, len(rs), [(r['posicao'], r['clube'], r['pontos'], r['jogos']) for r in rs[:4]], 'site tab', len(S[t]['tab']))
cl = {r['clube']: r for r in pac('per-1', 'clubes')}
print('PE-021', {k: cl['Sporting Tabaco'][k] for k in ('regiao', 'cidade')}, 'PE-022', {k: cl['Deportivo Bancos'][k] for k in ('regiao', 'cidade')})
print('PE-018 ed', [e['observacao'][:200] for e in E if e['temporada']=='2022'])
