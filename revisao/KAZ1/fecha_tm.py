"""Revisão KAZ1/GEO1: a tabela calculada com os jogos do TM e com os do pacote, contra as tabelas publicadas do pacote
(Wikipédia en/RSSSF) e contra a tabela do próprio TM. Diz quem fecha. Só temporadas de fase única.
Uso (raiz): python -I revisao/KAZ1/fecha_tm.py kaz-1 1994 1995 ..."""
import csv, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/KAZ1')
import tm, tm_tabela
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
pref = {'kaz-1': 'KAZ1', 'geo-1': 'GEO1'}[slug]
part = defaultdict(list)
for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    part[j['temporada']].append(j)
pub = defaultdict(lambda: defaultdict(dict))
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    pub[r['temporada']][r['fonte'].split('/')[2]][r['clube']] = tuple(int(r[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra'))


def tabela(js, M='mandante', V='visitante', GM='gols_mandante', GV='gols_visitante'):
    t = defaultdict(lambda: [0] * 6)
    for j in js:
        if j[GM] in ('', None):
            continue
        a, b = int(j[GM]), int(j[GV])
        for c, gp, gc in ((j[M], a, b), (j[V], b, a)):
            x = t[c]
            x[0] += 1
            x[1 + (0 if gp > gc else 1 if gp == gc else 2)] += 1
            x[4] += gp
            x[5] += gc
    return {k: tuple(v) for k, v in t.items()}


for ano in sys.argv[2:]:
    tj = tm.ler(f"data/cache/revisao/{pref}/tm_gesamtspielplan_{ano.replace('/', '-')}.html")
    pj = [j for j in part[ano] if j['fase'] in ('Liga', 'Fase regular', 'Primeira fase')]
    tp = tabela(pj)
    # mapa TM -> chave pelo número de jogos iguais
    voto = defaultdict(Counter)
    for a in tj:
        for b in pj:
            if b['gols_mandante'] != '' and (int(b['gols_mandante']), int(b['gols_visitante'])) == (a['gm'], a['gv']):
                voto[a['m']][b['mandante']] += 1
                voto[a['v']][b['visitante']] += 1
    mapa = {n: c.most_common(1)[0][0] for n, c in voto.items()}
    for a in tj:
        a['M'], a['V'] = mapa.get(a['m'], a['m']), mapa.get(a['v'], a['v'])
    tt = tabela(tj, 'M', 'V', 'gm', 'gv')
    tab_tm = {mapa.get(r['nome'], r['nome']): (r['j'], r['v'], r['e'], r['d'], r['gp'], r['gc']) for r in tm_tabela.ler(f"data/cache/revisao/{pref}/tm_tabelle_{ano.replace('/', '-')}.html")}
    print(f'## {ano}')
    for fonte, tab in list(pub[ano].items()) + [('tabela TM', tab_tm)]:
        okp = sum(1 for c, v in tab.items() if tp.get(c) == v)
        okt = sum(1 for c, v in tab.items() if tt.get(c) == v)
        print(f'  {fonte}: {len(tab)} clubes; fecha com os jogos do pacote: {okp}; com os jogos do TM: {okt}')
