"""Revisão AUS1: páginas da NSL no ozfootball.net (resultados, tabela, artilheiros de cada temporada; campeões e prêmios),
e o índice da A-League. Cache data/cache/revisao/AUS1/oz/<caminho com _>. Uso (raiz): python -I revisao/AUS1/baixar_oz.py"""
import re, sys
sys.path.insert(0, 'revisao/AUS1')
from baixar import pegar
idx = pegar('https://www.ozfootball.net/ark/NSL/NSL.shtml', 'oz_nsl.html').decode('latin-1')
links = sorted(set(re.findall(r'href="(ark/NSL/[^"]+)"', idx)))
links = [l for l in links if not re.search(r'Squads|Cup|ncup', l)] + ['ark/NSL2/AL.shtml']
for l in links:
    d = pegar('https://www.ozfootball.net/' + l, 'oz/' + l.replace('/', '_'))
    print(l, len(d) if d else None, flush=True)
