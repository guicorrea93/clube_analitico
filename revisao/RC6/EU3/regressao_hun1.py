"""RC6 EU3: regressão da hun-1, pacote do commit 773deb0b (OLD, cópia em SCRATCH/RC6/EU3/old) x pacote atual.
Uso (raiz): python -I revisao/RC6/EU3/regressao_hun1.py <pasta_old> > revisao/RC6/EU3/regressao_hun1.txt"""
import csv, re, sys
from collections import defaultdict, Counter

sys.stdout.reconfigure(encoding='utf-8')
OLD = sys.argv[1]
NEW = 'data/coleta/hun-1/pacote'


def rd(p, f):
    return list(csv.DictReader(open(f'{p}/{f}.csv', encoding='utf-8')))


def resumo(p):
    eds = {r['temporada']: r for r in rd(p, 'edicoes')}
    cf = defaultdict(list)
    for r in rd(p, 'classificacao_final'):
        cf[r['temporada']].append(r)
    pt = defaultdict(list)
    for r in rd(p, 'partidas'):
        pt[r['temporada']].append(r)
    out = {}
    for t, e in eds.items():
        c = sorted(cf[t], key=lambda r: int(r['posicao']))
        ps = pt[t]
        gols = 0
        for r in ps:
            try:
                gols += int(r['gols_mandante'] or 0) + int(r['gols_visitante'] or 0)
            except ValueError:
                pass
        a0, a1 = int(e['ano_inicio']), int(e['ano_fim'])
        fora = []
        for r in ps:
            d = r['data']
            if d:
                y = int(d[:4])
                if y < a0 or y > a1 + (0 if a0 == a1 else 0):
                    fora.append(f"{d} {r['mandante']} x {r['visitante']}")
        out[t] = dict(
            campeao=e['campeao'], vice=e['vice'], terceiro=c[2]['clube'] if len(c) > 2 else '',
            cf_campeao=c[0]['clube'] if c else '', n_jogos=len(ps), gols=gols, n_cf=len(c),
            vazias=sum(1 for r in ps if not r['data']), fora=fora,
            rebaixados=sorted(r['clube'] for r in c if r['situacao'] == 'rebaixado'),
            clubes_cf=set(r['clube'] for r in c),
            clubes_j=set(r['mandante'] for r in ps) | set(r['visitante'] for r in ps),
            especial=sum(1 for r in ps if r['resultado_especial']),
            fases=Counter(r['fase'] for r in ps),
            linhas={r['clube']: (r['posicao'], r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'],
                                 r['gols_contra'], r['pontos'], r['ajuste_pontos'], r['situacao']) for r in c},
        )
    return out


o, n = resumo(OLD), resumo(NEW)
print('edições: old', len(o), 'new', len(n), '| só old', sorted(set(o) - set(n)), '| só new', sorted(set(n) - set(o)))
print('jogos: old', sum(v['n_jogos'] for v in o.values()), 'new', sum(v['n_jogos'] for v in n.values()))
print('gols: old', sum(v['gols'] for v in o.values()), 'new', sum(v['gols'] for v in n.values()))
print('datas vazias: old', sum(v['vazias'] for v in o.values()), 'new', sum(v['vazias'] for v in n.values()))
print()
for t in n:
    if t not in o:
        continue
    a, b = o[t], n[t]
    dif = []
    for k in ('campeao', 'vice', 'terceiro', 'cf_campeao', 'n_jogos', 'gols', 'n_cf', 'vazias', 'especial'):
        if a[k] != b[k]:
            dif.append(f'{k}: {a[k]} -> {b[k]}')
    if a['fora'] != b['fora']:
        dif.append(f"fora da janela: {len(a['fora'])} -> {len(b['fora'])} {b['fora'][:5]}")
    if a['rebaixados'] != b['rebaixados']:
        dif.append(f"rebaixados: -{sorted(set(a['rebaixados']) - set(b['rebaixados']))} +{sorted(set(b['rebaixados']) - set(a['rebaixados']))}")
    if a['clubes_cf'] != b['clubes_cf']:
        dif.append(f"clubes classif: -{sorted(a['clubes_cf'] - b['clubes_cf'])} +{sorted(b['clubes_cf'] - a['clubes_cf'])}")
    if a['clubes_j'] != b['clubes_j']:
        dif.append(f"clubes jogos: -{sorted(a['clubes_j'] - b['clubes_j'])} +{sorted(b['clubes_j'] - a['clubes_j'])}")
    if a['fases'] != b['fases']:
        dif.append(f"fases: {dict(a['fases'])} -> {dict(b['fases'])}")
    ml = []
    for c in sorted(set(a['linhas']) & set(b['linhas'])):
        if a['linhas'][c] != b['linhas'][c]:
            ml.append(f"    {c}: {a['linhas'][c]} -> {b['linhas'][c]}")
    if dif or ml:
        print(f'### {t}')
        for d in dif:
            print('  ' + d)
        if ml:
            print(f'  linhas mudadas: {len(ml)}')
            print('\n'.join(ml[:30]))
