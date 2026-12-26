"""Revisão GEO1 (cópia de revisao/KAZ1): para cada placar do TM diferente do pacote, testa se trocar pelo do TM melhora a conferência com
as tabelas publicadas do pacote (linha a linha, por fase/grupo). Uso (raiz): python -I revisao/KAZ1/testa_tm.py kaz-1"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
part = defaultdict(list)
for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    part[j['temporada']].append(j)
pub = defaultdict(list)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    pub[r['temporada']].append(r)


def calc(js):
    t = defaultdict(lambda: [0] * 6)
    for j in js:
        if j['gols_mandante'] == '':
            continue
        a, b = int(j['gols_mandante']), int(j['gols_visitante'])
        for c, gp, gc in ((j['mandante'], a, b), (j['visitante'], b, a)):
            x = t[c]; x[0] += 1; x[1 + (0 if gp > gc else 1 if gp == gc else 2)] += 1; x[4] += gp; x[5] += gc
    return t


def conta(ano, js):
    """linhas publicadas (todas as fontes) que fecham com os jogos da mesma fase/grupo"""
    ok = 0
    por = defaultdict(list)
    for j in js:
        por[(j['fase'], j['grupo'])].append(j)
        if j['grupo']:
            por[(j['fase'], '')].append(j)
    for r in pub[ano]:
        g = por.get((r['fase'], r['grupo'])) or por.get((r['fase'], '')) or js
        t = calc(g)
        if tuple(t.get(r['clube'], [])) == tuple(int(r[k]) for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra')):
            ok += 1
    return ok


txt = open(f"revisao/{ {'kaz-1':'KAZ1','geo-1':'GEO1'}[slug] }/comparar_tm.txt", encoding='utf-8').read()
ano = None
trocas = defaultdict(list)
for lin in txt.splitlines():
    m = re.match(r'## (\S+):', lin)
    if m:
        ano = m.group(1)
        continue
    m = re.match(r'  placar: (\(sem data\)|\S+) (.+?) x (.+?): pacote (\d+)-(\d+) \((.*?)\) \| TM (\d+)-(\d+)', lin)
    if m:
        trocas[ano].append(m.groups())
for ano, ts in trocas.items():
    js = part[ano]
    base = conta(ano, js)
    novo_all = list(js)
    linhas = []
    for data, M, V, a, b, fonte, c, d in ts:
        alvo = [k for k, j in enumerate(js) if j['mandante'] == M and j['visitante'] == V and j['gols_mandante'] != '' and (int(j['gols_mandante']), int(j['gols_visitante'])) == (int(a), int(b))]
        if not alvo:
            linhas.append(f"  não achei {M} x {V} {a}-{b}")
            continue
        k = alvo[0]
        novo = list(js)
        novo[k] = dict(js[k], gols_mandante=c, gols_visitante=d)
        novo_all[k] = dict(js[k], gols_mandante=c, gols_visitante=d)
        dep = conta(ano, novo)
        linhas.append(f"  {M} x {V} ({js[k]['fase']}, {js[k]['data'] or 'sem data'}): pacote {a}-{b} ({fonte}), TM {c}-{d}: sozinho {base} -> {dep} {'MELHORA' if dep > base else 'piora' if dep < base else 'igual'}")
    tot = conta(ano, novo_all)
    print(f"## {ano}: {len(ts)} placares do TM diferentes; linhas publicadas que fecham: pacote {base} de {len(pub[ano])}, com todos os do TM {tot}")
    for l in linhas:
        print(l)
