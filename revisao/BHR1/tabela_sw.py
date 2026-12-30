"""Revisão BHR1 (30/12/2026): tabela refeita com os jogos do Soccerway (só a fase de liga, temporadas com todos os jogos no
feed) contra a classificação final do pacote (pasta dada): posição, pontos e gols. Usa revisao/BHR1/comparar_sw.py para
ler o feed e casar os nomes. Uso (raiz): python -I revisao/BHR1/tabela_sw.py <pasta do pacote> <rótulo=temporada ...>"""
import csv, os, sys, importlib.util, contextlib
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
pares = [a.split('=') for a in sys.argv[2:]]
sys.argv = ['x', 'BHR1', P, 'Asia/Bahrain'] + [f'{r}={t}' for r, t in pares]
spec = importlib.util.spec_from_file_location('c', 'revisao/BHR1/comparar_sw.py')
m = importlib.util.module_from_spec(spec)
with open(os.devnull, 'w', encoding='utf-8') as nul, contextlib.redirect_stdout(nul):
    spec.loader.exec_module(m)
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
eds = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
for rot, temp in pares:
    sw, _ = m.feed(rot)
    sw = [s for s in sw if s['fase'] == 'BAHRAIN: Premier League']
    n = len(cf[temp])
    if len(sw) != n * (n - 1):
        print(temp, 'sw incompleto', len(sw), 'de', n * (n - 1)); continue
    tab = defaultdict(lambda: [0, 0, 0, 0, 0])
    for s in sw:
        a, b = m.GMAPA.get(s['m'], s['m']), m.GMAPA.get(s['v'], s['v'])
        for c, gp, gc in ((a, s['gm'], s['gv']), (b, s['gv'], s['gm'])):
            t = tab[c]; t[3] += gp; t[4] += gc
            t[0 if gp > gc else 1 if gp == gc else 2] += 1
    pk = {r['clube']: r for r in cf[temp]}
    ordem = sorted(tab, key=lambda c: (-(3 * tab[c][0] + tab[c][1] + int(pk.get(c, {}).get('ajuste_pontos') or 0)), -(tab[c][3] - tab[c][4]), -tab[c][3]))
    difs = []
    for c, t in tab.items():
        r = pk.get(c)
        if not r:
            difs.append(f'{c} fora do pacote'); continue
        if [int(r[k]) for k in ('vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')] != t:
            difs.append(f"{c}: pacote {r['vitorias']}-{r['empates']}-{r['derrotas']} {r['gols_pro']}-{r['gols_contra']} | sw {t[0]}-{t[1]}-{t[2]} {t[3]}-{t[4]}")
    print(temp, 'campeão/vice pacote:', eds[temp]['campeao'], '/', eds[temp]['vice'], '| sw:', ordem[0], '/', ordem[1], '| linhas diferentes:', len(difs))
    for d in difs: print('   ', d)
