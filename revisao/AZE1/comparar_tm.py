"""Revisão ARM1/AZE1/MDA1 (25/12/2026): compara os jogos do PACOTE com o calendário do transfermarkt (gesamtspielplan,
fonte que a coleta não usou). Baixa o que faltar (cache data/cache/revisao/<P>/tm_<saison>.html).
Casa os nomes por votos (mesma data e mesmo placar) e os jogos pelo par de clubes, na data mais próxima.
Uso (raiz): python -I revisao/ARM1/comparar_tm.py <slug> <PREFIXO> <codigo_tm> <slug_tm> <temporada>[,<temporada>...]"""
import csv, sys, datetime as dt
from collections import Counter, defaultdict
sys.path.insert(0, 'revisao/ARM1')
import tm
from baixar import baixar

sys.stdout.reconfigure(encoding='utf-8')
slug, P, cod, slug_tm, temps = sys.argv[1:6]
js = defaultdict(list)
for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    js[j['temporada']].append(j)
d = lambda s: dt.date.fromisoformat(s)
tot = Counter()
for t in temps.split(','):
    t, _, saison = t.partition('=')
    saison = saison or t.split('/')[0]
    cam = baixar(P, f'tm_{saison}.html', f'https://www.transfermarkt.com/{slug_tm}/gesamtspielplan/wettbewerb/{cod}/saison_id/{saison}')
    if not cam:
        print(t, 'sem página do transfermarkt'); continue
    tj = [x for x in tm.ler(cam) if x['gm'] is not None and x['data']]
    pj = [j for j in js[t] if j['data']]
    votos = defaultdict(Counter)
    for x in tj:
        for j in pj:
            if abs((d(j['data']) - d(x['data'])).days) <= 1 and str(x['gm']) == j['gols_mandante'] and str(x['gv']) == j['gols_visitante']:
                votos[x['m']][j['mandante']] += 1
                votos[x['v']][j['visitante']] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 2}
    usados = set()
    n = Counter()
    # 1ª passada: mesmo par e data a até 1 dia (separa os jogos repetidos do mesmo mando)
    pre = {}
    for k, x in enumerate(tj):
        m, v = mapa.get(x['m']), mapa.get(x['v'])
        for i, j in enumerate(js[t]):
            if i in usados or not j['data']:
                continue
            if {j['mandante'], j['visitante']} == {m, v} and abs((d(j['data']) - d(x['data'])).days) <= 1:
                pre[k] = i; usados.add(i); break
    usados = set()
    for k, x in enumerate(tj):
        m, v = mapa.get(x['m']), mapa.get(x['v'])
        if not m or not v:
            n['sem nome'] += 1; print(t, 'NOME?', x['data'], x['m'], x['v'], x['res']); continue
        reservados = set(pre.values()) - {pre.get(k)}
        if k in pre:
            cand = [pre[k]] if js[t][pre[k]]['mandante'] == m else []
            inv = not cand
            if inv:
                cand = [pre[k]]
        else:
            cand = []
        if not cand:
            cand = [i for i, j in enumerate(js[t]) if i not in usados and i not in reservados and j['mandante'] == m and j['visitante'] == v]
            inv = False
        if not cand:
            cand = [i for i, j in enumerate(js[t]) if i not in usados and i not in reservados and j['mandante'] == v and j['visitante'] == m]
            inv = bool(cand)
        if not cand:
            n['sem par'] += 1; print(t, 'SEM PAR', x['data'], m, x['gm'], x['gv'], v); continue
        i = min(cand, key=lambda i: abs((d(js[t][i]['data']) - d(x['data'])).days) if js[t][i]['data'] else 999) if len(cand) > 1 else cand[0]
        usados.add(i)
        j = js[t][i]
        n['casados'] += 1
        pg = (j['gols_mandante'], j['gols_visitante'])
        tg = (str(x['gv']), str(x['gm'])) if inv else (str(x['gm']), str(x['gv']))
        if inv:
            n['mando invertido'] += 1
        if pg != tg:
            n['placar diferente'] += 1
            print(t, 'PLACAR', j['data'] or 'sem data', f"{j['mandante']} {pg[0]}-{pg[1]} {j['visitante']}", '| tm', x['data'], x['m'], x['res'], '| re:', j['resultado_especial'], '| obs:', j['observacao'][:80], '| inv' if inv else '')
        if j['data']:
            dd = abs((d(j['data']) - d(x['data'])).days)
            n['com data'] += 1
            if dd == 0:
                n['data igual'] += 1
            elif dd == 1:
                n['data 1 dia'] += 1
            else:
                n['data diferente'] += 1
                print(t, 'DATA', j['data'], f"{j['mandante']} x {j['visitante']}", '| tm', x['data'])
        else:
            n['pacote sem data'] += 1
            print(t, 'SEM DATA NO PACOTE', f"{j['mandante']} {pg[0]}-{pg[1]} {j['visitante']}", '| tm', x['data'], x['res'])
    sobra = [j for i, j in enumerate(js[t]) if i not in usados]
    n['pacote sem par no tm'] = len(sobra)
    print(t, dict(n), '| tm jogos', len(tj), '| pacote', len(js[t]))
    tot.update(n)
print('TOTAL', dict(tot))
