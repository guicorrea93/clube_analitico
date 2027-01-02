"""Revisão BRU1 (02/01/2027; serve também a LAO1, MAC1, AFG1, NEP1): por edição do pacote (extraído do commit numa pasta),
campeão, vice, nº de clubes, rebaixados marcados e quem sai/entra na edição seguinte. Marca:
  REB->FICA  rebaixado que joga a edição seguinte;  SAI-SEM-MARCA  saiu sem a marca.
Só leitura. Uso (raiz): python -I revisao/BRU1/resumo_rebaixamento.py <pasta do pacote>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
eds = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
js = defaultdict(set)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    js[j['temporada']] |= {j['mandante'], j['visitante']}
ordem = [e['temporada'] for e in eds]
for i, e in enumerate(eds):
    t = e['temporada']
    tab = sorted(cf[t], key=lambda r: int(r['posicao']))
    cl = {r['clube'] for r in tab} | js[t]
    reb = [(r['posicao'], r['clube']) for r in tab if r['situacao'] == 'rebaixado']
    prox = ordem[i + 1] if i + 1 < len(ordem) else None
    linha = f"{t}: {len(tab)} na tabela | campeão {e['campeao']} | vice {e['vice'] or '-'} | co {e['co_campeao'] or '-'} | reb {reb}"
    print(linha)
    if prox:
        pe = {r['clube'] for r in cf[prox]} | js[prox]
        if pe and cl:
            fica = [c for _, c in reb if c in pe]
            sai = sorted(cl - pe - {c for _, c in reb})
            entra = sorted(pe - cl)
            if fica: print(f"    REB->FICA em {prox}: {fica}")
            if sai: print(f"    SAI-SEM-MARCA (não está em {prox}): {[(c, next((r['posicao'] for r in tab if r['clube']==c), '?')) for c in sai]}")
            if entra: print(f"    entra em {prox}: {entra}")
