"""Revisão SRI1 (02/01/2027; serve às 6 ligas do AS27): clube com 2 jogos no mesmo dia, jogo repetido (mesmo par, mesma
data), data fora do intervalo da temporada (ano_inicio..ano_fim+1) e jogo sem data sem nota. Lê o pacote extraído.
Uso: python -I revisao/SRI1/datas.py <pasta do pacote>"""
import csv, sys, re
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
js = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
dia = defaultdict(list); par = defaultdict(list); fora = []; semnota = Counter()
for j in js:
    if j['data']:
        for c in (j['mandante'], j['visitante']): dia[(j['data'], c)].append(j['id'])
        par[(j['data'], frozenset((j['mandante'], j['visitante'])))].append(j['id'])
        e = eds[j['temporada']]; a = int(j['data'][:4])
        if not (int(e['ano_inicio']) <= a <= int(e['ano_fim']) + 1): fora.append((j['id'], j['data']))
    elif not re.search(r'data|sem data|dates?\?|\[', j['observacao'], re.I):
        semnota[j['temporada']] += 1
d2 = {k: v for k, v in dia.items() if len(v) > 1}
print('clube com 2 jogos no dia:', len(d2)); [print('  ', k, v) for k, v in list(d2.items())[:15]]
rep = {k: v for k, v in par.items() if len(v) > 1}
print('jogo repetido:', len(rep)); [print('  ', k[0], sorted(k[1]), v) for k, v in list(rep.items())[:15]]
print('data fora da temporada:', fora[:15])
print('sem data e sem nota, por temporada:', dict(semnota))
