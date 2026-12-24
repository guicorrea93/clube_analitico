"""Revisão NCA1 (24/12/2026): compara os jogos da fase de liga de uma edição do pacote da nca-1 com a matriz de resultados
("football results", partido_XXX_YYY) e a tabela ("Football table") de uma página de temporada da Wikipédia es (cache em
data/cache/revisao/NCA1/). Só leitura.
Uso (raiz): python -I revisao/NCA1/wiki_matriz.py <arquivo_wiki.json> "<temporada do pacote>" "<fase>" CODIGO=Clube ..."""
import csv, json, re, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
arq, temp, fase = sys.argv[1:4]
cod = dict(a.split('=', 1) for a in sys.argv[4:])
d = json.load(open(arq, encoding='utf-8'))
t = d['parse']['wikitext']
t = t if isinstance(t, str) else t['*']
wk = {}
for a, b, g1, g2 in re.findall(r'partido_([A-Z]+)_([A-Z]+)\s*=\s*(\d+)\s*[-–]\s*(\d+)', t):
    if a in cod and b in cod:
        wk[(cod[a], cod[b])] = (int(g1), int(g2))
js = [j for j in csv.DictReader(open('data/coleta/nca-1/pacote/partidas.csv', encoding='utf-8'))
      if j['temporada'] == temp and j['fase'] == fase]
ok = dif = 0
vistos = set()
for j in js:
    k = (j['mandante'], j['visitante'])
    vistos.add(k)
    p = (int(j['gols_mandante']), int(j['gols_visitante'])) if j['gols_mandante'] != '' else None
    w = wk.get(k)
    if w is None:
        print('SEM NA WIKI', j['data'], k, p, j['resultado_especial'])
    elif w == p:
        ok += 1
    else:
        dif += 1
        print('DIFERENTE', j['data'], k, 'pacote', p, j['resultado_especial'], j['observacao'][:60], '| wiki', w)
for k in wk:
    if k not in vistos:
        print('SÓ NA WIKI', k, wk[k])
print(f'{temp}: {len(js)} jogos no pacote, {len(wk)} na wiki; iguais {ok}, diferentes {dif}')
# tabela da wiki
tab = {}
for c in cod:
    m = {x: re.search(rf'{x}_{c}\s*=\s*(\d+)', t) for x in ('ganados', 'empates', 'perdidos', 'gf', 'gc')}
    if all(m.values()):
        tab[cod[c]] = tuple(int(m[x].group(1)) for x in ('ganados', 'empates', 'perdidos', 'gf', 'gc'))
calc = defaultdict(lambda: [0, 0, 0, 0, 0])
for j in js:
    if j['gols_mandante'] == '':
        continue
    gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
    for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
        r = calc[c]
        r[0 if a > b else 1 if a == b else 2] += 1
        r[3] += a; r[4] += b
for c, w in tab.items():
    p = tuple(calc[c])
    print('  tabela', c, 'wiki V-E-D GP-GC', w, '| pacote (jogos)', p, '' if w == p else '<- DIFERENTE')
