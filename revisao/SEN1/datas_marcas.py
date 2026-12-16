"""Revisão SEN1: jogos do pacote sen-1 que vêm logo depois de uma marca de data sem dia na página ("[tba]", "[later]",
"[Apr ??]", "[dates?]", "[Feb ?]", "Other known results", "Results Satellite"...) ou num bloco sem data: mostra a data que o
pacote deu (herdada?). Também conta os gols com jogador "tba" e o texto de gols que é só uma marca de data.
Só leitura. Uso (raiz): python -I revisao/SEN1/datas_marcas.py <pasta_txt>"""
import csv, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
TXT = sys.argv[1]
P = 'data/coleta/sen-1/pacote/'
cache = {}
MARCA = re.compile(r'^\s*\[(tba|later|dates\?|\w{3} \?+|\w{3} \d+\?|before .*|\w{3} ?)\]\s*$|^\s*(Other (known )?results|Results Satellite|Further results)', re.I)
DATA = re.compile(r'\[(\w{3}) (\d{1,2})')
n = Counter()
for r in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pag, lin = r['fonte_id'].split(':')[1:]
    lin = int(lin)
    if pag not in cache:
        cache[pag] = [x.split(': ', 1)[1] if ': ' in x else '' for x in open(f'{TXT}/{pag}.txt', encoding='utf-8').read().split('\n')]
    ls = cache[pag]
    k = lin - 1
    while k > 0 and (not ls[k].strip() or re.match(r'^\s*(Group|Poule|Groupe) \w+\s*$', ls[k])):
        k -= 1
    # sobe enquanto forem linhas de jogo
    while k > 0 and not (ls[k].strip().startswith('[') or MARCA.search(ls[k]) or re.match(r'^\s*(Round|Super|Final|First|Second|Table)', ls[k])):
        k -= 1
    cab = ls[k].strip()
    if MARCA.search(cab):
        n[r['temporada']] += 1
        print(f"{r['temporada']} | {r['data'] or '(sem data)'} | {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} | depois de: {cab[:40]} | {r['fonte_id']}")
print(dict(n))
g = [x for x in csv.DictReader(open(P + 'gols.csv', encoding='utf-8')) if x['jogador'].strip().lower() == 'tba']
print('gols com jogador "tba":', len(g), [x['partida_id'] for x in g])
t = [x['id'] for x in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')) if re.fullmatch(r'\s*(tba|\w{3} \?+)\s*', x['gols_texto'] or '-', re.I)]
print('gols_texto que é marca de data:', len(t), t)
