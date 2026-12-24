"""Revisão DMA1 (24/12/2026): o que mudou no pacote da dma-1 entre o commit original (970f7a5d, 22/12) e o atual (56be6d25,
23/12), arquivo por arquivo; jogos casados por temporada + mandante + visitante + ordem (nunca pelo id). Só leitura (git show).
Uso (raiz): python -I revisao/DMA1/regressao.py [commit_antigo] [commit_novo]"""
import csv, io, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
A = sys.argv[1] if len(sys.argv) > 1 else '970f7a5d'
B = sys.argv[2] if len(sys.argv) > 2 else '56be6d25'
P = 'data/coleta/dma-1/pacote/'


def ler(c, arq):
    t = subprocess.run(['git', 'show', f'{c}:{P}{arq}'], capture_output=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))


for arq in ['edicoes.csv', 'classificacao_final.csv', 'fases.csv', 'clubes.csv', 'tabelas_publicadas.csv', 'artilheiros.csv', 'gols.csv']:
    a, b = ler(A, arq), ler(B, arq)
    sa = {tuple(r.items()) for r in a}
    sb = {tuple(r.items()) for r in b}
    print(f'== {arq}: {len(a)} -> {len(b)} linhas; saíram {len(sa - sb)}, entraram {len(sb - sa)}')
    for r in sorted(sa - sb):
        print('  -', dict(r))
    for r in sorted(sb - sa):
        print('  +', dict(r))

a, b = ler(A, 'partidas.csv'), ler(B, 'partidas.csv')
print(f'== partidas.csv: {len(a)} -> {len(b)}')


def chave(js):
    n = Counter(); out = {}
    for j in js:
        k = (j['temporada'], j['mandante'], j['visitante'])
        n[k] += 1
        out[k + (n[k],)] = j
    return out


ka, kb = chave(a), chave(b)
print('  só no antigo:', len(set(ka) - set(kb)), '| só no novo:', len(set(kb) - set(ka)))
for k in sorted(set(ka) - set(kb)):
    print('  - ', k, ka[k]['data'], ka[k]['gols_mandante'], ka[k]['gols_visitante'], ka[k]['resultado_especial'])
for k in sorted(set(kb) - set(ka)):
    print('  + ', k, kb[k]['data'], kb[k]['gols_mandante'], kb[k]['gols_visitante'], kb[k]['resultado_especial'])
campos = Counter(); por_ed = defaultdict(Counter)
for k in sorted(set(ka) & set(kb)):
    x, y = ka[k], kb[k]
    dif = [c for c in x if c != 'id' and x[c] != y.get(c)]
    for c in dif:
        campos[c] += 1; por_ed[k[0]][c] += 1
    if dif:
        print('  ~ ', k, '; '.join(f'{c}: {x[c]!r} -> {y[c]!r}' for c in dif))
print('campos mudados:', dict(campos))
print('por edição:', {e: dict(c) for e, c in por_ed.items()})
