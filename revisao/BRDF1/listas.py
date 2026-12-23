"""Listas de campeão e vice de fontes que a coleta não usou: Bola n@ Área (almanaque) e Campeões do Futebol
(história do futebol do estado). Grava revisao/<PREFIXO>/listas.json. Uso: python -I revisao/BRDF1/listas.py"""
import glob, html, json, re, os
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
P = {'bra-df-1': ('BRDF1', 'df', 'brasilia.html'), 'bra-ms-1': ('BRMS1', 'ms', 'mato_grosso_do_sul.html'),
     'bra-rr-1': ('BRRR1', 'rr', 'roraima.html'), 'bra-ro-1': ('BRRO1', 'ro', 'rondonia.html')}


def celulas(tr):
    tds = [html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x))).strip() for x in re.split(r'<t[dh][^>]*>', tr)[1:]]
    return [x for x in tds]


def tabela(t):
    out = {}
    for tr in re.split(r'<tr', t, flags=re.I):
        c = [x for x in celulas(tr) if x != '']
        if len(c) >= 2 and re.fullmatch(r'\d{4}\s*(\(.*\))?', c[0]):
            out.setdefault(c[0], []).append(c[1:])
    return out


for slug, (pref, uf, cf) in P.items():
    cache = RAIZ / 'data' / 'cache' / 'revisao' / pref
    b = glob.glob(str(cache / f'*estaduais_{uf}_ranking*'))[0]
    bola = tabela(open(b, encoding='cp1252', errors='replace').read())
    c = glob.glob(str(cache / f'*br_{cf}_*'))[0]
    cdf = tabela(open(c, encoding='utf-8', errors='replace').read())
    json.dump({'bola': bola, 'cdf': cdf, 'url_bola': f'https://www.bolanaarea.com/estaduais_{uf}_ranking.htm',
               'url_cdf': f'https://www.campeoesdofutebol.com.br/{cf}'},
              open(RAIZ / 'revisao' / pref / 'listas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(slug, 'bola', len(bola), 'cdf', len(cdf), list(cdf.items())[:3], list(bola.items())[:2])
