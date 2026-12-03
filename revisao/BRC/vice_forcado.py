"""Edições em que o vice do pacote está em 2º na classificação com menos pontos que alguém abaixo dele.
Mostra as fases da edição e o vice de Futebol Nacional e Wikipédia en (podio_fontes). Uso: python -I revisao/BRC/vice_forcado.py"""
import sys, os, collections, json
sys.path.insert(0, os.path.dirname(__file__))
from base import pacote, SLUGS
from podio_fontes import wiki_en, fn, UF

for slug in SLUGS:
    uf, nome = UF[slug]
    en = wiki_en(nome)
    f = {r['temporada']: r['vice'] for r in fn if r['uf'] == uf and r['competicao'].startswith('Campeonato')}
    cf = pacote(slug, 'classificacao_final.csv')
    fases = collections.defaultdict(list)
    for x in pacote(slug, 'fases.csv'):
        fases[x['temporada']].append(x['fase'])
    ed = {e['temporada']: e for e in pacote(slug, 'edicoes.csv')}
    pt = pacote(slug, 'partidas.csv')
    por = collections.defaultdict(list)
    for r in cf:
        por[r['temporada']].append(r)
    print('==', slug)
    for t, rs in por.items():
        rs.sort(key=lambda r: int(r['posicao']))
        if len(rs) < 3:
            continue
        v = rs[1]
        mais = [r for r in rs[2:] if r['pontos'] and v['pontos'] and int(r['pontos']) > int(v['pontos'])]
        if mais:
            # o vice jogou a última fase do campeonato?
            ult = fases[t][-1] if fases[t] else ''
            jog_ult = {c for p in pt if p['temporada'] == t and p['fase'] == ult for c in (p['mandante'], p['visitante'])}
            print('  %s vice %s (%s pts, %s) > abaixo: %s | fases %s | vice na última fase "%s": %s | FN %s | en %s' % (
                t, v['clube'], v['pontos'], v['jogos'], [(r['clube'], r['pontos']) for r in mais[:3]], fases[t], ult,
                v['clube'] in jog_ult, f.get(t), en.get(t, ('', ''))[1]))
