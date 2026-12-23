"""Artilheiros do pacote (artilheiros.csv, RSSSF) contra o Futebol Nacional (resumo da competição) e a Bola n@ Área
(ranking: Tocantinense e Amapaense). Por temporada: bate (mesmo jogador e gols numa 2ª fonte), difere, ou só o pacote.
Uso (raiz): python -I revisao/BRES1/artilheiros.py <slug>"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import pacote, ch, PREF, RAIZ, bola_artilheiros

SLUG = sys.argv[1]
fn = {r['temporada']: r['artilheiro'] for r in json.load(open(os.path.join(RAIZ, 'revisao', PREF[SLUG], 'fn_resumo.json'), encoding='utf-8'))
      if r['competicao'].startswith('Campeonato')}
bo = collections.defaultdict(list)
for ano, jog, clube, g in bola_artilheiros(SLUG):
    bo[ano].append((jog, g))
pa = collections.defaultdict(list)
for r in pacote(SLUG, 'artilheiros.csv'):
    pa[r['temporada']].append((r['jogador'], int(r['gols'] or 0), r['clube']))
cont = collections.Counter()
anos = sorted(set(pa) | {a for a, v in fn.items() if v and v != '-'} | set(bo))
for a in anos:
    p = pa.get(a, [])
    f = fn.get(a, '')
    f = '' if f in ('-', '') else f
    gf = re.search(r'(\d+)\s*(?:\(\d+\?\))?\s*gols?', f)
    gf = int(gf[1]) if gf else None
    b = bo.get(a, [])
    res = []
    for jog, g, clube in p:
        n = ch(jog)[:5]
        okf = bool(f) and n and n in ch(f) and gf == g
        okb = any(n and n in ch(x) and y == g for x, y in b)
        cont['linhas'] += 1
        cont['com 2ª fonte' if (okf or okb) else ('2ª fonte diverge' if (f or b) else 'só o pacote')] += 1
        res.append('%s (%s) %d%s' % (jog, clube, g, ' =FN' if okf else '') + (' =Bola' if okb else ''))
    if not p:
        cont['ano só na 2ª fonte'] += 1
    marca = '' if p and all('=' in r for r in res) else ' <<'
    print('%s\tpacote: %s\tFN: %s\tBola: %s%s' % (a, '; '.join(res) or '-', f or '-', '; '.join('%s %d' % x for x in b) or '-', marca))
print(dict(cont))
