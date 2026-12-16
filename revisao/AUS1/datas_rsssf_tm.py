"""Revisão AUS1: as datas que a coleta trocou (ogol -> RSSSF, obs "data da RSSSF (o ogol dá X)") contra o transfermarkt
(2005/06 a 2025/26). Saída: revisao/AUS1/datas_rsssf_tm.txt. Uso (raiz): python -I revisao/AUS1/datas_rsssf_tm.py"""
import csv, re, sys
from collections import Counter
sys.path.insert(0, 'revisao/AUS1')
import tm
from comparar_tm import NOME  # noqa (roda a comparação de novo, sem efeito no resultado)
P = [p for p in csv.DictReader(open('data/coleta/aus-1/pacote/partidas.csv', encoding='utf-8')) if 'data da RSSSF' in p['observacao']]
T = {}
for s in range(2005, 2026):
    for j in tm.ler(f'data/cache/revisao/AUS1/tm_{s}.html'):
        T.setdefault((f"{s}/{str(s+1)[2:]}", frozenset((NOME.get(j['m'], j['m']), NOME.get(j['v'], j['v'])))), []).append(j['data'])
out, c = [], Counter()
for p in P:
    og = re.search(r'o ogol dá (\d{4}-\d{2}-\d{2})', p['observacao']).group(1)
    ds = T.get((p['temporada'], frozenset((p['mandante'], p['visitante']))), [])
    if p['data'] in ds:
        k = 'tm = RSSSF (troca certa)'
    elif og in ds:
        k = 'tm = ogol (troca errada)'
    elif not ds:
        k = 'sem tm'
    else:
        k = 'tm diferente das duas'
    c[k] += 1
    out.append(f"{k}: {p['temporada']} {p['mandante']} x {p['visitante']} pacote {p['data']} ogol {og} tm {ds}")
out.append(str(dict(c)))
open('revisao/AUS1/datas_rsssf_tm.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
