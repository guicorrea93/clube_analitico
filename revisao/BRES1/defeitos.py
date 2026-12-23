"""Defeitos conhecidos da coleta Brasil procurados no pacote: (1) série de ida e volta com um jogo só (RC5-002 a 004);
(2) jogos que vieram só do ogol (junção trazendo jogo cancelado, BRAL1-003/RC5-019); (3) o mesmo jogo (data, clubes,
placar) em duas temporadas (BRPA1-002/003); (4) data em ano diferente do da edição em mais de 1 ano.
Uso (raiz): python -I revisao/BRES1/defeitos.py <slug>"""
import collections, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import pacote

SLUG = sys.argv[1]
fs = {(f['temporada'], f['fase']): f for f in pacote(SLUG, 'fases.csv')}
pj = pacote(SLUG, 'partidas.csv')
par = collections.defaultdict(list)
for p in pj:
    f = fs.get((p['temporada'], p['fase']))
    if f and f['formato_serie'] == 'ida_volta':
        par[(p['temporada'], p['fase'], frozenset((p['mandante'], p['visitante'])))].append(p)
for (t, fa, cl), js in sorted(par.items(), key=lambda x: x[0][0]):
    if len(js) == 1:
        p = js[0]
        print('IDA_SEM_VOLTA\t%s\t%s\t%s %s %s x %s %s %s' % (t, fa, p['data'], p['mandante'], p['gols_mandante'], p['gols_visitante'], p['visitante'], p['resultado_especial']))
for p in pj:
    if p['fonte'].strip().lower() == 'ogol':
        print('SO_OGOL\t%s\t%s\t%s %s %s x %s %s\t%s' % (p['temporada'], p['fase'], p['data'], p['mandante'], p['gols_mandante'], p['gols_visitante'], p['visitante'], p['observacao'][:100]))
vist = collections.defaultdict(set)
for p in pj:
    if p['data']:
        vist[(p['data'], frozenset((p['mandante'], p['visitante'])))].add(p['temporada'])
for (d, cl), ts in vist.items():
    if len(ts) > 1:
        print('EM_DUAS_TEMPORADAS\t%s\t%s\t%s' % (d, ' x '.join(sorted(cl)), sorted(ts)))
