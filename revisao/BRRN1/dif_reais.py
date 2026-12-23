"""Revisão BRRN1/BRPB1 (23/12/2026): das saídas cmp_*.txt, separa as diferenças de placar com a MESMA data (diferença
real de placar) e as de data com o mesmo placar e até 60 dias (data diferente), por ano. Só leitura.
Uso (raiz): python -I revisao/BRRN1/dif_reais.py revisao/<P>/cmp_fn.txt"""
import re, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
rx = re.compile(r'FN (\S*) (.+?) (\d+) x (\d+) (.+?) \[(.*?)\] \| pacote (\S*) (.+?) (\d+) x (\d+) (.+?) \[(.*?)\]( \(mando invertido\))?$')
pl, dt = collections.defaultdict(list), collections.defaultdict(list)
for l in open(sys.argv[1], encoding='utf-8'):
    c = l.rstrip('\n').split('\t')
    if len(c) < 4 or c[2] not in ('PLACAR', 'DATA'):
        continue
    m = rx.search(c[3])
    if not m:
        continue
    d1, d2 = m[1], m[7]
    if c[2] == 'PLACAR' and d1 == d2:
        pl[c[1]].append(c[3])
    elif c[2] == 'DATA':
        dt[c[1]].append(c[3])
print('PLACAR com a mesma data:', sum(map(len, pl.values())))
for a in sorted(pl):
    for x in pl[a]:
        print(' ', a, x)
print('DATA diferente (mesmo placar):', sum(map(len, dt.values())), {a: len(v) for a, v in sorted(dt.items())})
