"""RC6/OC3 (24/12/2026): regressão do pacote atual contra o da 1ª revisão de 23/12 (80eeaa61), por edição:
campeão, vice, co_campeão, 3º, nº de jogos, nº de gols, nº de clubes na classificação, datas vazias, datas fora da
janela, clubes novos/sumidos; e, jogo a jogo (casado pela temporada + 1ª fonte do fonte_id), o que mudou (fase, clubes, placar, especial, data).
Só leitura. Uso: python -I revisao/RC6/OC3/regressao.py <pacote_antigo> <pacote_atual> [detalhe]"""
import csv, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
A, B = sys.argv[1], sys.argv[2]
DET = len(sys.argv) > 3


def ler(p, n):
    try:
        return list(csv.DictReader(open(p + '/' + n, encoding='utf-8')))
    except FileNotFoundError:
        return []


def resumo(p):
    eds = {e['temporada']: e for e in ler(p, 'edicoes.csv')}
    js = defaultdict(list)
    for j in ler(p, 'partidas.csv'):
        js[j['temporada']].append(j)
    cf = defaultdict(list)
    for r in ler(p, 'classificacao_final.csv'):
        cf[r['temporada']].append(r)
    out = {}
    for t, e in eds.items():
        L = js[t]
        g = sum(int(j['gols_mandante'] or 0) + int(j['gols_visitante'] or 0) for j in L)
        a0, a1 = int(e['ano_inicio']), int(e['ano_fim'] or e['ano_inicio'])
        fora = sum(1 for j in L if j['data'] and not (a0 <= int(j['data'][:4]) <= a1))
        tab = sorted(cf[t], key=lambda r: int(r['posicao']))
        out[t] = dict(campeao=e['campeao'], vice=e['vice'], co=e.get('co_campeao', ''),
                      terceiro=tab[2]['clube'] if len(tab) > 2 else '', jogos=len(L), gols=g, cf=len(tab),
                      sem_data=sum(1 for j in L if not j['data']), fora=fora,
                      especiais=dict(Counter(j['resultado_especial'] for j in L if j['resultado_especial'])),
                      clubes={x for j in L for x in (j['mandante'], j['visitante'])})
    return out


ra, rb = resumo(A), resumo(B)
for t in sorted(set(ra) | set(rb)):
    a, b = ra.get(t), rb.get(t)
    if not a or not b:
        print(t, 'EDIÇÃO', 'nova' if b else 'sumiu')
        continue
    dif = [f"{k}: {a[k]!r} -> {b[k]!r}" for k in a if k != 'clubes' and a[k] != b[k]]
    novos, sumidos = b['clubes'] - a['clubes'], a['clubes'] - b['clubes']
    if novos: dif.append(f"clubes novos: {sorted(novos)}")
    if sumidos: dif.append(f"clubes sumidos: {sorted(sumidos)}")
    if dif:
        print(t, ' | '.join(dif))
ca = {c['clube'] for c in ler(A, 'clubes.csv')}
cb = {c['clube'] for c in ler(B, 'clubes.csv')}
print('clubes.csv novos:', sorted(cb - ca))
print('clubes.csv sumidos:', sorted(ca - cb))
if DET:
    ja = {j['temporada'] + '/' + j['fonte_id'].split('|')[0]: j for j in ler(A, 'partidas.csv')}
    jb = {j['temporada'] + '/' + j['fonte_id'].split('|')[0]: j for j in ler(B, 'partidas.csv')}
    print('jogos só no antigo:', [(k, ja[k]['id'], ja[k]['mandante'], ja[k]['visitante']) for k in ja if k not in jb])
    print('jogos só no atual:', [(k, jb[k]['id'], jb[k]['mandante'], jb[k]['visitante']) for k in jb if k not in ja])
    cnt = Counter()
    for k in ja:
        if k in jb:
            x, y = ja[k], jb[k]
            for c in ('fase', 'grupo', 'data', 'mandante', 'visitante', 'gols_mandante', 'gols_visitante',
                      'penaltis_mandante', 'penaltis_visitante', 'resultado_especial', 'gols_texto', 'observacao'):
                if x[c] != y[c]:
                    cnt[c] += 1
                    if c not in ('gols_texto', 'observacao', 'grupo'):
                        print('MUDOU', y['id'], c, repr(x[c]), '->', repr(y[c]), '|', y['mandante'], 'x', y['visitante'])
    print('campos mudados (jogos):', dict(cnt))
