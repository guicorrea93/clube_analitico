"""Revisão UKR1: baixa o HTML (API parse, prop=text) das páginas de temporada da Wikipédia ucraniana
("Чемпіонат України з футболу AAAA—AAAA: вища ліга / Прем'єр-ліга"). Uso (raiz): python -I revisao/UKR1/baixar_ukwiki.py
Cache: data/cache/revisao/UKR1/ukwiki_<temporada>.json"""
import sys, urllib.parse
sys.path.insert(0, 'revisao/UKR1')
from baixar import baixar
sys.stdout.reconfigure(encoding='utf-8')
temps = ['1992'] + [f'{a}/{(a + 1) % 100:02d}' for a in range(1992, 2026)]
for t in temps:
    if t == '1992':
        pg = 'Чемпіонат України з футболу 1992: вища ліга'
    else:
        a = int(t[:4])
        pg = f"Чемпіонат України з футболу {a}—{a + 1}: " + ('вища ліга' if a < 2008 else "Прем'єр-ліга")
    url = 'https://uk.wikipedia.org/w/api.php?action=parse&page=' + urllib.parse.quote(pg) + '&prop=text&format=json&redirects=1'
    r = baixar(f"ukwiki_{t.replace('/', '-')}.json", url, minimo=3000)
    print(t, len(r) if r else None, flush=True)
