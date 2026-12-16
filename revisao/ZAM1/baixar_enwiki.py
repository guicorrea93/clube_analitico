"""Revisão ZAM1: baixa o wikitexto (API) dos artigos de temporada da Wikipédia en (2014 a 2025-26; os outros não existem,
consulta de 16/12). Cache data/cache/revisao/ZAM1/en_<temporada>.json. Uso (raiz): python -I revisao/ZAM1/baixar_enwiki.py"""
import sys, urllib.parse
sys.path.insert(0, 'revisao/ZAM1')
from baixar import pegar
TEMPS = ['2014', '2015', '2016', '2017', '2018', '2019', '2019/20', '2020/21', '2021/22', '2022/23', '2023/24', '2024/25', '2025/26']
for t in TEMPS:
    tit = (t.replace('/', '–' + '') if '/' not in t else t[:4] + '–' + t[5:]) + ' Zambia Super League'
    d = pegar('https://en.wikipedia.org/w/api.php?action=parse&prop=wikitext&format=json&page=' + urllib.parse.quote(tit),
              'en_' + t.replace('/', '-') + '.json')
    print(t, tit, len(d) if d else None, flush=True)
