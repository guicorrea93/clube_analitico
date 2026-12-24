"""Revisão GRN1 (copiado de revisao/VIN1/comparar_ogol_par.py em 24/12/2026): compara os jogos do ogol (cache da coleta,
data/cache/ogol-grn-1/) com o pacote da grn-1, casando por temporada + par de clubes (sem olhar a data) e, quando o par joga
mais de uma vez, pela data mais próxima. Diz placar (alinhado ao mando), mando e dias de diferença.
Só leitura. Uso (raiz): python -I revisao/GRN1/comparar_ogol_par.py"""
import csv, json, sys
from collections import Counter, defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/grn-1/pacote/'
ED = {'8833': '2008', '39862': '2011', '52894': '2012', '63359': '2013', '74995': '2014', '87548': '2015', '101919': '2016', '125617': '2017/18', '133360': '2018/19', '183197': '2021/22'}
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
pj = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pj[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
d = lambda s: date.fromisoformat(s) if s else None
for oid, t in ED.items():
    og = json.load(open(f'data/cache/ogol-grn-1/{oid}.json', encoding='utf-8'))
    res = Counter(); dias = Counter(); usados = set(); linhas = []
    for o in sorted(og, key=lambda o: o['data'] or ''):
        m, v = mapa[o['mandante']], mapa[o['visitante']]
        cands = [j for j in pj[(t, frozenset((m, v)))] if j['id'] not in usados]
        if not cands:
            res['sem par'] += 1; linhas.append(('SEM PAR', o['data'], m, v, o['resultado'], o['url'])); continue
        j = min(cands, key=lambda j: abs((d(j['data']) - d(o['data'])).days) if j['data'] and o['data'] else 999)
        usados.add(j['id'])
        res['casados'] += 1
        gm, gv = o['gols_mandante'], o['gols_visitante']
        if j['mandante'] != m:
            res['mando trocado'] += 1; gm, gv = gv, gm
        dd = (d(o['data']) - d(j['data'])).days if j['data'] and o['data'] else None
        dias[dd if dd is None or abs(dd) <= 1 else ('>1' if abs(dd) <= 7 else '>7')] += 1
        if dd is not None and abs(dd) > 1:
            linhas.append(('DATA', j['data'], o['data'], dd, j['mandante'], j['visitante'], f"{j['gols_mandante']}-{j['gols_visitante']}", j['rodada'], 'ogol ' + o['fase'], o['url']))
        if j['gols_mandante'] == '':
            res['pacote sem placar ' + j['resultado_especial']] += 1
            linhas.append(('PACOTE SEM PLACAR', j['data'], j['mandante'], j['visitante'], j['resultado_especial'], f'ogol {gm}-{gv}', o['url']))
        elif (int(j['gols_mandante']), int(j['gols_visitante'])) != (gm, gv):
            res['placar diferente'] += 1
            linhas.append(('PLACAR', j['data'], j['mandante'], j['visitante'], f"pacote {j['gols_mandante']}-{j['gols_visitante']}", f'ogol {gm}-{gv}', j['resultado_especial'], j['observacao'][:60], o['url']))
        else:
            res['placar igual'] += 1
        if j['mandante'] != m:
            linhas.append(('MANDO', j['data'], j['mandante'], j['visitante'], 'ogol: ' + o['mandante'] + ' em casa', o['url']))
    sobra = [j for k, l in pj.items() if k[0] == t for j in l if j['id'] not in usados]
    print('==', t, 'ogol', len(og), dict(res), 'dias ogol-pacote:', dict(dias), '| pacote sem par no ogol:', len(sobra))
    for x in linhas:
        print('  ', *x, sep=' | ')
    for j in sobra:
        print('   PACOTE SEM OGOL', j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'], sep=' | ')
