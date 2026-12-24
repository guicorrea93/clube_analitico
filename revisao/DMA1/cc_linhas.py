"""Revisão DMA1 (24/12/2026, revisor cc; cópia de revisao/GRN1/cc_linhas.py): linhas com cara de jogo ("A  placar  B") nas páginas da RSSSF que ficaram fora do
pacote. Para cada página citada no fonte_id, olha o trecho entre o 1º e o último jogo do pacote (a 1ª divisão) e lista as
linhas de jogo que não viraram partida. Lê as páginas com coleta/comum-concacaf/rsssf_concacaf.texto (só leitura).
Uso (raiz): python -I revisao/GRN1/cc_linhas.py <slug>"""
import csv, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, 'coleta/comum-concacaf')
from rsssf_concacaf import texto
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
usados = defaultdict(set)
for j in csv.DictReader(open(f'data/coleta/{S}/pacote/partidas.csv', encoding='utf-8')):
    f = j['fonte_id']
    if f.startswith('rsssf:'):
        _, pg, ln = f.split(':')[:3]
        usados[pg].add(int(ln))
JOGO = re.compile(r"^\s*([A-Za-z0-9'.&()/+ -]+?[A-Za-z.)'])\s{2,}(\d+\s*-\s*\d+|\d+-\d+\s*\S*|drw|bt|lt|awd|abd|abnd|ppd|n/p|np|w/o|o/w|wo|canc|\?-\?|-|x|vs?\.?)\s+([A-Za-z].*)$", re.I)
total = 0
for pg in sorted(usados):
    ls = texto(Path(f'data/coleta/{S}/rsssf/{pg}.html'))
    a, b = min(usados[pg]), max(usados[pg])
    for i in range(a, b + 1):
        l = ls[i] if i < len(ls) else ''   # o fonte_id conta a partir de 0
        m = JOGO.match(l)
        if m and i not in usados[pg] and not re.match(r'^\s*\d+\.', l):
            print(f'{pg}:{i}\t{l.strip()}'); total += 1
print('linhas de jogo fora do pacote:', total, file=sys.stderr)
