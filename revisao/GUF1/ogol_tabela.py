"""Revisão GUF1 (24/12/2026): monta a tabela de uma edição com os jogos do ogol (cache da coleta) e compara com a
classificacao_final.csv do pacote. Uso (raiz): python -I revisao/CAY1/ogol_tabela.py <slug> <id_edicao_ogol> <temporada> [pv pe pd]"""
import csv, json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug, eid, temp = sys.argv[1:4]
pv, pe, pd = (int(x) for x in sys.argv[4:7]) if len(sys.argv) > 6 else (3, 1, 0)
P = f'data/coleta/{slug}/pacote/'
mapa = {}
for r in csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')):
    for nf in r['nomes_fonte'].split('|'):
        if nf.startswith('ogol:'):
            mapa[nf.split(':')[1]] = r['clube']
T = defaultdict(lambda: [0] * 7)
n = 0
for o in json.load(open(f'data/cache/ogol-{slug}/{eid}.json', encoding='utf-8')):
    if o.get('gols_mandante') is None:
        continue
    n += 1
    m, v = mapa.get(o['mandante'], '?' + o['mandante']), mapa.get(o['visitante'], '?' + o['visitante'])
    a, b = o['gols_mandante'], o['gols_visitante']
    for c, gp, gc in ((m, a, b), (v, b, a)):
        t = T[c]; t[0] += 1; t[4] += gp; t[5] += gc
        if gp > gc: t[1] += 1; t[6] += pv
        elif gp == gc: t[2] += 1; t[6] += pe
        else: t[3] += 1; t[6] += pd
pac = {r['clube']: r for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')) if r['temporada'] == temp}
print(f'{temp}: {n} jogos com placar no ogol')
iguais = 0
for c, t in sorted(T.items(), key=lambda x: (-x[1][6], -(x[1][4] - x[1][5]))):
    r = pac.get(c)
    pr = [r[k] for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')] if r else None
    ok = pr == [str(x) for x in t]
    iguais += ok
    print(('OK ' if ok else 'DIF'), c, t, '| pacote:', (r['posicao'] + 'º ' + ' '.join(pr)) if r else '-', r['situacao'] if r else '')
for c in pac:
    if c not in T:
        print('só no pacote:', c)
print('linhas iguais:', iguais, 'de', len(pac))
