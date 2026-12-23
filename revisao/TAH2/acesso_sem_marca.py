"""Revisão TAH2 (23/12/2026): clubes da classificação da tah-2 que estão na tah-1 da temporada seguinte (e não na desta) mas
não têm a situação 'campeao' nem 'acesso'. Com uma linha 'acesso' em qualquer edição, gerar_dashboard_v2.py liga o
'tem_acesso' da competição toda e o painel só mostra como "subiu" quem é campeão ou acesso. Só leitura.
Uso (raiz): python -I revisao/TAH2/acesso_sem_marca.py [tah-2 tah-1]"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
D2, D1 = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ('tah-2', 'tah-1')
ler = lambda s, n: list(csv.DictReader(open(f'data/coleta/{s}/pacote/{n}', encoding='utf-8')))
c1 = defaultdict(set)
for j in ler(D1, 'partidas.csv'):
    c1[j['temporada']] |= {j['mandante'], j['visitante']}
for r in ler(D1, 'classificacao_final.csv'):
    c1[r['temporada']].add(r['clube'])
ordem = [e['temporada'] for e in ler(D1, 'edicoes.csv')]
n = 0
for r in ler(D2, 'classificacao_final.csv'):
    t = r['temporada']
    if t not in ordem or ordem.index(t) + 1 >= len(ordem):
        continue
    prox = ordem[ordem.index(t) + 1]
    if r['clube'] in c1[prox] and r['clube'] not in c1[t] and r['situacao'] not in ('campeao', 'acesso'):
        n += 1
        print(f"{t}: {r['clube']} ({r['posicao']}º, situação '{r['situacao']}') está na {D1} {prox}")
print(n, 'clubes')
