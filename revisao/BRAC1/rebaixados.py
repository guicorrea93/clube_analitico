"""Revisão BRPI1/BRAC1 (23/12/2026): rebaixados do pacote (situacao "rebaixado") e se jogam a 1ª divisão no ano seguinte.
Só leitura. Uso (raiz): python -I revisao/BRPI1/rebaixados.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
cf = defaultdict(dict)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r
anos = sorted(t for t in cf if t[:4].isdigit())
for i, t in enumerate(anos):
    reb = [c for c, r in cf[t].items() if r['situacao'] == 'rebaixado']
    prox = anos[i + 1] if i + 1 < len(anos) else None
    volta = [c for c in reb if prox and c in cf[prox]]
    if reb:
        print(t, 'rebaixados:', ', '.join(reb), ('| jogam ' + prox + ': ' + ', '.join(volta)) if volta else '', '|', '; '.join(cf[t][c]['observacao'][:60] for c in reb if cf[t][c]['observacao']))
