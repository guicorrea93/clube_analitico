"""Jogos do pacote que não aparecem no painel (sem placar) e vices do painel diferentes do pacote."""
import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote, painel, SLUGS
for slug in SLUGS:
    pt = pacote(slug, 'partidas.csv')
    sem = [p for p in pt if p['gols_mandante'] == '' or p['gols_visitante'] == '']
    c = collections.Counter((p['temporada'], p['resultado_especial']) for p in sem)
    print('==', slug, len(sem), dict(c))
    for p in sem[:200]:
        if p['temporada'] in ('2025','1938','1983','2002','1998','1999','1976','1980','1996','1977','1979','1984','1990','1991','1995','2001','2006','2008','2010','1963','1969','1978','1981','1982','1994'):
            print('   ', p['temporada'], p['fase'], p['data'], p['mandante'], 'x', p['visitante'], p['resultado_especial'], '|', p['observacao'][:120])
