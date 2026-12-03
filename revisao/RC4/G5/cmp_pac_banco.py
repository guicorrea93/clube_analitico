# compara pacote x banco (classificacao, edicao, partidas, artilheiros) nas 4 ligas do G5
from base import *
from collections import Counter
c = db()
nome = dict(c.execute("select clube_id, nome from clube"))
for s in ['chi-1','col-1','per-1','ecu-1']:
    eds = {r[1]: r for r in c.execute("select e.edicao_id, e.temporada, e.campeao_id, e.vice_id, e.num_clubes from edicao e join competicao co using(competicao_id) where co.slug=?", (s,))}
    dif = Counter(); ex = {}
    for e in pac(s, 'edicoes'):
        r = eds.get(e['temporada'])
        if not r: dif['ed_falta'] += 1; continue
        if nome.get(r[2]) != (e['campeao'] or None): dif['campeao'] += 1; ex.setdefault('campeao', (e['temporada'], e['campeao'], nome.get(r[2])))
        if nome.get(r[3]) != (e['vice'] or None): dif['vice'] += 1; ex.setdefault('vice', (e['temporada'], e['vice'], nome.get(r[3])))
    cb = {}
    for t, cid, pos, j, p, aj, sit in c.execute("select e.temporada, cf.clube_id, cf.posicao, cf.jogos, cf.pontos, cf.ajuste_pontos, cf.situacao from classificacao_final cf join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug=?", (s,)):
        cb[(t, nome[cid])] = (pos, j, p, aj, sit)
    cp = {}
    for r in pac(s, 'classificacao_final'):
        f = lambda x: int(x) if x not in ('', None) else None
        cp[(r['temporada'], r['clube'])] = (f(r['posicao']), f(r['jogos']), f(r['pontos']), f(r['ajuste_pontos']), r['situacao'] or None)
    for k in set(cp) | set(cb):
        a, b = cp.get(k), cb.get(k)
        if a != b:
            if a and b:
                for i, n in enumerate(['pos','J','pts','aj','sit']):
                    if a[i] != b[i] and not (n=='aj' and (a[i] or 0)==(b[i] or 0)):
                        dif['cf_'+n] += 1; ex.setdefault('cf_'+n, (k, a, b))
            else:
                dif['cf_linha'] += 1; ex.setdefault('cf_linha', (k, a, b))
    # partidas: por temporada+data+mandante+visitante
    pb = Counter()
    for t, d, m, v, gm, gv, fn in c.execute("select e.temporada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, f.nome from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) left join fase f on p.fase_id=f.fase_id where co.slug=?", (s,)):
        pb[(t, d or '', nome[m], nome[v], gm, gv, fn)] += 1
    pp = Counter()
    for r in pac(s, 'partidas'):
        f = lambda x: int(x) if x not in ('', None) else None
        pp[(r['temporada'], r['data'], r['mandante'], r['visitante'], f(r['gols_mandante']), f(r['gols_visitante']), r['fase'])] += 1
    d1 = pp - pb; d2 = pb - pp
    dif['partidas_so_pacote'] = sum(d1.values()); dif['partidas_so_banco'] = sum(d2.values())
    if d1: ex['p_pac'] = list(d1)[:3]
    if d2: ex['p_ban'] = list(d2)[:3]
    ab = Counter((t, j, nome.get(ci), g) for t, j, ci, g in c.execute("select e.temporada, a.jogador, a.clube_id, a.gols from artilheiro a join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug=?", (s,)))
    ap = Counter((r['temporada'], r['jogador'], r['clube'] or None, int(r['gols'])) for r in pac(s, 'artilheiros'))
    dif['art_dif'] = sum((ap-ab).values()) + sum((ab-ap).values())
    if ap != ab: ex['art'] = (list(ap-ab)[:3], list(ab-ap)[:3])
    print(s, dict(dif)); [print('   ', k, v) for k, v in ex.items()]
