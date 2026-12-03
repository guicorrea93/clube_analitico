# conferências em lote do col-1 (CO-004 a CO-021)
from base import *
from collections import Counter, defaultdict
P = pac('col-1', 'partidas'); F = pac('col-1', 'fases'); C = pac('col-1', 'classificacao_final'); G = pac('col-1', 'gols'); A = pac('col-1', 'artilheiros'); E = pac('col-1', 'edicoes')
d = site('col-1'); S = {x['id']: x for x in d['EDS']}
nj = Counter(r['temporada'] for r in P)
print('CO-004 jogos:', {t: (nj[t], S[t]['j']) for t in ['1955','1958','1959','1960','1961','1963','1966']})
for t in ['1960','1963','1966']:
    jc = Counter(); [jc.update([r['mandante'], r['visitante']]) for r in P if r['temporada']==t]
    print('   J por clube', t, sorted(set(jc.values())))
print('CO-005 1964:', nj['1964'], S['1964']['j'], 'J clubes', sorted({int(r['jogos']) for r in C if r['temporada']=='1964'}))
print('CO-006:', {t: (nj[t], len([r for r in C if r['temporada']==t])) for t in ['1976','1986','1988','1989']})
print('   1976 Hexagonal:', Counter(r['fase'] for r in P if r['temporada']=='1976'))
print('   1976 vice/edicao:', [(e['campeao'], e['vice']) for e in E if e['temporada']=='1976'])
reb = defaultdict(list)
for r in C:
    if r['situacao']=='rebaixado': reb[r['temporada']].append(r['clube'])
print('CO-007 rebaixados:', sum(len(v) for v in reb.values()), {t: v for t, v in reb.items() if t[:4] in ('1996','1997','2011','2021','2024','2025')})
# CO-008 mata-mata mesmo dia
c = Counter()
for r in P:
    if r['data'] and r['fase'] not in ('Primeira fase',):
        c[(r['temporada'], r['fase'], frozenset((r['mandante'], r['visitante'])), r['data'])] += 1
mm = [(k[0], k[1], sorted(k[2]), k[3]) for k, v in c.items() if v > 1 and ('Final' in k[1] or 'Semi' in k[1] or 'Quartas' in k[1])]
print('CO-008 ida/volta mesma data:', len(mm), mm[:6])
cc = Counter()
for r in P:
    if r['data']: cc[(r['data'], r['mandante'])] += 1; cc[(r['data'], r['visitante'])] += 1
print('   clube 2 jogos no mesmo dia:', sum(1 for v in cc.values() if v > 1))
print('   2024 Fi final:', [(r['data'], r['mandante'], r['visitante'], r['rodada']) for r in P if r['temporada']=='2024 Finalización' and r['fase']=='Final'])
print('   2014 Ap:', [(r['fase'], r['data'], r['rodada']) for r in P if r['temporada']=='2014 Apertura' and r['fase']!='Primeira fase'][:8])
print('CO-009:', [(r['data'], r['hora'], r['publico'], r['mandante'], r['gols_mandante'], r['gols_visitante'], r['visitante'], r['fonte_id']) for r in P if r['temporada']=='2025 Finalización' and r['fase']=='Final'])
print('CO-010:', [(r['temporada'], r['fase'], r['data'], r['mandante'], r['visitante']) for r in P if (r['temporada']=='1957' and r['fase'] in ('Final',)) or (r['temporada']=='1971' and 'Desempate' in r['fase'])])
print('CO-011 tipos:', Counter((f['fase'], f['tipo']) for f in F if any(x in f['fase'] for x in ('Finaliz','Quadrang','Hexag','Octog'))))
print('CO-012 grupos quadrangulares:', Counter(r['grupo'] for r in P if 'Quadrangul' in r['fase']), '1ª fase 2002+ com grupo:', sum(1 for r in P if r['fase']=='Primeira fase' and r['grupo'] and r['temporada'][:4]>='2002'))
print('   1989/1995-96/1999 grupos:', {t: Counter(r['grupo'] for r in P if r['temporada']==t and 'Quadrang' in r['fase']) for t in ['1989','1995/96','1999']})
print('   site 2002 Ap disputa:', S['2002 Apertura']['disputa'])
print('CO-013 1957 fases:', Counter((r['fase'], r['grupo'], r['resultado_especial']) for r in P if r['temporada']=='1957'))
print('CO-014:', [(t, [(f['fase'], f['tipo']) for f in F if f['temporada']==t and f['fase'] not in ('Apertura','Finalización')]) for t in ['1974','1976','1979','1980','1982','1999']])
