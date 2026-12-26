"""Revisão BLR1: baixa o HTML (API parse, prop=text) da Wikipédia russa: a página da liga e as de temporada
("Чемпионат Белоруссии по футболу 1992", "... 1992/1993", "... 1995 (осень)"?). Uso (raiz): python -I revisao/BLR1/baixar_ruwiki.py
Cache: data/cache/revisao/BLR1/ruwiki_<temporada>.json"""
import sys, urllib.parse
sys.path.insert(0, 'revisao/BLR1')
from baixar import baixar
sys.stdout.reconfigure(encoding='utf-8')
pags = {'liga': 'Чемпионат Белоруссии по футболу', 'artilheiros': 'Список лучших бомбардиров чемпионата Белоруссии по футболу'}
pags['1992'] = 'Чемпионат Белоруссии по футболу 1992'
for a in (1992, 1993, 1994):
    pags[f'{a}-{(a + 1) % 100:02d}'] = f'Чемпионат Белоруссии по футболу {a}/{a + 1}'
pags['1995'] = 'Чемпионат Белоруссии по футболу 1995'
for a in range(1996, 2027):
    pags[str(a)] = f'Чемпионат Белоруссии по футболу {a}'
for k, pg in pags.items():
    url = 'https://ru.wikipedia.org/w/api.php?action=parse&page=' + urllib.parse.quote(pg) + '&prop=text&format=json&redirects=1'
    r = baixar(f'ruwiki_{k}.json', url, minimo=3000)
    print(k, len(r) if r else None, flush=True)
