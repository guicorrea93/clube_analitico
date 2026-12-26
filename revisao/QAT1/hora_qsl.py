"""Revisão QAT1 (26/12/2026): hora e data do pacote da qat-1 (pasta extraída do commit 084313d39) x os jogos do site da
liga (qsl.qa, rodada a rodada, 2010/11 e 2011/12, data/coleta/qat-1/qsl/jogos_<fim>.json; a hora no qsl.qa é a local).
Uso (raiz): python -I revisao/QAT1/hora_qsl.py <pasta do pacote>"""
import csv, json, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'revisao/QAT1')
from comparar_enwiki import clube
P = sys.argv[1].rstrip('/') + '/'
pk = {}
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pk.setdefault((j['temporada'], j['mandante'], j['visitante']), []).append(j)
for fim in (2011, 2012):
    t = f'{fim-1}/{str(fim)[2:]}'
    c = Counter(); ex = []
    for q in json.load(open(f'data/coleta/qat-1/qsl/jogos_{fim}.json', encoding='utf-8')):
        m, v = clube(q['mandante']), clube(q['visitante'])
        l = pk.get((t, m, v)) or []
        if not l:
            c['par não achado'] += 1; ex.append(('par', m, v, q['data'])); continue
        j = min(l, key=lambda j: abs(int(j['data'].replace('-', '') or 0) - int(q['data'].replace('-', ''))))
        c['placar ' + ('igual' if (j['gols_mandante'], j['gols_visitante']) == (str(q['gm']), str(q['gv'])) else 'dif')] += 1
        c['data ' + ('igual' if j['data'] == q['data'] else 'dif')] += 1
        if not j['hora']:
            c['hora vazia no pacote'] += 1
        elif j['hora'][:5] == q['hora'][:5]:
            c['hora igual'] += 1
        else:
            c['hora dif'] += 1; ex.append(('hora', j['id'], m, v, j['data'], j['hora'], q['data'], q['hora']))
        if j['data'] != q['data']:
            ex.append(('data', j['id'], m, v, j['data'], q['data'], j['observacao'][:60]))
    print(t, dict(c))
    for x in ex[:12]:
        print('   ', x)
