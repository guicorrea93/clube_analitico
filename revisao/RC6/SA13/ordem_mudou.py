# Edições com a ordem mudada (c91955e24 -> 95cd0159e): classificação lado a lado, com pontos por jogo, e as fases/grupos
# de cada clube no pacote novo. uso: python revisao/RC6/SA13/ordem_mudou.py <SCRATCH/RC6/SA13> slug temporada [slug temporada ...]
import csv, sys, os, collections
from fractions import Fraction
D = sys.argv[1]
def ler(l, s, a):
    return list(csv.DictReader(open(os.path.join(D, l, s, a), encoding='utf-8')))
args = sys.argv[2:]
for s, t in zip(args[::2], args[1::2]):
    cb = [r for r in ler('base', s, 'classificacao_final.csv') if r['temporada'] == t]
    cn = [r for r in ler('novo', s, 'classificacao_final.csv') if r['temporada'] == t]
    pa = [r for r in ler('novo', s, 'partidas.csv') if r['temporada'] == t]
    fg = collections.defaultdict(collections.Counter)
    for r in pa:
        for c in (r['mandante'], r['visitante']):
            fg[c][(r['fase'], r['grupo'])] += 1
    gs = collections.defaultdict(set)
    for r in pa:
        gs[(r['fase'], r['grupo'])] |= {r['mandante'], r['visitante']}
    print('=' * 10, s, t, 'fases/grupos:', '; '.join('%s/%s=%d clubes' % (f, g, len(c)) for (f, g), c in sorted(gs.items())))
    pb = {r['clube']: r['posicao'] for r in cb}
    for r in sorted(cn, key=lambda r: int(r['posicao'])):
        j = int(r['jogos'] or 0); p = int(r['pontos'] or 0)
        mark = '' if pb.get(r['clube']) == r['posicao'] else ' <- era %s' % pb.get(r['clube'])
        fases = ', '.join('%s%s:%d' % (f[:18], ('/' + g[:10]) if g else '', n) for (f, g), n in fg[r['clube']].items())
        print('%3s %-34s J%3d P%3d V%s SG%s ppj %.3f %s | %s%s' % (r['posicao'], r['clube'][:34], j, p, r['vitorias'], int(r['gols_pro'] or 0) - int(r['gols_contra'] or 0), p / j if j else 0, r['situacao'], fases, mark))
