"""SA10 (RC6, 29/12): regressão do pacote no commit atual contra 06582ab0 (Bolívia e Paraguai).

Uso: python revisao/RC6/SA10/regressoes.py <dir_base> <dir_atual> [slugs...]
Os diretórios têm uma pasta por slug com os CSVs do pacote (extraídos com git show).
"""
import csv, sys, os
from collections import Counter, defaultdict

BASE, ATUAL = sys.argv[1], sys.argv[2]
SLUGS = sys.argv[3:] or ['bol-1', 'bol-2', 'bol-3', 'bol-copa-liga', 'bol-torneo-play-off',
                          'par-1', 'par-2', 'par-3', 'par-copa', 'par-supercopa']


def ler(d, slug, f):
    p = os.path.join(d, slug, f)
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def chave_jogo(r):
    return (r['temporada'], r['data'], r['mandante'], r['visitante'])


def par_jogo(r):
    return (r['temporada'], frozenset((r['mandante'], r['visitante'])))


for slug in SLUGS:
    print('=' * 20, slug)
    eb = {r['temporada']: r for r in ler(BASE, slug, 'edicoes.csv')}
    ea = {r['temporada']: r for r in ler(ATUAL, slug, 'edicoes.csv')}
    for t in sorted(set(eb) | set(ea)):
        b, a = eb.get(t), ea.get(t)
        if not b or not a:
            print('EDICAO', t, 'só na base' if b else 'só no atual')
            continue
        for c in ('campeao', 'vice'):
            if b[c] != a[c]:
                print(f'TITULO {t} {c}: {b[c]!r} -> {a[c]!r}')
        for c in ('num_clubes', 'formato', 'observacao', 'nome_oficial', 'fontes'):
            if b.get(c) != a.get(c):
                print(f'edicao {t} {c}: {b.get(c)!r} -> {a.get(c)!r}'[:400])
    # classificacao
    cb, ca = defaultdict(list), defaultdict(list)
    for r in ler(BASE, slug, 'classificacao_final.csv'):
        cb[r['temporada']].append(r)
    for r in ler(ATUAL, slug, 'classificacao_final.csv'):
        ca[r['temporada']].append(r)
    for t in sorted(set(cb) | set(ca)):
        b, a = cb.get(t, []), ca.get(t, [])
        ob = [(r['posicao'], r['clube']) for r in b]
        oa = [(r['posicao'], r['clube']) for r in a]
        if ob[:3] != oa[:3]:
            print(f'PODIO {t}: {ob[:3]} -> {oa[:3]}')
        sb = {(r['clube'], r['situacao']) for r in b if r['situacao'] and r['situacao'] not in ('campeao', 'vice')}
        sa = {(r['clube'], r['situacao']) for r in a if r['situacao'] and r['situacao'] not in ('campeao', 'vice')}
        if sb != sa:
            print(f'SITUACAO {t}: saiu {sorted(sb - sa)} entrou {sorted(sa - sb)}')
        if ob != oa and ob[:3] == oa[:3]:
            print(f'ordem {t}: {len(ob)} -> {len(oa)} linhas; ordem mudou')
        nb = {r['clube']: (r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['ajuste_pontos']) for r in b}
        na = {r['clube']: (r['jogos'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'], r['pontos'], r['ajuste_pontos']) for r in a}
        dif = [(c, nb[c], na[c]) for c in nb if c in na and nb[c] != na[c]]
        if dif:
            print(f'numeros {t}: {len(dif)} clubes mudaram; ex. {dif[:2]}')
    # partidas
    pb, pa = ler(BASE, slug, 'partidas.csv'), ler(ATUAL, slug, 'partidas.csv')
    porb, pora = defaultdict(list), defaultdict(list)
    for r in pb:
        porb[r['temporada']].append(r)
    for r in pa:
        pora[r['temporada']].append(r)
    for t in sorted(set(porb) | set(pora)):
        b, a = porb.get(t, []), pora.get(t, [])
        gb = sum(int(r['gols_mandante'] or 0) + int(r['gols_visitante'] or 0) for r in b)
        ga = sum(int(r['gols_mandante'] or 0) + int(r['gols_visitante'] or 0) for r in a)
        db = sum(1 for r in b if not r['data'])
        da = sum(1 for r in a if not r['data'])
        if len(b) != len(a) or gb != ga or db != da:
            print(f'JOGOS {t}: {len(b)}->{len(a)} jogos, gols {gb}->{ga}, sem data {db}->{da}')
    # jogos que sumiram (por par de clubes + temporada, multiconjunto)
    cntb = Counter(par_jogo(r) for r in pb)
    cnta = Counter(par_jogo(r) for r in pa)
    for k in sorted(cntb, key=lambda k: (k[0], sorted(k[1]))):
        if cnta[k] < cntb[k]:
            print('SUMIU (par)', k[0], sorted(k[1]), cntb[k], '->', cnta[k])
    for k in sorted(cnta, key=lambda k: (k[0], sorted(k[1]))):
        if cnta[k] > cntb[k]:
            print('ENTROU (par)', k[0], sorted(k[1]), cntb[k], '->', cnta[k])
    # mudanças por id
    ib = {r['id']: r for r in pb}
    ia = {r['id']: r for r in pa}
    mudou_jogo, perdeu_data, campos = [], [], Counter()
    for i in ib:
        if i not in ia:
            continue
        b, a = ib[i], ia[i]
        if {b['mandante'], b['visitante']} != {a['mandante'], a['visitante']} or b['temporada'] != a['temporada']:
            mudou_jogo.append((i, b['data'], b['mandante'], b['visitante'], '->', a['data'], a['mandante'], a['visitante']))
        if b['data'] and not a['data']:
            perdeu_data.append((i, b['data'], b['mandante'], b['visitante'], (a['observacao'] or '')[:90]))
        for c in b:
            if c in a and b[c] != a[c]:
                campos[c] += 1
    print('ids só na base:', len(set(ib) - set(ia)), sorted(set(ib) - set(ia))[:10])
    print('ids só no atual:', len(set(ia) - set(ib)), sorted(set(ia) - set(ib))[:10])
    print('campos mudados por id:', dict(campos))
    print('partida_id que mudou de jogo:', len(mudou_jogo))
    for x in mudou_jogo[:40]:
        print('  ', x)
    print('perderam a data:', len(perdeu_data))
    for x in perdeu_data[:15]:
        print('  ', x)
    # clubes com 2 jogos no mesmo dia (novos)
    def dois(ps):
        c = Counter()
        for r in ps:
            if r['data']:
                c[(r['data'], r['mandante'])] += 1
                c[(r['data'], r['visitante'])] += 1
        return {k for k, v in c.items() if v > 1}
    novos2 = sorted(dois(pa) - dois(pb))
    print('clubes com 2 jogos no mesmo dia NOVOS:', novos2)
    print('clubes com 2 jogos no mesmo dia (atual, total):', len(dois(pa)))
    # varreduras simples
    for r in pa:
        if r['mandante'] == r['visitante']:
            print('CLUBE x ELE MESMO', r['id'])
    rep = Counter((r['data'], frozenset((r['mandante'], r['visitante']))) for r in pa if r['data'])
    for k, v in rep.items():
        if v > 1:
            print('JOGO REPETIDO', k[0], sorted(k[1]), v)
    for t, e in ea.items():
        if e['vice'] and not e['campeao']:
            print('VICE SEM CAMPEAO', t)
    # clubes
    kb = {r['clube']: r for r in ler(BASE, slug, 'clubes.csv')}
    ka = {r['clube']: r for r in ler(ATUAL, slug, 'clubes.csv')}
    print('clubes novos:', sorted(set(ka) - set(kb)))
    print('clubes sumidos:', sorted(set(kb) - set(ka)))
    for c in sorted(set(ka) & set(kb)):
        if (kb[c]['regiao'], kb[c]['cidade']) != (ka[c]['regiao'], ka[c]['cidade']):
            print('  cidade', c, (kb[c]['regiao'], kb[c]['cidade']), '->', (ka[c]['regiao'], ka[c]['cidade']))
    # artilheiros
    ab = {(r['temporada'], r['jogador']) for r in ler(BASE, slug, 'artilheiros.csv')}
    aa = {(r['temporada'], r['jogador']) for r in ler(ATUAL, slug, 'artilheiros.csv')}
    print('artilheiros saíram:', sorted(ab - aa))
    print('artilheiros entraram:', sorted(aa - ab))
    gb = len(ler(BASE, slug, 'gols.csv')); ga = len(ler(ATUAL, slug, 'gols.csv'))
    print('gols.csv linhas:', gb, '->', ga)
