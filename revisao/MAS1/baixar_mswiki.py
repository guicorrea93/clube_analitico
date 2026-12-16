"""Revisão MAS1: baixa da Wikipédia em malaio (fonte que a coleta não usou) os artigos das temporadas da Liga Super
(2004 em diante) e tenta os das eras antigas. Cache data/cache/revisao/MAS1/ms_<título>.json (API parse, wikitext).
Uso (raiz): python -I revisao/MAS1/baixar_mswiki.py"""
import json, sys, urllib.parse
sys.path.insert(0, 'revisao/MAS1')
from baixar import pegar

ANOS = ['2004', '2005', '2005–06', '2006–07', '2007–08', '2009', '2010', '2011', '2012', '2013', '2014', '2015', '2016',
        '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024–25', '2025–26']
ANTIGOS = [f'Liga Perdana 1 {a}' for a in range(1998, 2004)] + [f'Liga Perdana {a}' for a in range(1994, 1998)] + \
          [f'Liga Semi-Pro {a}' for a in range(1989, 1994)] + [f'Liga Malaysia {a}' for a in range(1982, 1989)]


def ms(titulo):
    nome = 'ms_' + titulo.replace(' ', '_').replace('–', '-') + '.json'
    u = 'https://ms.wikipedia.org/w/api.php?action=parse&format=json&prop=wikitext&redirects=1&page=' + urllib.parse.quote(titulo)
    d = pegar(u, nome)
    j = json.loads(d) if d else {'error': 'falhou'}
    return j


if __name__ == '__main__':
    for a in ANOS:
        tents = [f'Liga Super Malaysia {a}']
        if '–' in a:
            tents += [f'Liga Super Malaysia {a.replace("–", "-")}', f'Super League Malaysia {a.replace("–", "-")}']
        for t in tents:
            j = ms(t)
            if 'error' not in j:
                print(a, t, '->', j['parse']['title'], len(j['parse']['wikitext']['*']), flush=True)
                break
        else:
            print(a, 'não achou', flush=True)
    for t in ANTIGOS:
        j = ms(t)
        print(t, 'erro' if 'error' in j else (j['parse']['title'], len(j['parse']['wikitext']['*'])), flush=True)
