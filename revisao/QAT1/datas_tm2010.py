"""Revisão QAT1 (26/12/2026): datas e placares de 2010/11 do pacote da qat-1 (pasta extraída do commit 084313d39) x o
calendário do transfermarkt (gesamtspielplan QSL saison_id 2010, data/cache/revisao/QAT1/tm_plan_2010.html; a coleta usou o
qsl.qa para as datas desta temporada e o transfermarkt só de 2011/12 em diante).
Uso (raiz): python -I revisao/QAT1/datas_tm2010.py <pasta do pacote>"""
import csv, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'revisao/QAT1')
from comparar_enwiki import clube
P = sys.argv[1].rstrip('/') + '/'
t = open('data/cache/revisao/QAT1/tm_plan_2010.html', encoding='utf-8', errors='replace').read()
tm = []; data = None
for r in re.findall(r'<tr[^>]*>(.*?)</tr>', t, re.S):
    c = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|&nbsp;|\(\d+\.\)', ' ', x)).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
    if len(c) < 7:
        continue
    m = re.search(r'(\d\d)/(\d\d)/(\d\d)', c[0])
    if m:
        data = f'20{m.group(3)}-{m.group(2)}-{m.group(1)}'
    p = re.search(r'(\d+):(\d+)', c[4])
    if p and data:
        tm.append((data, clube(c[2]), clube(c[6]), p.group(1), p.group(2)))
pk = [j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')) if j['temporada'] == '2010/11' and j['fase'] == 'Liga']
c = Counter(); ex = []
for d, m, v, gm, gv in tm:
    l = [j for j in pk if (j['mandante'], j['visitante']) == (m, v)]
    if not l:
        c['par não achado'] += 1; ex.append(('par', d, m, v)); continue
    j = l[0]
    c['placar ' + ('igual' if (j['gols_mandante'], j['gols_visitante']) == (gm, gv) else 'dif')] += 1
    q = 'qsl.qa' in j['observacao'] or True
    if j['data'] == d:
        c['data igual'] += 1
    else:
        c['data dif'] += 1; ex.append((j['id'], m, v, 'pacote', j['data'], 'tm', d, j['observacao'][:70]))
print('transfermarkt 2010/11:', len(tm), 'jogos;', dict(c))
for x in ex:
    print('   ', x)
