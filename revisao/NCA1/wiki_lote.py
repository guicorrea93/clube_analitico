"""Revisão NCA1 (24/12/2026): compara em lote o pacote da nca-1 com as páginas de torneio da Wikipédia es do cache
(data/cache/revisao/NCA1/es_<Apertura|Clausura>_<ano>.json): os jogos da fase de liga (matriz "partido_X_Y" e as fichas
{{Partido}}) e a tabela ("Football table": V-E-D, GP-GC, contra a conta dos jogos do pacote). Clubes casados por palavra-chave.
Só leitura. Uso (raiz): python -I revisao/NCA1/wiki_lote.py"""
import csv, glob, json, os, re, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
CH = [('unan', 'UNAN Managua'), ('autónoma', 'UNAN Managua'), ('estel', 'Real Estelí'), ('h&h', 'Club Sport Sébaco'),
      ('export', 'Club Sport Sébaco'), ('diriang', 'Diriangén'), ('ferret', 'Walter Ferretti'), ('juventus', 'Juventus de Managua'),
      ('jalapa', 'ART Jalapa'), ('madriz', 'Real Madriz'), ('ocotal', 'Deportivo Ocotal'), ('chinandega', 'Chinandega FC'),
      ('sébaco', 'Club Sport Sébaco'), ('sebaco', 'Club Sport Sébaco'), ('matagalpa', 'Matagalpa FC'),
      ('rancho', 'Rancho Santana'), ('san marcos', 'San Marcos FC'), ('masachapa', 'San Francisco Masachapa'),
      ('san francisco', 'San Francisco Masachapa'), ('sabanas', 'Las Sabanas'), ('junior', 'Junior de Managua'),
      ('managua', 'Managua FC')]


def nome(x):
    x = re.sub(r'\[\[Archivo:[^\]]*\]\]', '', x).lower()
    return next((n for k, n in CH if k in x), None)


js = list(csv.DictReader(open('data/coleta/nca-1/pacote/partidas.csv', encoding='utf-8')))
tot = defaultdict(int)
for arq in sorted(glob.glob('data/cache/revisao/NCA1/es_*_20[0-9][0-9].json'), key=lambda a: (a[-9:-5], 'Clausura' not in a)):
    tor, ano = os.path.basename(arq)[3:-5].split('_')
    temp = f'{ano} {tor}'
    d = json.load(open(arq, encoding='utf-8'))
    if 'parse' not in d:
        print(temp, 'página não existe'); continue
    t = d['parse']['wikitext']
    t = t if isinstance(t, str) else t['*']
    textos = defaultdict(str)
    for c, txt in re.findall(r'nombre_(\w+)\s*=([^\n]*)', t):
        textos[c] += ' ' + txt.split('|nombre_')[0]
    for c, txt in re.findall(r'gc_(\w+)\s*=\s*\d+\s*<!--([^>]*)-->', t):
        textos[c] += ' ' + txt
    cod = {c: nome(x) for c, x in textos.items() if nome(x)}
    if int(ano) < 2018:
        cod = {k: ('Deportivo Sébaco' if v == 'Club Sport Sébaco' else v) for k, v in cod.items()}
    wk = {}
    for a, b, g1, g2 in re.findall(r'partido_(\w+?)_(\w+?)\s*=\s*(\d+)\s*[-–]\s*(\d+)', t):
        if a in cod and b in cod:
            wk[(cod[a], cod[b])] = (int(g1), int(g2))
    n_mat = len(wk)
    fichas = []
    for bl in re.findall(r'\{\{Partido(.*?)\n\s*\}\}', t, re.S):
        lo = re.search(r'\|\s*local\s*=([^\n]*)', bl)
        vi = re.search(r'\|\s*visita\s*=([^\n]*)', bl)
        rs = re.search(r'\|\s*resultado\s*=\s*\D*?(\d+)\s*[:\-–]\s*(\d+)', bl)
        if lo and vi and rs and nome(lo.group(1)) and nome(vi.group(1)):
            fichas.append((nome(lo.group(1)), nome(vi.group(1)), int(rs.group(1)), int(rs.group(2))))
    pj = [j for j in js if j['temporada'] == temp and j['fase'] == 'Primeira fase']
    todos = {(j['mandante'], j['visitante'], j['gols_mandante'], j['gols_visitante']) for j in js if j['temporada'] == temp}
    f_ok = sum(1 for a, b, g1, g2 in fichas if (a, b, str(g1), str(g2)) in todos)
    f_nao = [f for f in fichas if (f[0], f[1], str(f[2]), str(f[3])) not in todos]
    tot['fichas'] += len(fichas); tot['fichas_ok'] += f_ok
    ok = dif = sem = 0
    linhas = []
    for j in pj:
        k = (j['mandante'], j['visitante'])
        p = (int(j['gols_mandante']), int(j['gols_visitante'])) if j['gols_mandante'] != '' else None
        w = wk.get(k)
        if w is None:
            sem += 1
        elif w == p:
            ok += 1
        else:
            dif += 1
            linhas.append(f'   DIFERENTE {j["data"]} {k[0]} x {k[1]}: pacote {p} {j["resultado_especial"]} {j["observacao"][:50]} | wiki {w}')
    tab = {}
    for c in cod:
        m = {x: re.search(rf'\b{x}_{c}\s*=\s*(\d+)', t) for x in ('ganados', 'empates', 'perdidos', 'gf', 'gc')}
        if all(m.values()):
            tab[cod[c]] = tuple(int(m[x].group(1)) for x in ('ganados', 'empates', 'perdidos', 'gf', 'gc'))
    calc = defaultdict(lambda: [0, 0, 0, 0, 0])
    for j in pj:
        if j['gols_mandante'] == '':
            continue
        gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, a, b in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
            r = calc[c]; r[0 if a > b else 1 if a == b else 2] += 1; r[3] += a; r[4] += b
    tok = sum(1 for c, w in tab.items() if tuple(calc[c]) == w)
    for c, w in tab.items():
        if tuple(calc[c]) != w:
            linhas.append(f'   TABELA {c}: wiki {w} | pacote {tuple(calc[c])}')
    print(f'{temp}: {len(pj)} jogos no pacote; fichas {{{{Partido}}}} da wiki (todas as fases): {len(fichas)}, {f_ok} com o mesmo jogo e placar no pacote {f_nao}; matriz {n_mat}; casados {ok + dif}: iguais {ok}, '
          f'diferentes {dif}; tabela: {tok} de {len(tab)} linhas iguais; códigos sem clube: {sorted(set(textos) - set(cod))}')
    if linhas:
        print('\n'.join(linhas))
    tot['jogos'] += ok + dif; tot['iguais'] += ok; tot['tab'] += len(tab); tot['tab_ok'] += tok
print(dict(tot))
