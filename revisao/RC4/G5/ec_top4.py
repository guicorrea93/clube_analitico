# EC-001/002/003: compara 1º-4º do pacote (= banco = site) com o Historial da Wikipédia es (revisao/EC/historial_es.tsv)
import csv
from base import *
MAP = {'Barcelona': 'Barcelona de Guayaquil', 'Liga de Quito': 'LDU de Quito', 'Universidad Católica': 'Universidad Católica de Quito',
       'Liga de Portoviejo': 'LDU de Portoviejo', 'Liga de Loja': 'LDU de Loja', 'Valdez': 'Valdez SC', 'Liga de Cuenca': 'LDU de Cuenca'}
C = pac('ecu-1', 'classificacao_final')
top = {}
for r in C: top.setdefault(r['temporada'], {})[int(r['posicao'])] = r['clube']
d = site('ecu-1'); ED = {}
for x in d['ED']: ED[str(x['ano']) + (' ' + x['comp'] if x['comp'] else '')] = x
rows = list(csv.reader(open(os.path.join(RAIZ, 'revisao/EC/historial_es.tsv'), encoding='utf-8'), delimiter='\t'))
dif = []; n = 0
for r in rows:
    t = r[0]
    if t not in top or len(r) < 5: continue
    n += 1
    for pos in (1, 2, 3, 4):
        es = MAP.get(r[pos], r[pos])
        if es and top[t].get(pos) != es: dif.append((t, pos, 'es', es, 'pacote', top[t].get(pos)))
print(n, 'edições comparadas;', len(dif), 'posições 1-4 diferentes')
for x in dif: print(' ', x)
