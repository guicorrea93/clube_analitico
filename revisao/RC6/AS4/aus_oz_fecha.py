"""RC6/AS4: AUS1-018 (em parte): a tabela refeita dos jogos da fase regular do ozfootball fecha com a tabela publicada
(tabelas_publicadas.csv, RSSSF) em 1984, 1986 e 1987? Usa o leitor da 1ª revisão (revisao/AUS1/oz.py) e o mapa de nomes
dela (oz_tabelas.nome). Uso: python -I revisao/RC6/AS4/aus_oz_fecha.py
"""
import csv, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/AUS1')
sys.stdout.reconfigure(encoding='utf-8')
import oz
oz.CACHE = 'data/coleta/aus-1/ozfootball/'
from oz_tabelas import nome

PUB = defaultdict(dict)
for r in csv.DictReader(open('data/coleta/aus-1/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    if r['fase'] == 'Liga':
        PUB[r['temporada']][r['clube']] = r
out = []
for tp, arq in (('1984', 'ark_NSL_1984_1984NSLResults.html'), ('1986', 'ark_NSL_1986_1986NSLResults.html'),
                ('1987', 'ark_NSL_1987_1987NSLResults.html'), ('1985', 'ark_NSL_1985_1985NSLResults.html')):
    js = oz.jogos(arq)
    secs = Counter(j.get('secao', '')[:20] for j in js)
    reg = [j for j in js if j.get('secao', '').startswith('Round')]
    t = defaultdict(lambda: [0] * 6)
    for j in reg:
        if j.get('gm') is None:
            continue
        m, v = nome(j['mandante'], tp).replace('Falcons 2000', 'Eastern Pride'), nome(j['visitante'], tp).replace('Falcons 2000', 'Eastern Pride')
        for c, a, b in ((m, j['gm'], j['gv']), (v, j['gv'], j['gm'])):
            x = t[c]; x[0] += 1; x[1 + (0 if a > b else 1 if a == b else 2)] += 1; x[4] += a; x[5] += b
    dif = []
    for c, r in PUB[tp].items():
        p = [int(r[k] or 0) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')]
        if t.get(c) != p:
            dif.append(f'{c}: pub {p} oz {t.get(c)}')
    out.append(f'== {tp}: {len(js)} jogos lidos, {len(reg)} da fase regular; clubes que não fecham: {len(dif)} de {len(PUB[tp])}')
    out += ['   ' + x for x in dif]
open('revisao/RC6/AS4/aus_oz_fecha.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
