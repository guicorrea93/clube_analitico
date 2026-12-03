"""Campeão e vice: pacote x Futebol Nacional (resumo da competição). Uso: python -I revisao/BRC/compara_podio.py"""
import json, re, sys, os, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote

UF = {'bra-al-1': 'AL', 'bra-pa-1': 'PA', 'bra-mt-1': 'MT', 'bra-am-1': 'AM'}
fn = json.load(open(os.path.join(os.path.dirname(__file__), 'fn_resumo.json'), encoding='utf-8'))


def ch(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'-(al|pa|mt|am|ms|pe|rj|sp)\b', '', s)
    s = re.sub(r'\(.*?\)', '', s)
    return re.sub(r'[^a-z0-9]', '', s)


def igual(a, b):
    a, b = ch(a), ch(b)
    return a == b or (a and b and (a in b or b in a))


for slug, uf in UF.items():
    ed = {e['temporada']: e for e in pacote(slug, 'edicoes.csv')}
    f = {r['temporada']: r for r in fn if r['uf'] == uf and r['competicao'].startswith('Campeonato')}
    print('==', slug, 'pacote', len(ed), 'FN', len(f))
    for t in sorted(set(ed) | set(f), key=lambda x: (x[:4], x)):
        e, r = ed.get(t), f.get(t)
        if not e:
            print('  só FN', t, r['campeao'], '|', r['vice'], '|', r['status']); continue
        if not r:
            print('  só pacote', t, e['campeao'], '|', e['vice']); continue
        cc = igual(e['campeao'], r['campeao']) or (e['co_campeao'] and igual(e['co_campeao'], r['campeao']))
        vv = igual(e['vice'], r['vice'])
        if not cc or not vv:
            print('  %s %s pacote: %s | %s%s   FN: %s | %s   [%s]' % ('CAMP' if not cc else 'vice', t, e['campeao'], e['vice'],
                  (' (co ' + e['co_campeao'] + ')') if e['co_campeao'] else '', r['campeao'], r['vice'], r['status']))
