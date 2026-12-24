"""Revisão CAY1 (24/12/2026): o que mudou no pacote com o commit 56be6d25 (pacote anterior: 56be6d25~1), jogo a jogo
(competição + temporada + clubes + fonte_id; nunca pelo id), classificação e clubes. Só leitura (git show).
Uso (raiz): python -I revisao/CAY1/regressao_56be6d25.py <slug>"""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
def ler(rev, arq):
    t = subprocess.run(['git', 'show', f'{rev}:data/coleta/{SLUG}/pacote/{arq}'], capture_output=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))
ant = {(j['temporada'], j['fonte_id'], j['mandante'], j['visitante']): j for j in ler('56be6d25~1', 'partidas.csv')}
nov = {(j['temporada'], j['fonte_id'], j['mandante'], j['visitante']): j for j in ler('56be6d25', 'partidas.csv')}
print('jogos antes/depois:', len(ant), len(nov), '| só antes:', len(set(ant) - set(nov)), '| só depois:', len(set(nov) - set(ant)))
tipos = Counter(); ex = {}
for k in set(ant) & set(nov):
    a, b = ant[k], nov[k]
    mud = tuple(c for c in a if c != 'id' and a[c] != b[c])
    if mud:
        tp = mud
        if mud == ('data', 'observacao') and not b['data'] and 'data entre' in b['observacao']:
            tp = ('data -> vazia + "data entre"',)
        tipos[tp] += 1
        ex.setdefault(tp, (k, {c: (a[c], b[c]) for c in mud}))
for tp, n in tipos.most_common():
    print(n, tp, '| ex.:', ex[tp])
for k in sorted(set(ant) - set(nov))[:10]:
    print('SAIU', k)
for k in sorted(set(nov) - set(ant))[:10]:
    print('ENTROU', k)
for arq in ('classificacao_final.csv', 'clubes.csv', 'edicoes.csv'):
    a = [tuple(r.values()) for r in ler('56be6d25~1', arq)]
    b = [tuple(r.values()) for r in ler('56be6d25', arq)]
    print(arq, '| linhas que mudaram:', [x for x in b if x not in a][:6])
