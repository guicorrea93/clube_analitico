from base import *
from collections import Counter, defaultdict
P = pac('col-1', 'partidas'); C = pac('col-1', 'classificacao_final'); G = pac('col-1', 'gols'); A = pac('col-1', 'artilheiros')
d = site('col-1'); S = {x['id']: x for x in d['EDS']}
def j(t, m, v): return [(r['fase'], r['gols_mandante'] + '-' + r['gols_visitante'], r['fonte_id'][:30]) for r in P if r['temporada'] == t and r['mandante'] == m and r['visitante'] == v]
for t, m, v in [('1948','Junior de Barranquilla','Universidad'),('1948','Universidad','Junior de Barranquilla'),('1949','Independiente Santa Fe','Independiente Medellín'),('1949','Independiente Medellín','Independiente Santa Fe'),('1949','América de Cali','Boca Juniors de Cali'),('1949','América de Cali','Deportivo Cali'),('1949','Deportivo Cali','Universidad'),('1949','Deportivo Barranquilla','Once Caldas'),('1974','Deportivo Cali','América de Cali'),('1977','Atlético Nacional','Deportivo Cali'),('1979','Deportivo Cali','Unión Magdalena'),('2001','América de Cali','Once Caldas'),('2005 Finalización','América de Cali','Once Caldas'),('2006 Apertura','Envigado','Deportivo Pereira'),('2006 Apertura','Millonarios','Cúcuta Deportivo'),('2007 Finalización','Atlético Nacional','América de Cali'),('2010 Apertura','Deportivo Pereira','Deportivo Cali'),('2018 Finalización','Independiente Medellín','Deportes Tolima')]:
    print('CO-015', t, m, 'x', v, j(t, m, v))
print('clubes 1948:', sorted({r['clube'] for r in C if r['temporada']=='1948'}))
print('CO-016 ajustes 1983-1999:', [(r['temporada'], r['clube'], r['ajuste_pontos'], r['observacao'][:50]) for r in C if r['temporada'][:4] in ('1983','1984','1990','1993','1998') and r['posicao'] in ('1','2')][:10])
print('   1995 Cortuluá aj:', [(r['clube'], r['ajuste_pontos']) for r in C if r['temporada']=='1995' and r['ajuste_pontos'] not in ('0','')])
for t in ['1971','1977','1978','2008 Apertura','2009 Apertura','2010 Apertura','2011 Apertura','2011 Finalización','2013 Apertura','2013 Finalización','2014 Finalización','2015 Apertura','2015 Finalización','2016 Apertura','2017 Apertura','2017 Finalización','2018 Apertura','2018 Finalización','2019 Apertura','2024 Apertura','2024 Finalización']:
    print('CO-017', t, [(a['jogador'], a['clube'], a['gols'], a['fonte'][:25]) for a in A if a['temporada']==t], 'site', S[t]['artof'][:2])
idp = {r['id']: r for r in P}
cnt = Counter()
for g in G:
    r = idp[g['partida_id']]; cnt[(g['partida_id'], g['clube'])] += 1
bad = [(k, v) for k, v in cnt.items() if v > int((idp[k[0]]['gols_mandante'] if k[1]==idp[k[0]]['mandante'] else idp[k[0]]['gols_visitante']) or 0)]
print('CO-018 gols com autor > placar:', len(bad), bad[:5])
for t in ['1952','1955','1957','1960','1961','1963','1968','1970','1975','1980','1985','1988']:
    tt=[r for r in P if r['temporada']==t]; print('CO-020', t, sum(1 for r in tt if r['data']), '/', len(tt))
print('CO-021 abd:', [(r['temporada'], r['mandante'], r['visitante'], r['resultado_especial'], r['data']) for r in P if r['resultado_especial'] in ('abd',) or 'abandon' in r['observacao'].lower()][:10])
for t, m, v in [('2008 Apertura','Independiente Medellín','Boyacá Chicó'),('2013 Finalización','Once Caldas','Millonarios')]:
    print('   ', t, [(r['data'], r['gols_mandante'], r['gols_visitante'], r['resultado_especial'], r['observacao'][:60]) for r in P if r['temporada']==t and {r['mandante'], r['visitante']}=={m, v}])
