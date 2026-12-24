"""Revisão BER1 (24/12/2026): compara os jogos do ogol (cache da coleta, data/cache/ogol-ber-1/<id>.json, baixado só para os
escudos) com o pacote da ber-1, edição por edição (2006/07 a 2025/26, menos 2020/21 vazia), casando por temporada + par de
clubes (sem olhar a data) e, quando o par joga mais de uma vez, pela data mais próxima. Diz placar (alinhado ao mando),
mando e dias de diferença; e a soma dos jogos do ogol (campeão e vice). Cópia adaptada de revisao/VIN1/comparar_ogol_par.py.
Só leitura. Uso (raiz): python -I revisao/BER1/comparar_ogol.py"""
import csv, json, sys
from collections import Counter, defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/ber-1/pacote/'
ED = {str(e['id']): e['nome'] for e in json.load(open('data/cache/ogol-ber-1/edicoes.json', encoding='utf-8'))}
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
eds = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
pj = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pj[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
d = lambda s: date.fromisoformat(s) if s else None
tot = Counter(); totdias = Counter()
for oid, t in sorted(ED.items(), key=lambda x: x[1]):
    try:
        og = json.load(open(f'data/cache/ogol-ber-1/{oid}.json', encoding='utf-8'))
    except FileNotFoundError:
        continue
    if not og:
        continue
    res = Counter(); dias = Counter(); usados = set(); linhas = []
    tab = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    for o in sorted(og, key=lambda o: o['data'] or ''):
        m, v = mapa.get(o['mandante'], '?' + o['mandante']), mapa.get(o['visitante'], '?' + o['visitante'])
        gm, gv = o['gols_mandante'], o['gols_visitante']
        if gm is not None and gv is not None:
            for c, a, b in ((m, gm, gv), (v, gv, gm)):
                x = tab[c]; x[0] += 1; x[4] += a; x[5] += b
                x[1 if a > b else 2 if a == b else 3] += 1
        cands = [j for j in pj[(t, frozenset((m, v)))] if j['id'] not in usados]
        if not cands:
            res['sem par'] += 1; linhas.append(('SEM PAR', o['data'], m, v, o['resultado'], o['url'])); continue
        j = min(cands, key=lambda j: abs((d(j['data']) - d(o['data'])).days) if j['data'] and o['data'] else 999)
        usados.add(j['id'])
        res['casados'] += 1
        if j['mandante'] != m:
            res['mando trocado'] += 1; gm, gv = gv, gm
            linhas.append(('MANDO', j['data'], j['mandante'], j['visitante'], 'ogol: ' + o['mandante'] + ' em casa', o['url']))
        dd = (d(o['data']) - d(j['data'])).days if j['data'] and o['data'] else None
        dias[dd if dd is None or abs(dd) <= 1 else ('2-7' if abs(dd) <= 7 else '>7')] += 1
        if dd is None or abs(dd) > 1:
            linhas.append(('DATA', j['data'] or 'sem data', o['data'], dd, j['mandante'], j['visitante'], f"{j['gols_mandante']}-{j['gols_visitante']}", 'rod', j['rodada'], 'ogol ' + o['fase'], j['observacao'][:70], o['url']))
        if gm is None:
            res['ogol sem placar'] += 1
        elif j['gols_mandante'] == '':
            res['pacote sem placar ' + j['resultado_especial']] += 1
            linhas.append(('PACOTE SEM PLACAR', j['data'], j['mandante'], j['visitante'], j['resultado_especial'], f'ogol {gm}-{gv}', j['observacao'][:70], o['url']))
        elif (int(j['gols_mandante']), int(j['gols_visitante'])) != (gm, gv):
            res['placar diferente'] += 1
            linhas.append(('PLACAR', j['data'], j['mandante'], j['visitante'], f"pacote {j['gols_mandante']}-{j['gols_visitante']}", f'ogol {gm}-{gv}', j['resultado_especial'], j['observacao'][:60], o['url']))
        else:
            res['placar igual'] += 1
    sobra = [j for k, l in pj.items() if k[0] == t for j in l if j['id'] not in usados]
    ordem = sorted(tab.items(), key=lambda kv: (-(kv[1][1] * 3 + kv[1][2]), -(kv[1][4] - kv[1][5]), -kv[1][4]))
    c1, c2 = ordem[0][0], ordem[1][0]
    e = eds.get(t, {})
    tit = 'campeão/vice ogol = pacote' if (c1, c2) == (e.get('campeao'), e.get('vice')) else f"DIFERENTE: ogol {c1} / {c2}; pacote {e.get('campeao')} / {e.get('vice')}"
    print('==', t, 'ogol', len(og), dict(res), 'dias ogol-pacote:', dict(dias), '| pacote sem par no ogol:', len(sobra), '|', tit,
          f'({c1} {ordem[0][1][1]*3+ordem[0][1][2]} pts, {c2} {ordem[1][1][1]*3+ordem[1][1][2]})')
    tot.update(res); totdias.update({str(k): v for k, v in dias.items()})
    for x in linhas:
        print('  ', *x, sep=' | ')
    for j in sobra:
        print('   PACOTE SEM OGOL', j['data'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'], j['resultado_especial'], sep=' | ')
print('TOTAL', dict(tot), dict(totdias))
