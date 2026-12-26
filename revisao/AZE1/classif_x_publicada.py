"""Revisão ARM1/AZE1/MDA1 (25/12/2026): classificação final do pacote x as tabelas publicadas (Wikipédia e RSSSF) que o
próprio pacote guarda (tabelas_publicadas.csv), clube a clube, na fase da linha (a última em que o clube aparece).
Mostra só onde o pacote difere das DUAS fontes ao mesmo tempo. Uso: python -I revisao/ARM1/classif_x_publicada.py <slug>"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
P = f'data/coleta/{slug}/pacote/'
fases = defaultdict(dict)
for f in csv.DictReader(open(P + 'fases.csv', encoding='utf-8')):
    fases[f['temporada']][f['fase']] = int(f['ordem'])
tp = defaultdict(lambda: defaultdict(list))
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    tp[(r['temporada'], r['clube'])][('rsssf' if 'rsssf' in r['fonte'] else 'wiki')].append(r)
K = ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')
n = ok = 0
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    if r['jogos'] in ('', '0'):
        continue
    t, c = r['temporada'], r['clube']
    pubs = tp.get((t, c))
    if not pubs:
        continue
    n += 1
    me = tuple(int(r[k]) for k in K)
    alts = {}
    for fonte, rows in pubs.items():
        rows = sorted(rows, key=lambda x: fases[t].get(x['fase'], 0))
        alts[fonte] = [tuple(int(x[k]) for k in K) for x in rows]
    if any(me in v for v in alts.values()):
        ok += 1
        continue
    ult = {f: v[-1] for f, v in alts.items()}
    print(f"{slug}\t{t}\t{r['posicao']}º {c}\tpacote {me}\t" + '\t'.join(f'{f} {v}' for f, v in ult.items()) + f"\t{r['observacao'][:70]}")
print(f'{slug}: {ok} de {n} linhas iguais a uma tabela publicada', file=sys.stderr)
