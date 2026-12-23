"""Revisão NCLC (23/12/2026): artigos da Wikipédia de "Coupe de Calédonie <ano>" (data, sede e público das finais). Só cache.
Uso (raiz): python -I revisao/NCLC/baixar_de.py"""
import sys, urllib.parse
sys.path.insert(0, 'revisao/FIJC')
from baixar import pegar
anos = [1954] + list(range(1956, 2024)) + [2025, 2026]
for a in anos:
    t = f'Coupe de Calédonie {a}'
    if a == 1981:
        pass
    u = 'https://de.wikipedia.org/w/api.php?action=parse&format=json&formatversion=2&redirects=1&prop=wikitext&page=' + urllib.parse.quote(t)
    print(a, pegar('NCLC', f'de_{a}.json', u))
