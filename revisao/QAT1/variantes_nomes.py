"""Revisão QAT1 (26/12/2026): grafias diferentes do mesmo jogador no mesmo clube nos autores dos gols do pacote da qat-1
(pasta extraída do commit 084313d39), quase todas da RSSSF (1996/97, 1999/00 a 2005/06), e a artilharia de 1996/97 a
2005/06 recalculada juntando as grafias (semelhança >= 0,8 no mesmo clube e temporada). Também os nomes com caracteres de
controle (cp1252 lido como latin-1). Uso (raiz): python -I revisao/QAT1/variantes_nomes.py <pasta do pacote>"""
import csv, difflib, re, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
js = {j['id']: j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8'))}
gs = list(csv.DictReader(open(P + 'gols.csv', encoding='utf-8')))
sim = lambda a, b: difflib.SequenceMatcher(None, re.sub('[^a-z]', '', a.lower()), re.sub('[^a-z]', '', b.lower())).ratio()
c = defaultdict(Counter)
for g in gs:
    c[g['clube']][g['jogador']] += 1
print('# Grafias parecidas no mesmo clube (todas as temporadas): clube | nome (gols) ~ nome (gols)')
n = 0
for cl in sorted(c):
    ns = sorted(c[cl], key=lambda k: -c[cl][k])
    for i, a in enumerate(ns):
        for b in ns[i + 1:]:
            if sim(a, b) > 0.85:
                n += 1
                print(f'{cl} | {a!r} ({c[cl][a]}) ~ {b!r} ({c[cl][b]})')
print('pares:', n)
print()
print('# Nomes com caracteres de controle (\x92 \x93 \x94):')
for (nm, t), k in Counter((g['jogador'], js[g['partida_id']]['temporada']) for g in gs if re.search('[\x80-\x9f]', g['jogador'])).items():
    print(f'{t} | {nm!r} | {k} gol(s)')
print()
print('# Artilharia recalculada juntando as grafias (sem gols contra), 4 primeiros:')
s = defaultdict(Counter)
for g in gs:
    t = js[g['partida_id']]['temporada']
    if t < '2006' and g['tipo'] != 'contra':
        s[t][(g['jogador'], g['clube'])] += 1
for t in sorted(s):
    d = s[t]; grupos = []
    for k in sorted(d, key=lambda k: -d[k]):
        for gr in grupos:
            if gr[0][1] == k[1] and sim(gr[0][0], k[0]) > 0.8:
                gr.append(k); break
        else:
            grupos.append([k])
    top = sorted(((sum(d[x] for x in gr), gr[0][1], [f'{x[0]} {d[x]}' for x in gr]) for gr in grupos), reverse=True)[:4]
    print(t, '|', ' ; '.join(f'{n} {cl}: {"+".join(v)}' for n, cl, v in top))
