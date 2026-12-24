"""Revisão BRB1 (24/12/2026; a partir de revisao/BRB1/comparar_ogol_par.py, copiado de revisao/VIN1): compara os jogos do ogol
(cache da coleta, data/cache/ogol-brb-1/<id>.json, baixado só para os escudos) com o pacote da brb-1 em TODAS as edições que o
ogol tem (2006 a 2026). Casa por temporada + par de clubes (sem olhar a data) e, quando o par joga mais de uma vez, pela data
mais próxima. Diz placar (alinhado ao mando), mando e dias de diferença. Resumo por edição e por década.
Só leitura. Uso (raiz): python -I revisao/BRB1/comparar_ogol.py [--detalhe]"""
import csv, json, sys
from collections import Counter, defaultdict
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/brb-1/pacote/'
DET = '--detalhe' in sys.argv
mapa = {'Haggart Hall FC': 'Haggatt Hall', 'Tudor Bridge FC': 'Tudor Bridge'}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
pj = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pj[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
d = lambda s: date.fromisoformat(s[:10]) if s else None
eds = {str(e['id']): e['nome'] for e in json.load(open('data/cache/ogol-brb-1/edicoes.json', encoding='utf-8'))}
tot = Counter(); dec = defaultdict(Counter)
for oid, t in sorted(eds.items(), key=lambda x: x[1]):
    try:
        og = json.load(open(f'data/cache/ogol-brb-1/{oid}.json', encoding='utf-8'))
    except FileNotFoundError:
        continue
    if not og:
        continue
    res = Counter(); dias = Counter(); usados = set(); linhas = []
    for o in sorted(og, key=lambda o: o['data'] or ''):
        m, v = mapa[o['mandante']], mapa[o['visitante']]
        if o['gols_mandante'] is None:
            res['ogol sem placar'] += 1
            continue
        cands = [j for j in pj[(t, frozenset((m, v)))] if j['id'] not in usados]
        if not cands:
            res['sem par'] += 1; linhas.append(('SEM PAR', o['data'], m, v, o['gols_mandante'], o['gols_visitante'], o['fase'], o['url'])); continue
        # casa pela data mais próxima (com tolerância de 1 ano: em 2019 o pacote põe out-dez de 2018 em 2019, BRB1-008, e o
        # erro de ano trocaria os pares); empate de data: o mesmo mando
        def chave(j):
            if not (j['data'] and o['data']):
                return (999, j['mandante'] != m)
            dd = (d(j['data']) - d(o['data'])).days
            return (min(abs(dd), abs(dd - 365), abs(dd + 365)), j['mandante'] != m)
        j = min(cands, key=chave)
        usados.add(j['id'])
        res['casados'] += 1
        gm, gv = o['gols_mandante'], o['gols_visitante']
        if j['mandante'] != m:
            res['mando trocado'] += 1; gm, gv = gv, gm
            linhas.append(('MANDO', j['data'], j['mandante'], j['visitante'], 'ogol: ' + o['mandante'] + ' em casa', o['url']))
        dd = (d(o['data']) - d(j['data'])).days if j['data'] and o['data'] else None
        dias['sem data no pacote' if dd is None else (dd if abs(dd) <= 1 else ('2-7' if abs(dd) <= 7 else '>7'))] += 1
        if dd is not None and abs(dd) > 300:
            res['data com ano diferente'] += 1
        if dd is not None and abs(dd) > 1:
            linhas.append(('DATA', j['data'], o['data'][:10], dd, j['mandante'], j['visitante'], f"{j['gols_mandante']}-{j['gols_visitante']}", 'rod', j['rodada'], 'ogol ' + str(o['fase']), o['url']))
        if dd is None:
            linhas.append(('PACOTE SEM DATA', o['data'][:10], j['mandante'], j['visitante'], j['observacao'][:60], o['url']))
        if j['gols_mandante'] == '':
            res['pacote sem placar ' + j['resultado_especial']] += 1
            linhas.append(('PACOTE SEM PLACAR', j['data'], j['mandante'], j['visitante'], j['resultado_especial'], f'ogol {gm}-{gv}', o['url']))
        elif (int(j['gols_mandante']), int(j['gols_visitante'])) != (gm, gv):
            res['placar diferente'] += 1
            linhas.append(('PLACAR', j['data'], j['mandante'], j['visitante'], f"pacote {j['gols_mandante']}-{j['gols_visitante']}", f'ogol {gm}-{gv}', j['resultado_especial'], j['observacao'][:70], o['url']))
        else:
            res['placar igual'] += 1
            if dd is not None and abs(dd) <= 1:
                res['placar e data (±1) iguais'] += 1
    sobra = [j for k, l in pj.items() if k[0] == t for j in l if j['id'] not in usados]
    res['pacote sem par no ogol'] = len(sobra)
    tot.update(res)
    dec[t[:3] + '0s'].update(res)
    print('==', t, 'ogol', len(og), dict(res), 'dias ogol-pacote:', dict(dias))
    if DET:
        for x in linhas:
            print('  ', *x, sep=' | ')
        for j in sobra:
            print('   PACOTE SEM OGOL', j['data'], j['fase'], j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante'], j['resultado_especial'], j['observacao'][:60], sep=' | ')
print('TOTAL', dict(tot))
for k in sorted(dec):
    print('DÉCADA', k, dict(dec[k]))
