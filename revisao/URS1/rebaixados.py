"""Rebaixados do pacote x linhas vermelhas das tabelas da Wikipédia russa. Uso: python -I revisao/URS1/rebaixados.py urs-1|rus-1"""
import csv, json, os, sys, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruwiki import wikitext
from ru_tabelas import tabelas
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
P = 'URS1' if slug == 'urs-1' else 'RUS1'
tit = json.load(open(f'revisao/{P}/titulos_ruwiki.json', encoding='utf-8'))
ed = [e['temporada'] for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8'))]
if slug == 'urs-1': tit = [t for t in tit if t[0] >= '1936']
tt = dict(zip(ed, [x[1] for x in tit]))
m = {a: max(c, key=c.get) for a, c in json.load(open(f'revisao/{P}/mapa_artigos.json', encoding='utf-8')).items()}
cf = collections.defaultdict(list)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
VERM = re.compile(r'ff\s*c\s*c\s*c\s*c|ffcccc|fcc\b|ffc0c0|ffbbbb|ffaaaa|ff9999|ffdddd|fdd\b|ffe0e0|ffd0d0', re.I)
for i, t in enumerate(ed):
    tabs = [x for x in tabelas(wikitext(P, tt[t]) or '') if not any(k in x[0] for k in ('Потуров', 'гонка', 'Посещ'))]
    reb_ru = set()
    for sec, rows in tabs:
        for x in rows:
            if VERM.search(x['cor'] or ''):
                reb_ru.add(m.get(x['artigo'], x['nome']))
    reb_p = {r['clube'] for r in cf[t] if r['situacao'] == 'rebaixado'}
    prox = {r['clube'] for r in cf[ed[i + 1]]} if i + 1 < len(ed) else set()
    nao_prox = {r['clube'] for r in cf[t]} - prox if prox else set()
    marca = 'igual' if reb_ru == reb_p else 'DIFERE'
    print(f"{t}: {marca} | pacote {sorted(reb_p)} | ru vermelho {sorted(reb_ru)} | ausentes na seguinte {sorted(nao_prox)}")
