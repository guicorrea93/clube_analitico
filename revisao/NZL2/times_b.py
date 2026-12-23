"""Revisão NZL2 (23/12/2026): times B x nzl-1, ano a ano. Para cada ano da nzl-2: (a) clube sem "B" que também joga a
nzl-1 no mesmo ano (fora o último da liga nacional no playoff de acesso); (b) time B cujo clube principal não está na
nzl-1 do ano; (c) campeão ou vice da edição que é time B. Só leitura. Uso (raiz): python -I revisao/NZL2/times_b.py
Saída: revisao/NZL2/times_b.txt"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
def jogos(s):
    return list(csv.DictReader(open(f'data/coleta/{s}/pacote/partidas.csv', encoding='utf-8')))
n1 = defaultdict(set)
for j in jogos('nzl-1'):
    t = j['temporada']
    ano = int(t[:4]) if t[:4].isdigit() else None
    if ano and len(t) == 4:
        n1[ano] |= {j['mandante'], j['visitante']}
n2 = defaultdict(lambda: defaultdict(set))   # ano -> clube -> fases
for j in jogos('nzl-2'):
    for c in (j['mandante'], j['visitante']):
        n2[int(j['temporada'])][c].add(j['fase'])
tp = defaultdict(set)
for r in csv.DictReader(open('data/coleta/nzl-2/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    tp[int(r['temporada'])].add(r['clube'])
eds = list(csv.DictReader(open('data/coleta/nzl-2/pacote/edicoes.csv', encoding='utf-8')))
out = []
for ano in sorted(set(n2) | set(tp)):
    clubes = set(n2[ano]) | tp[ano]
    topo = n1.get(ano, set())
    for c in sorted(clubes):
        b = re.sub(r' [BC]$', '', c)
        if c == b and c in topo:
            fs = n2[ano].get(c, {'(só tabela)'})
            if fs - {'Playoff de acesso', 'Playoff de acesso: jogo com o último da liga nacional'}:
                out.append(f'{ano}\t(a) {c} joga a nzl-1 e a nzl-2 sem ser B\tfases nzl-2: {sorted(fs)}')
            else:
                out.append(f'{ano}\t(ok) {c}: último da liga nacional no playoff de acesso')
        if c != b and b not in topo:
            out.append(f'{ano}\t(b) {c}: o clube principal não está na nzl-1 de {ano}' + (' (nzl-1 sem esse ano)' if not topo else ''))
for e in eds:
    for k in ('campeao', 'vice'):
        if re.search(r' [BC]$', e[k] or ''):
            out.append(f"{e['temporada']}\t(c) {k} é time B: {e[k]}")
open('revisao/NZL2/times_b.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
