"""Revisão GRN1 (24/12/2026): jogos do ogol (cache da coleta, data/cache/ogol-grn-1/) x pacote da grn-1. Casa cada jogo do
ogol com o jogo do pacote da mesma temporada e do MESMO mando (mandante e visitante iguais); se o par tem mais de um jogo com
o mesmo mando, pela data mais próxima. Sobra (sem par com o mesmo mando) é tentada com o mando trocado. Mostra placar, data
(dias de diferença) e o que sobra. Só leitura. Uso (raiz): python -I revisao/GRN1/comparar_ogol.py [dias]"""
import csv, json, sys
from collections import Counter, defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 3
P = 'data/coleta/grn-1/pacote/'
ED = {'8833': '2008', '39862': '2011', '52894': '2012', '63359': '2013', '74995': '2014', '87548': '2015', '101919': '2016',
      '125617': '2017/18', '133360': '2018/19', '183197': '2021/22'}
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
pj = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pj[(j['temporada'], j['mandante'], j['visitante'])].append(j)
d = lambda s: date.fromisoformat(s) if s else None
dist = lambda j, o: abs((d(j['data']) - d(o['data'])).days) if j['data'] and o['data'] else 999
TOT = Counter()
for oid, t in ED.items():
    og = json.load(open(f'data/cache/ogol-grn-1/{oid}.json', encoding='utf-8'))
    usados = set(); res = Counter(); dias = Counter(); linhas = []
    for o in sorted(og, key=lambda o: o['data'] or ''):
        m, v = mapa[o['mandante']], mapa[o['visitante']]
        gm, gv = o['gols_mandante'], o['gols_visitante']
        c = [j for j in pj[(t, m, v)] if j['id'] not in usados]
        trocado = False
        if not c:
            c = [j for j in pj[(t, v, m)] if j['id'] not in usados]; trocado = True
        if not c:
            res['sem par'] += 1; linhas.append(('SEM PAR', o['data'], m, v, o['resultado'], o['url'])); continue
        j = min(c, key=lambda j: dist(j, o)); usados.add(j['id']); res['casados'] += 1
        if trocado:
            res['mando trocado'] += 1; gm, gv = gv, gm
            linhas.append(('MANDO', j['data'], j['mandante'], j['visitante'], 'ogol: ' + o['mandante'] + ' em casa', o['url']))
        dd = dist(j, o)
        dias['<=1' if dd <= 1 else ('sem data' if dd == 999 else (f'2-{LIM}' if dd <= LIM else f'>{LIM}'))] += 1
        if LIM < dd < 999:
            linhas.append(('DATA', j['data'], o['data'], dd, j['mandante'], j['visitante'], f"{j['gols_mandante']}-{j['gols_visitante']}", 'r' + j['rodada'], 'ogol ' + o['fase'], o['url']))
        if j['gols_mandante'] == '':
            res['pacote sem placar'] += 1
            linhas.append(('PACOTE SEM PLACAR', j['data'], j['mandante'], j['visitante'], j['resultado_especial'], f'ogol {gm}-{gv}', j['observacao'][:60], o['url']))
        elif gm is None:
            res['ogol sem placar'] += 1
        elif (int(j['gols_mandante']), int(j['gols_visitante'])) != (gm, gv):
            res['placar diferente'] += 1
            linhas.append(('PLACAR', j['data'], j['mandante'], j['visitante'], f"pacote {j['gols_mandante']}-{j['gols_visitante']}", f'ogol {gm}-{gv}', j['resultado_especial'], j['observacao'][:60], o['url']))
        else:
            res['placar igual'] += 1
    sobra = [j for k, l in pj.items() if k[0] == t for j in l if j['id'] not in usados]
    TOT.update(res); TOT.update({'dias ' + k: n for k, n in dias.items()})
    print('==', t, 'ogol', len(og), dict(res), 'dias:', dict(dias), '| pacote sem ogol:', len(sobra))
    for x in linhas:
        print('  ', *x, sep=' | ')
    for j in sobra:
        print('   PACOTE SEM OGOL', j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'], j['resultado_especial'], sep=' | ')
print('TOTAL', dict(TOT))
