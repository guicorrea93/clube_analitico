"""Revisão MTQ1/GLP1 (24/12/2026): tabela calculada com os jogos do ogol (cache da coleta, data/cache/ogol-<slug>/), com a
pontuação da edição no pacote (pontos_vitoria/empate/derrota), contra a classificação final do pacote: jogos, V/E/D, gols e
pontos de cada clube, e a ordem. Só nas temporadas em que o ogol tem jogos para todos os clubes (o resto é amostra).
Só leitura. Uso (raiz): python -I revisao/MTQ1/ogol_tabelas.py <slug>"""
import csv, json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
P = f'data/coleta/{S}/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
mapa.update({'USR Sainte-Rose': 'USR', 'AS Moulienne': 'AS Le Moule'} if S == 'glp-1' else {})
ed = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
cf = defaultdict(dict)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']][r['clube']] = r
eds = json.load(open(f'data/cache/ogol-{S}/edicoes.json', encoding='utf-8'))
for e in sorted(eds, key=lambda e: e['ano_inicio']):
    t = next((x for x in ed if x[:4] == str(e['ano_inicio'])), None)
    try:
        L = json.load(open(f"data/cache/ogol-{S}/{e['id']}.json", encoding='utf-8'))
    except FileNotFoundError:
        continue
    if not t or len(L) < 50:
        continue
    pv, pe, pd = (int(ed[t][k] or 0) for k in ('pontos_vitoria', 'pontos_empate', 'pontos_derrota'))
    tab = defaultdict(lambda: [0] * 7)   # J V E D GP GC Pts
    vistos = set()
    for o in L:
        if o['id'] in vistos or o.get('gols_mandante') is None:
            continue
        vistos.add(o['id'])
        for c, gp, gc in ((o['mandante'], o['gols_mandante'], o['gols_visitante']), (o['visitante'], o['gols_visitante'], o['gols_mandante'])):
            c = mapa.get(c, '?' + c)
            x = tab[c]; x[0] += 1; x[4] += gp; x[5] += gc
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1; x[6] += (pv, pe, pd)[k - 1]
    print(f'== {t} (ogol {e["nome"]}, {len(vistos)} jogos com placar; pontuação {pv}-{pe}-{pd})')
    ordem = sorted(tab, key=lambda c: (-tab[c][6], -(tab[c][4] - tab[c][5]), -tab[c][4]))
    for i, c in enumerate(ordem, 1):
        r = cf[t].get(c)
        pac = (f"pacote {r['posicao']}º {r['jogos']} {r['vitorias']}-{r['empates']}-{r['derrotas']} {r['gols_pro']}:{r['gols_contra']} {r['pontos']} pts (aj {r['ajuste_pontos']}) {r['situacao']}" if r else 'NÃO ESTÁ NA CLASSIFICAÇÃO DO PACOTE')
        x = tab[c]
        dif = ''
        if r and r['jogos'] and [str(v) for v in x[:6]] != [r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']]:
            dif = '  <-- difere'
        print(f'  {i:2d} {c:32s} ogol {x[0]} {x[1]}-{x[2]}-{x[3]} {x[4]}:{x[5]} {x[6]} pts | {pac}{dif}')
    for c in cf[t]:
        if c not in tab:
            print('   fora do ogol:', c, cf[t][c]['posicao'])
