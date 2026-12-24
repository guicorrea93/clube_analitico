"""RC6/OC3 (24/12/2026): jogo da nzl-copa cuja fase difere da fase dos jogos vizinhos na mesma página da RSSSF
(linha anterior e seguinte), só para jogos que vêm SÓ da RSSSF. Só leitura. Uso: python -I revisao/RC6/OC3/fase_vizinha.py <pasta_pacote>"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1]
J = list(csv.DictReader(open(P + '/partidas.csv', encoding='utf-8')))
por = defaultdict(list)
for j in J:
    for m in re.finditer(r'rsssf:(nz\w+):(\d+)', j['fonte_id']):
        por[(j['temporada'], m.group(1))].append((int(m.group(2)), j))
for k, lst in por.items():
    lst.sort(key=lambda x: x[0])
    for i, (n, j) in enumerate(lst):
        if 'unzs' in j['fonte_id'] or 'wikipedia' in j['fonte_id']:
            continue
        viz = [lst[x][1] for x in (i - 1, i + 1) if 0 <= x < len(lst)]
        fv = {v['fase'] for v in viz}
        if fv and j['fase'] not in fv and len(fv) == 1:
            print(f"{j['id']}\t{j['fase']}\t{j['mandante']} x {j['visitante']} {j['resultado_especial']}\tvizinhos: {sorted(fv)}\t{j['fonte_id']}")
