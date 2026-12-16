"""Revisão AUS1: rodadas e fase final do ozfootball de 1996/97 a 2000/01 (páginas RoundNN.html e Playoff.html), amostra para
conferir os jogos que o pacote tirou da RSSSF. Cache data/cache/revisao/AUS1/oz/. Uso (raiz): python -I revisao/AUS1/baixar_oz_rodadas.py"""
import re, sys
sys.path.insert(0, 'revisao/AUS1')
from baixar import pegar
for pasta in ('9697', '9798', '9899', '20002001'):
    idx = open(f'data/cache/revisao/AUS1/oz/ark_NSL_{pasta}_NSL.html', encoding='latin-1').read()
    for l in re.findall(r'(?i)href="((?:Round\d+|Playoff)\.html)"', idx):
        d = pegar(f'https://www.ozfootball.net/ark/NSL/{pasta}/{l}', f'oz/ark_NSL_{pasta}_{l}')
        print(pasta, l, len(d) if d else None, flush=True)
