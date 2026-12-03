# Reconferência RC4 G4 (arg-1, uru-1, par-1): leitura do pacote, do banco (só leitura) e do site baixado.
import csv, json, sqlite3, os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass


def pacote(slug, arq):
    with open(os.path.join(RAIZ, 'data', 'coleta', slug, 'pacote', arq + '.csv'), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def db():
    return sqlite3.connect('file:' + os.path.join(RAIZ, 'db', 'futebol.db').replace('\\', '/') + '?mode=ro', uri=True)


_CON = None


def q(sql, *a):
    global _CON
    if _CON is None:
        _CON = db()
    return _CON.execute(sql, a).fetchall()


def site(slug):
    t = open(os.path.join(RAIZ, 'data', 'cache', 'revisao', 'RC4', 'site', slug + '.js'), encoding='utf-8').read()
    i = t.index('=')
    s = t[i + 1:].strip()
    if s.endswith(';'):
        s = s[:-1]
    return json.loads(s)


def eid(slug, temporada):
    r = q("select e.edicao_id from edicao e join competicao c on c.competicao_id=e.competicao_id where c.slug=? and e.temporada=?", slug, temporada)
    return r[0][0] if r else None


def ed_db(slug, temporada):
    r = q("""select e.temporada, c1.nome, c2.nome, e.observacao, e.num_clubes from edicao e join competicao c on c.competicao_id=e.competicao_id
             left join clube c1 on c1.clube_id=e.campeao_id left join clube c2 on c2.clube_id=e.vice_id
             where c.slug=? and e.temporada=?""", slug, temporada)
    return r[0] if r else None


def cls_db(slug, temporada):
    return q("""select cf.posicao, cl.nome, cf.jogos, cf.vitorias, cf.empates, cf.derrotas, cf.gols_pro, cf.gols_contra, cf.pontos, cf.ajuste_pontos, cf.situacao
                from classificacao_final cf join clube cl on cl.clube_id=cf.clube_id where cf.edicao_id=? order by cf.posicao, cf.pontos desc""", eid(slug, temporada))


def jogos_db(slug, temporada):
    return q("""select p.data, f.nome, m.nome, v.nome, p.gols_mandante, p.gols_visitante, p.resultado_especial, p.fonte_id, p.observacao
                from partida p join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id
                left join fase f on f.fase_id=p.fase_id where p.edicao_id=? order by p.data, p.partida_id""", eid(slug, temporada))


def art_db(slug, temporada):
    return q("""select a.jogador, cl.nome, a.gols, a.fonte from artilheiro a left join clube cl on cl.clube_id=a.clube_id where a.edicao_id=? order by a.gols desc""", eid(slug, temporada))


def site_ed(d, temporada):
    """(ED linha, EDS linha) pelo id da edição no site."""
    eds = [x for x in d['EDS'] if str(x['id']) == temporada]
    e = eds[0] if eds else None
    idx = d['EDS'].index(e) if e else None
    ed = d['ED'][idx] if idx is not None else None
    return ed, e


def site_tab(d, temporada):
    ed, e = site_ed(d, temporada)
    return e['tab'] if e else None


def site_jogos(d, temporada):
    ed, e = site_ed(d, temporada)
    if not e:
        return []
    tab = e['tab']
    nomes = [r[0] for r in tab]
    out = []
    for j in e['jogos']:
        f = e['grupos'][j[0]] if e.get('grupos') and j[0] is not None and j[0] < len(e['grupos']) else j[0]
        out.append((f, nomes[j[1]] if j[1] < len(nomes) else j[1], nomes[j[2]] if j[2] < len(nomes) else j[2], j[3], j[4], j[5] if len(j) > 5 else ''))
    return out
