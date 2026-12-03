"""Carrega pacote, banco e site do bra-sp-1/bra-sp-2 (só leitura)."""
import csv, json, sqlite3, collections
from sitejs import carregar

def pacote(slug, arq):
    return list(csv.DictReader(open(f'data/coleta/{slug}/pacote/{arq}.csv', encoding='utf-8')))

def P(slug):
    d = {}
    d['ed'] = {r['temporada']: r for r in pacote(slug, 'edicoes')}
    cf = collections.defaultdict(list)
    for r in pacote(slug, 'classificacao_final'): cf[r['temporada']].append(r)
    d['cf'] = cf
    pa = collections.defaultdict(list)
    for r in pacote(slug, 'partidas'): pa[r['temporada']].append(r)
    d['pa'] = pa
    ar = collections.defaultdict(list)
    for r in pacote(slug, 'artilheiros'): ar[r['temporada']].append(r)
    d['ar'] = ar
    d['fases'] = collections.defaultdict(list)
    for r in pacote(slug, 'fases'): d['fases'][r['temporada']].append(r)
    d['clubes'] = {r['clube']: r for r in pacote(slug, 'clubes')}
    return d

def con():
    return sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)

def B(slug):
    c = con()
    nm = dict(c.execute('select clube_id,nome from clube'))
    d = {'ed': {}, 'cf': collections.defaultdict(list), 'pa': collections.defaultdict(list), 'ar': collections.defaultdict(list)}
    eds = c.execute('''select e.edicao_id,e.temporada,e.campeao_id,e.vice_id,e.co_campeao_id,e.num_clubes,e.observacao
                       from edicao e join competicao k using(competicao_id) where k.slug=?''', (slug,)).fetchall()
    for eid, t, ca, vi, co, n, obs in eds:
        cos = [nm[x] for (x,) in c.execute('select clube_id from edicao_co_campeao where edicao_id=?', (eid,))]
        d['ed'][t] = dict(eid=eid, campeao=nm.get(ca), vice=nm.get(vi), co=nm.get(co), cos=cos, num_clubes=n, obs=obs)
        for r in c.execute('''select posicao,clube_id,jogos,vitorias,empates,derrotas,gols_pro,gols_contra,pontos,ajuste_pontos,situacao,observacao
                              from classificacao_final where edicao_id=? order by posicao''', (eid,)):
            d['cf'][t].append(dict(posicao=r[0], clube=nm[r[1]], jogos=r[2], vitorias=r[3], empates=r[4], derrotas=r[5],
                                   gols_pro=r[6], gols_contra=r[7], pontos=r[8], ajuste_pontos=r[9], situacao=r[10], observacao=r[11]))
        for r in c.execute('''select p.data,f.nome,p.grupo,p.mandante_id,p.visitante_id,p.gols_mandante,p.gols_visitante,
                              p.penaltis_mandante,p.penaltis_visitante,p.resultado_especial,p.observacao,p.fonte_id
                              from partida p left join fase f using(fase_id) where p.edicao_id=?''', (eid,)):
            d['pa'][t].append(dict(data=r[0], fase=r[1], grupo=r[2], mandante=nm.get(r[3]), visitante=nm.get(r[4]),
                                   gols_mandante=r[5], gols_visitante=r[6], penaltis_mandante=r[7], penaltis_visitante=r[8],
                                   resultado_especial=r[9], observacao=r[10], fonte_id=r[11]))
        for r in c.execute('select jogador,clube_id,gols,fonte from artilheiro where edicao_id=?', (eid,)):
            d['ar'][t].append(dict(jogador=r[0], clube=nm.get(r[1]), gols=r[2], fonte=r[3]))
    return d

def S(slug):
    d = carregar(slug)
    out = {'raw': d, 'ed': {}, 'eds': {}}
    # ED and EDS have same order
    for ed, e in zip(d['ED'], d['EDS']):
        out['ed'][e['id']] = ed
        t = e['tab']
        jogos = []
        for j in e.get('jogos', []):
            g, mi, vi = j[0], j[1], j[2]
            jogos.append(dict(fase=e['grupos'][g] if g < len(e['grupos']) else g, mandante=t[mi][0], visitante=t[vi][0],
                              gm=j[3], gv=j[4], extra=j[5:]))
        for j in (e.get('xj') or []):
            jogos.append(dict(fase=e['grupos'][j[0]] if isinstance(j[0], int) and j[0] < len(e['grupos']) else j[0], mandante=j[1], visitante=j[2], gm=j[3], gv=j[4], extra=j[5:], xj=True))
        out['eds'][e['id']] = dict(e=e, tab=t, jogos=jogos)
    return out

def cmp_ed(slug, temps, p=None, b=None, s=None):
    p = p or P(slug); b = b or B(slug); s = s or S(slug)
    for t in temps:
        pe = p['ed'].get(t, {}); be = b['ed'].get(t, {}); se = s['ed'].get(t, {})
        pc = [r['clube'] for r in p['cf'].get(t, [])[:4]]
        bc = [r['clube'] for r in b['cf'].get(t, [])[:4]]
        sc = [r[0] for r in s['eds'].get(t, {}).get('tab', [])[:4]]
        print(f"{t}: PAC camp={pe.get('campeao')} vice={pe.get('vice')} co={pe.get('co_campeao')} top4={pc}")
        print(f"   BAN camp={be.get('campeao')} vice={be.get('vice')} co={be.get('co')} cos={be.get('cos')} top4={bc}")
        print(f"   SIT camp={se.get('campeao')} vice={se.get('vice')} 3o={se.get('terceiro')} co={se.get('co')} top4={sc}")
