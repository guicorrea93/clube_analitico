"""Revisão ARM1/AZE1/MDA1 (25/12/2026): baixa o wikitexto (action=raw) das páginas de temporada da Wikipédia russa,
pelos links da página principal da liga (já no cache). Uso (raiz): python -I revisao/ARM1/baixar_ru.py <PREFIXO>"""
import re, sys, urllib.parse
sys.path.insert(0, 'revisao/ARM1')
from baixar import baixar

CONF = {'ARM1': ('ruwiki_arm.html', 'Чемпионат_Армении_по_футболу_'),
        'AZE1': ('ruwiki_aze.html', 'Чемпионат_Азербайджана_по_футболу_'),
        'MDA1': ('ruwiki_mda.html', 'Чемпионат_Молдавии_по_футболу_|Чемпионат_Молдовы_по_футболу_|Национальный_дивизион_Молдавии_по_футболу_')}
P = sys.argv[1]
f, pat = CONF[P]
s = open(f'data/cache/revisao/{P}/{f}', encoding='utf-8').read()
hs = sorted(set(urllib.parse.unquote(h).split('/wiki/')[-1] for h in re.findall(r'href="([^"]*)"', s)))
hs = [(h, p) for h in hs for p in pat.split('|') if h.startswith(p) and re.fullmatch(r'\d{4}(/\d{2,4}|[–-]\d{2,4})?', h[len(p):])]
for h, p in hs:
    suf = h[len(p):].replace('/', '-')
    url = 'https://ru.wikipedia.org/w/index.php?title=' + urllib.parse.quote(h) + '&action=raw'
    r = baixar(P, f'ru_s_{suf}.txt', url)
    print(suf, r)
