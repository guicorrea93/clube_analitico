"""Revisão BER1 (24/12/2026): nomes curtos das rodadas ("Colts", "Rangers", "Devonshire", "Eagles", "Lions"...): para cada jogo do
pacote da ber-1, o nome como está na linha da página e o clube do pacote; quando o nome curto serve a mais de um clube da
mesma edição (ex.: "Colts" com Devonshire Colts e St. George's Colts na liga), avisa. Só leitura.
Uso (raiz): python -I revisao/BER1/nomes_curtos.py"""
import csv, re, sys, os
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from txt import linhas
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/ber-1/pacote/'
liga = defaultdict(set)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    liga[r['temporada']].add(r['clube'])
jogos = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
for j in jogos:
    liga[j['temporada']] |= {j['mandante'], j['visitante']}
uso = Counter(); alerta = []
for j in jogos:
    f = j['fonte_id'].split()[0]
    _, p, n = f.split(':')
    l = linhas(p)[int(n)]
    m = re.match(r"^\s*(\S.*?)\s+(?:\d{1,2}\s*-\s*\d{1,2}|bt|lt|drw|awd|abd|w/o|o/w|w-l|l-w|wo)\s+(\S.*?)(?:\s{2,}.*|\s*\[.*)?$", l)
    if not m:
        continue
    for bruto, clube in ((m.group(1).strip(), j['mandante']), (m.group(2).strip(), j['visitante'])):
        if len(bruto.split()) == 1 or bruto in ('N Village', 'Dev Colts', 'St G Colts'):
            uso[(bruto, clube)] += 1
            palavra = bruto.split()[-1].lower().rstrip('.')
            outros = sorted(c for c in liga[j['temporada']] if c != clube and palavra in c.lower().split())
            if outros:
                alerta.append((j['temporada'], bruto, clube, outros, l.strip()[:70]))
for (b, c), n in sorted(uso.items()):
    print(f'{b!r:16} -> {c} ({n} jogos)')
print('\nNOME CURTO QUE SERVE A MAIS DE UM CLUBE DA EDIÇÃO:')
for a in alerta:
    print(*a, sep=' | ')
