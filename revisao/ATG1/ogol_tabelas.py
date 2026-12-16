"""Revisão ATG1 (16/12/2026): para cada temporada do cache do ogol que a coleta baixou (data/cache/ogol-atg-1/*.json, só usado
para os escudos), soma a tabela pelos jogos do ogol e compara com a tabela final publicada pela RSSSF que o pacote guarda
(tabelas_publicadas.csv, linhas sem grupo). Serve para dizer se o ogol fecha (2ª fonte boa) e para ver a 2011/12, que o
pacote deixou só com a tabela. Nomes do ogol -> pacote pela coluna nomes_fonte do clubes.csv; "Goldsmitty Celtic" de 2012/13
vai para o Celtics (o pacote os separa). Só leitura. Uso (raiz): python -I revisao/ATG1/ogol_tabelas.py"""
import csv, glob, json, os, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/atg-1/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
eds = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
pub = defaultdict(dict)
for r in csv.DictReader(open(P + 'tabelas_publicadas.csv', encoding='utf-8')):
    if not r['grupo']:
        pub[r['temporada']][r['clube']] = r


def temporada(datas):
    ds = sorted(datas)
    med = ds[len(ds) // 2]
    y, m = int(med[:4]), int(med[5:7])
    a = y if m >= 7 else y - 1
    return f'{a}/{str(a + 1)[2:]}'


for f in sorted(glob.glob('data/cache/ogol-atg-1/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    if not d or not isinstance(d, list) or 'mandante' not in d[0]:
        continue
    t = temporada([x['data'] for x in d if x.get('data')])
    tab = defaultdict(lambda: [0] * 7)
    sem = 0
    for x in d:
        m, v = mapa.get(x['mandante']), mapa.get(x['visitante'])
        if t == '2012/13':
            m = 'Celtics' if x['mandante'] == 'Goldsmitty Celtic' else m
            v = 'Celtics' if x['visitante'] == 'Goldsmitty Celtic' else v
        gm, gv = x.get('gols_mandante'), x.get('gols_visitante')
        if gm is None or gv is None:
            sem += 1
            continue
        for c, a, b in ((m, gm, gv), (v, gv, gm)):
            r = tab[c]
            r[0] += 1; r[4] += a; r[5] += b
            if a > b: r[1] += 1; r[6] += 3
            elif a == b: r[2] += 1; r[6] += 1
            else: r[3] += 1
    p = pub.get(t, {})
    iguais = 0
    difs = []
    for c, r in sorted(tab.items(), key=lambda kv: -kv[1][6]):
        q = p.get(c)
        if not q:
            difs.append(f'{c} {r} (sem linha publicada)')
            continue
        qq = [int(q[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')]
        if qq == r:
            iguais += 1
        else:
            difs.append(f'{c} ogol {r} RSSSF {qq}')
    print(f'{t} ({os.path.basename(f)}): {len(d)} jogos do ogol, {sem} sem placar; clubes iguais à tabela da RSSSF: {iguais} de {len(tab)}')
    for x in difs:
        print('   ', x)
