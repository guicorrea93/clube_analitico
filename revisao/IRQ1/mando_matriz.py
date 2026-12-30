"""Revisão IRQ1 (30/12/2026): pares de 1974/75 e 1975/76 (e outras temporadas em que a lista da RSSSF não diz o mando) com o
MESMO mandante nos dois jogos, contra a matriz de resultados da Wikipédia que a coleta guardou
(data/coleta/irq-1/wikipedia/temporadas/<tp>.txt, match_X_Y). Mostra os dois sentidos da matriz. Uso:
python -I revisao/IRQ1/mando_matriz.py <pasta>"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
NOME = {'Al-Tayaran': 'Al-Quwa Al-Jawiya', 'Al-Jamiea': 'Al-Talaba', 'Al-Iktisad': 'Al-Tijara', 'Al-Baladiyat': 'Amanat Baghdad',
        'Al-Amana': 'Amanat Baghdad', 'Al-Shabab': 'Al-Shabab de Baghdad', 'Al-Ittihad': 'Al-Ittihad de Basra'}
pares = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pares[(j['temporada'], j['mandante'], j['visitante'])].append(j)
tot = defaultdict(lambda: [0, 0, 0])
for (t, m, v), js in sorted(pares.items()):
    if len(js) != 2 or t in ('1986/87', '1992/93'): continue
    f = f"data/coleta/irq-1/wikipedia/temporadas/{t.replace('/', '-')}.txt"
    try: w = open(f, encoding='utf-8').read()
    except FileNotFoundError: continue
    cod = {}
    for c, nome in re.findall(r'name_([A-Z]{3})=\[\[([^\]]+)\]\]', w):
        n = nome.split('|')[-1].strip(); n = NOME.get(n, n)
        n = re.sub(r'\s+(SC|FC)(\s*\(.*\))?$', '', n)
        cod[n] = c
    if m not in cod or v not in cod: continue
    mm = dict(re.findall(r'match_([A-Z]{3}_[A-Z]{3})=\s*(\d+)\s*[–-]\s*(\d+)', w) and [(k, (int(a), int(b))) for k, a, b in re.findall(r'match_([A-Z]{3}_[A-Z]{3})=\s*(\d+)\s*[–-]\s*(\d+)', w)])
    mv, vm = mm.get(f'{cod[m]}_{cod[v]}'), mm.get(f'{cod[v]}_{cod[m]}')
    pl = [(int(j['gols_mandante']), int(j['gols_visitante'])) for j in js]
    um_virado = vm is not None and mv is not None and sorted([mv, (vm[1], vm[0])]) == sorted(pl)
    tot[t][0] += 1; tot[t][1] += um_virado
    print(f"{t} {m} x {v}: pacote {pl} (rodadas {[j['rodada'] for j in js]}) | matriz {m} em casa {mv}, {v} em casa {vm}" + ("  -> UM JOGO É DO OUTRO MANDO" if um_virado else ""))
print({t: f'{a} pares com o mesmo mando, {b} que a matriz resolve (um jogo em cada mando)' for t, (a, b, _) in tot.items()})
