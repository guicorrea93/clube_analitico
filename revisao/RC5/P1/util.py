import json, sqlite3, re, os
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
def db():
    return sqlite3.connect("file:" + RAIZ.replace("\\", "/") + "/db/futebol.db?mode=ro", uri=True)
_cache = {}
def painel(slug):
    if slug not in _cache:
        t = open(os.path.join(RAIZ, "painel", "dados", slug + ".js"), encoding="utf-8").read()
        i = t.index("=") + 1
        t = t[i:].strip().rstrip(";")
        _cache[slug] = json.loads(t)
    return _cache[slug]

def jogos(c, slug, temporada, mand=None, vis=None, extra=""):
    q = """select p.data, m.nome, p.gols_mandante, p.gols_visitante, v.nome, p.resultado_especial,
           p.penaltis_mandante, p.penaltis_visitante, f.nome, p.grupo, p.rodada, p.observacao
           from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
           join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id
           join fase f on f.fase_id=p.fase_id
           where co.slug=? and e.temporada=?"""
    a = [slug, str(temporada)]
    if mand: q += " and m.nome=?"; a.append(mand)
    if vis: q += " and v.nome=?"; a.append(vis)
    q += extra + " order by p.data"
    return c.execute(q, a).fetchall()

def clas(c, slug, temporada, nome=None):
    q = """select cf.posicao, cl.nome, jogos, vitorias, empates, derrotas, gols_pro, gols_contra, pontos, ajuste_pontos, situacao
           from classificacao_final cf join edicao e using(edicao_id) join competicao co using(competicao_id)
           join clube cl on cl.clube_id=cf.clube_id where co.slug=? and e.temporada=?"""
    a = [slug, str(temporada)]
    if nome: q += " and cl.nome=?"; a.append(nome)
    return c.execute(q + " order by posicao", a).fetchall()

def eds(slug, ano, t=None):
    d = painel(slug)
    return [x for x in d['EDS'] if str(x['ano']) == str(ano) or x.get('id') == str(ano)]

def tabrow(slug, ano, nome):
    out = []
    for e in eds(slug, ano):
        for r in e['tab']:
            if r[0] == nome: out.append((e['id'], r))
    return out

def esc_map():
    t = open(os.path.join(RAIZ, "painel", "index.html"), encoding="utf-8").read()
    out = {}
    for nome in ("ESCUDOS", "CORES"):
        i = t.index("const " + nome + " = ") + len("const " + nome + " = ")
        dec = json.JSONDecoder()
        out[nome], _ = dec.raw_decode(t[i:])
    return out
