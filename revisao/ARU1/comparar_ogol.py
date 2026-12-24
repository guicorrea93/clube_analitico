"""Revisão do grupo de 24/12/2026 (adaptado de revisao/VIN1/comparar_ogol_par.py): compara os jogos do ogol (cache da
coleta, data/cache/ogol-<slug>/<edição>.json, que a coleta usou só para os escudos) com o pacote. Cada edição do ogol é
ligada à temporada do pacote que mais casa jogos (par de clubes e data a até 3 dias). Os jogos casam por temporada + par de
clubes (sem olhar a data) e, quando o par joga mais de uma vez, pela data mais próxima. Diz placar (alinhado ao mando),
mando e dias de diferença. Clubes pelo nome do ogol em clubes.csv (nomes_fonte "ogol:"). Só leitura.
Uso (raiz): python -I revisao/ARU1/comparar_ogol.py <slug> [-v]"""
import csv, glob, json, os, sys
from collections import Counter, defaultdict
from datetime import date

sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
V = '-v' in sys.argv
P = f'data/coleta/{S}/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
pj = defaultdict(list)
porT = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pj[(j['temporada'], frozenset((j['mandante'], j['visitante'])))].append(j)
    porT[j['temporada']].append(j)
def d(s):
    try:
        return date.fromisoformat(s) if s else None
    except ValueError:  # o ogol tem datas "0000-..."
        return None
tot = Counter()
for f in sorted(glob.glob(f'data/cache/ogol-{S}/*.json')):
    if os.path.basename(f) == 'edicoes.json':
        continue
    og = json.load(open(f, encoding='utf-8'))
    if not isinstance(og, list) or not og:
        continue
    # temporada do pacote que mais casa
    melhor, n_m = None, 0
    for t, js in porT.items():
        n = 0
        for o in og:
            m, v = mapa.get(o['mandante']), mapa.get(o['visitante'])
            if not (m and v and d(o['data'])):
                continue
            if any({j['mandante'], j['visitante']} == {m, v} and d(j['data']) and abs((d(j['data']) - d(o['data'])).days) <= 3 for j in js):
                n += 1
        if n > n_m:
            melhor, n_m = t, n
    t = melhor
    res = Counter(); dias = Counter(); usados = set(); linhas = []
    sem_nome = Counter()
    for o in sorted(og, key=lambda o: o['data'] or ''):
        m, v = mapa.get(o['mandante']), mapa.get(o['visitante'])
        if not (m and v):
            sem_nome[o['mandante'] if not m else o['visitante']] += 1
            res['clube sem nome do ogol'] += 1
            continue
        cands = [j for j in pj[(t, frozenset((m, v)))] if j['id'] not in usados]
        if not cands:
            res['sem par no pacote'] += 1
            linhas.append(('SEM PAR', o['data'], m, v, o['resultado'], o['fase'], o['url']))
            continue
        j = min(cands, key=lambda j: abs((d(j['data']) - d(o['data'])).days) if d(j['data']) and d(o['data']) else 999)
        usados.add(j['id'])
        res['casados'] += 1
        gm, gv = o['gols_mandante'], o['gols_visitante']
        if j['mandante'] != m:
            res['mando trocado'] += 1
            gm, gv = gv, gm
            linhas.append(('MANDO', j['data'], j['mandante'], j['visitante'], 'ogol: ' + o['mandante'] + ' em casa', o['url']))
        dd = (d(o['data']) - d(j['data'])).days if d(j['data']) and d(o['data']) else None
        dias['sem data' if dd is None else (dd if abs(dd) <= 1 else ('2-7' if abs(dd) <= 7 else '>7'))] += 1
        if dd is not None and abs(dd) > 1:
            linhas.append(('DATA', j['data'], o['data'], dd, j['mandante'], j['visitante'], j['fase'], o['url']))
        if j['gols_mandante'] == '' or gm is None:
            res['sem placar em um dos dois'] += 1
            linhas.append(('SEM PLACAR', j['data'], j['mandante'], j['visitante'], j['resultado_especial'], f'ogol {o["resultado"]}', o['url']))
        elif (int(j['gols_mandante']), int(j['gols_visitante'])) != (gm, gv):
            res['placar diferente'] += 1
            linhas.append(('PLACAR', j['data'], j['mandante'], j['visitante'], f"pacote {j['gols_mandante']}-{j['gols_visitante']} {j['resultado_especial']}",
                           f'ogol {gm}-{gv}', j['observacao'][:70], o['url']))
        else:
            res['placar igual'] += 1
    sobra = [j for j in porT[t] if j['id'] not in usados]
    tot.update(res)
    print(f'== ogol {os.path.basename(f)} -> {t}: ogol {len(og)} jogos, pacote {len(porT[t])}; {dict(res)}; '
          f'dias ogol-pacote {dict(dias)}; pacote sem par no ogol {len(sobra)}; sem nome: {dict(sem_nome)}')
    for x in linhas:
        if V or x[0] in ('PLACAR', 'SEM PAR', 'SEM PLACAR') or (x[0] == 'DATA' and abs(x[3]) > 7):
            print('   ', *x, sep=' | ')
print('TOTAL', S, dict(tot))
