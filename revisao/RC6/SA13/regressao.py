# Regressão SA13 (VEN, COL, ECU): pacote de c91955e24 (base) x 95cd0159e (novo), extraídos em SCRATCH/RC6/SA13/{base,novo}/<slug>/
# uso: python revisao/RC6/SA9/regressao.py <dir_scratch_SA9> > saida
import csv, sys, collections, os

D = sys.argv[1]
SLUGS = ['ven-1', 'ven-2', 'ven-3', 'ven-copa', 'col-1', 'col-2', 'ecu-1', 'ecu-3', 'ecu-2']


def ler(lado, slug, arq):
    p = os.path.join(D, lado, slug, arq)
    if not os.path.exists(p):
        return []
    return list(csv.DictReader(open(p, encoding='utf-8')))


def resumo(lado, slug):
    ed = {r['temporada']: r for r in ler(lado, slug, 'edicoes.csv')}
    cl = collections.defaultdict(list)
    for r in ler(lado, slug, 'classificacao_final.csv'):
        cl[r['temporada']].append(r)
    pa = collections.defaultdict(list)
    for r in ler(lado, slug, 'partidas.csv'):
        pa[r['temporada']].append(r)
    return ed, cl, pa


def gols(r):
    try:
        return int(r['gols_mandante'] or 0) + int(r['gols_visitante'] or 0)
    except ValueError:
        return 0


def chave(r):
    return (r['temporada'], r['mandante'], r['visitante'], r['gols_mandante'], r['gols_visitante'])


for slug in SLUGS:
    print('=' * 20, slug)
    eb, cb, pb = resumo('base', slug)
    en, cn, pn = resumo('novo', slug)
    temps = sorted(set(eb) | set(en) | set(cb) | set(cn) | set(pb) | set(pn))
    for t in temps:
        linhas = []
        b, n = eb.get(t, {}), en.get(t, {})
        if not b or not n:
            linhas.append('edição %s' % ('NOVA' if n else 'SUMIU'))
        for campo in ('campeao', 'vice', 'num_clubes', 'formato'):
            if b.get(campo, '') != n.get(campo, ''):
                linhas.append('%s: %r -> %r' % (campo, b.get(campo, ''), n.get(campo, '')))
        sb = {r['clube']: r for r in cb.get(t, [])}
        sn = {r['clube']: r for r in cn.get(t, [])}
        pos_b = {r['clube']: int(r['posicao']) for r in cb.get(t, [])}
        pos_n = {r['clube']: int(r['posicao']) for r in cn.get(t, [])}
        top_b = [r['clube'] for r in sorted(cb.get(t, []), key=lambda r: int(r['posicao']))][:3]
        top_n = [r['clube'] for r in sorted(cn.get(t, []), key=lambda r: int(r['posicao']))][:3]
        if top_b != top_n:
            linhas.append('pódio %s -> %s' % (top_b, top_n))
        if len(sb) != len(sn):
            linhas.append('clubes na classif. %d -> %d' % (len(sb), len(sn)))
        sit_b = {(c, r['situacao']) for c, r in sb.items() if r['situacao'] not in ('', 'campeao', 'vice')}
        sit_n = {(c, r['situacao']) for c, r in sn.items() if r['situacao'] not in ('', 'campeao', 'vice')}
        if sit_b != sit_n:
            linhas.append('situação +%s -%s' % (sorted(sit_n - sit_b), sorted(sit_b - sit_n)))
        if sb and sn and set(sb) == set(sn):
            mud = [c for c in sb if pos_b[c] != pos_n[c]]
            if mud:
                linhas.append('ordem mudou em %d clubes (ex.: %s)' % (len(mud), '; '.join('%s %d->%d' % (c, pos_b[c], pos_n[c]) for c in mud[:4])))
        elif sb and sn:
            linhas.append('clubes classif. +%s -%s' % (sorted(set(sn) - set(sb))[:8], sorted(set(sb) - set(sn))[:8]))
        jb, jn = pb.get(t, []), pn.get(t, [])
        if len(jb) != len(jn):
            linhas.append('jogos %d -> %d' % (len(jb), len(jn)))
        gb, gn = sum(map(gols, jb)), sum(map(gols, jn))
        if gb != gn:
            linhas.append('gols %d -> %d' % (gb, gn))
        vb = sum(1 for r in jb if not r['data'])
        vn = sum(1 for r in jn if not r['data'])
        if vb != vn:
            linhas.append('sem data %d -> %d' % (vb, vn))
        # jogos (pela chave sem data) que sumiram / entraram
        kb = collections.Counter(chave(r) for r in jb)
        kn = collections.Counter(chave(r) for r in jn)
        sum_ = kb - kn
        ent = kn - kb
        if sum_:
            linhas.append('jogos que SUMIRAM (chave temp+mand+vis+placar) %d: %s' % (sum(sum_.values()), '; '.join('%s %s-%s %s' % (k[1], k[3], k[4], k[2]) for k in list(sum_)[:6])))
        if ent:
            linhas.append('jogos que ENTRARAM %d: %s' % (sum(ent.values()), '; '.join('%s %s-%s %s' % (k[1], k[3], k[4], k[2]) for k in list(ent)[:6])))
        # data perdida: mesma chave, base com data, novo sem
        db = collections.defaultdict(list)
        for r in jb:
            db[chave(r)].append(r['data'])
        dn = collections.defaultdict(list)
        for r in jn:
            dn[chave(r)].append(r['data'])
        perd = []
        mudd = []
        for k in db:
            if k in dn and len(db[k]) == 1 and len(dn[k]) == 1 and db[k][0] != dn[k][0]:
                if db[k][0] and not dn[k][0]:
                    perd.append(k)
                else:
                    mudd.append((k, db[k][0], dn[k][0]))
        if perd:
            linhas.append('DATA PERDIDA %d (ex.: %s)' % (len(perd), '; '.join('%s x %s' % (k[1], k[2]) for k in perd[:3])))
        if mudd:
            linhas.append('data trocada %d (ex.: %s)' % (len(mudd), '; '.join('%s x %s %s->%s' % (k[1], k[2], a, z) for k, a, z in mudd[:3])))
        if linhas:
            print('--', t)
            for l in linhas:
                print('   ', l)
    # mesma id e mesmo jogo: o que mudou (placar, especial, data, obs)
    ib0 = {r['id']: r for rr in pb.values() for r in rr}
    in0 = {r['id']: r for rr in pn.values() for r in rr}
    cont = collections.Counter(); ex = collections.defaultdict(list)
    for i, a in ib0.items():
        z = in0.get(i)
        if not z or (a['mandante'], a['visitante'], a['temporada']) != (z['mandante'], z['visitante'], z['temporada']):
            continue
        for campo in ('gols_mandante', 'gols_visitante', 'resultado_especial', 'data', 'fase', 'grupo', 'observacao', 'gols_texto', 'penaltis_mandante'):
            if a[campo] != z[campo]:
                cont[campo] += 1
                if len(ex[campo]) < 6:
                    ex[campo].append('%s %s x %s: %r -> %r' % (i, a['mandante'], a['visitante'], a[campo][:70], z[campo][:90]))
    for campo, n in cont.items():
        print('## mesmo id, %s mudou: %d' % (campo, n))
        for e in ex[campo]:
            print('     ', e)
    # ids que mudaram de jogo
    ib = {r['id']: r for rr in pb.values() for r in rr}
    inn = {r['id']: r for rr in pn.values() for r in rr}
    trocou = [i for i in ib if i in inn and (ib[i]['mandante'], ib[i]['visitante'], ib[i]['temporada']) != (inn[i]['mandante'], inn[i]['visitante'], inn[i]['temporada'])]
    print('## ids: base %d novo %d; sumiram %d; novos %d; mudaram de jogo %d' % (len(ib), len(inn), len(set(ib) - set(inn)), len(set(inn) - set(ib)), len(trocou)))
    for i in trocou[:40]:
        a, z = ib[i], inn[i]
        print('   id %s: %s %s x %s (%s) -> %s %s x %s (%s)' % (i, a['temporada'], a['mandante'], a['visitante'], a['data'], z['temporada'], z['mandante'], z['visitante'], z['data']))
    if len(trocou) > 40:
        print('   ... +%d' % (len(trocou) - 40))
    # clubes com 2 jogos no mesmo dia (novos)
    def dois(p):
        c = collections.Counter()
        for rr in p.values():
            for r in rr:
                if r['data']:
                    c[(r['data'], r['mandante'])] += 1
                    c[(r['data'], r['visitante'])] += 1
        return {k for k, v in c.items() if v > 1}
    d2 = dois(pn) - dois(pb)
    print('## clubes com 2 jogos no mesmo dia NOVOS: %d %s' % (len(d2), sorted(d2)[:20]))
    # clubes
    cb_ = {r['clube'] for r in ler('base', slug, 'clubes.csv')}
    cn_ = {r['clube'] for r in ler('novo', slug, 'clubes.csv')}
    print('## clubes.csv +%s' % sorted(cn_ - cb_))
    print('## clubes.csv -%s' % sorted(cb_ - cn_))
