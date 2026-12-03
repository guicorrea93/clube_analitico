# compara pacote x site (campeao/vice, ordem e numeros da classificacao, jogos por edicao)
from base import *
from collections import Counter
for s in ['chi-1','col-1','per-1','ecu-1']:
    d = site(s); eds = {e['id']: e for e in d['EDS']}
    ED = {str(x['ano']) + ('' if not x.get('t') else ' ' + x['t']): x for x in d['ED']}
    pe = {e['temporada']: e for e in pac(s, 'edicoes')}
    cf = {}
    for r in pac(s, 'classificacao_final'): cf.setdefault(r['temporada'], []).append(r)
    np = Counter(r['temporada'] for r in pac(s, 'partidas'))
    dif = Counter(); ex = {}
    print(s, 'ids site ex.', list(eds)[:3], 'ED keys ex', list(ED)[:3], len(set(eds) ^ set(pe)))
    for t, e in pe.items():
        x = eds.get(t)
        if not x: dif['falta_ed'] += 1; ex.setdefault('falta', t); continue
        tab = x['tab']
        ordem_site = [r[0] for r in tab if r[1] is not None]
        ordem_pac = [r['clube'] for r in sorted(cf.get(t, []), key=lambda r: int(r['posicao']))]
        if ordem_site != ordem_pac: dif['ordem'] += 1; ex.setdefault('ordem', (t, ordem_pac[:5], ordem_site[:5]))
        for r in tab:
            p = next((q for q in cf.get(t, []) if q['clube'] == r[0]), None)
            if p and p['jogos'] and r[2] != int(p['jogos']): dif['J'] += 1; ex.setdefault('J', (t, r[0], p['jogos'], r[2]))
        if x['j'] != np[t]: dif['njogos'] += 1; ex.setdefault('nj', []).append((t, np[t], x['j']))
    # ED campeao/vice
    for x in d['ED']:
        pass
    print('  ', dict(dif)); [print('    ', k, v) for k, v in ex.items()]
    print('   ED ex:', d['ED'][-1])
