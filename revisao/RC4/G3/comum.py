"""RC4/G3: leitura do pacote, do banco (só leitura) e do site baixado, para a reconferência."""
import csv, json, sqlite3, sys
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")


@lru_cache(None)
def pac(slug, arq):
    with open(RAIZ / f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@lru_cache(None)
def db():
    return sqlite3.connect(f"file:{RAIZ / 'db/futebol.db'}?mode=ro", uri=True)


def q(sql, *a):
    return db().execute(sql, a).fetchall()


@lru_cache(None)
def site(slug):
    t = (RAIZ / f"data/cache/revisao/RC4/site/{slug}.js").read_text(encoding="utf-8")
    i = t.index("window.DADOS_COMP = ") + len("window.DADOS_COMP = ")
    t = t[i:].rstrip().rstrip(";")
    return json.loads(t)


def eds(slug, tem):
    for e in site(slug)["EDS"]:
        if e["id"] == tem:
            return e


def ed(slug, tem):
    s = site(slug)
    for k, e in enumerate(s["EDS"]):
        if e["id"] == tem:
            return s["ED"][k]


def tab_site(slug, tem):
    e = eds(slug, tem)
    pv = e.get("pv") or 2
    out = []
    for r in e["tab"]:
        c, pos, j, v, em, d, gp, gc, aj = r[:9]
        out.append((pos, c, j, v, em, d, gp, gc, pv * v + em + aj, aj))
    return out


def jogos_site(slug, tem):
    e = eds(slug, tem)
    nomes = [r[0] for r in e["tab"]]
    return [(g, nomes[m], nomes[v], a, b, sg) for g, m, v, a, b, sg, *_ in e["jogos"]]


def cf_db(slug, tem):
    return q("""SELECT cf.posicao, c.nome, cf.jogos, cf.vitorias, cf.empates, cf.derrotas, cf.gols_pro, cf.gols_contra,
                cf.pontos, cf.ajuste_pontos, cf.situacao, cf.observacao
                FROM classificacao_final cf JOIN edicao e USING(edicao_id) JOIN competicao co USING(competicao_id)
                JOIN clube c USING(clube_id) WHERE co.slug=? AND e.temporada=? ORDER BY cf.posicao""", slug, tem)


def ed_db(slug, tem):
    return q("""SELECT e.temporada, (SELECT nome FROM clube WHERE clube_id=e.campeao_id), (SELECT nome FROM clube WHERE clube_id=e.vice_id),
                e.observacao FROM edicao e JOIN competicao co USING(competicao_id) WHERE co.slug=? AND e.temporada=?""", slug, tem)


def jogos_db(slug, tem, clube1=None, clube2=None):
    sql = """SELECT p.data, m.nome, v.nome, p.gols_mandante, p.gols_visitante, p.resultado_especial, p.observacao, f.nome, p.hora, p.arbitro
             FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao co USING(competicao_id) JOIN fase f ON f.fase_id=p.fase_id
             JOIN clube m ON m.clube_id=p.mandante_id JOIN clube v ON v.clube_id=p.visitante_id WHERE co.slug=? AND e.temporada=?"""
    r = q(sql, slug, tem)
    if clube1:
        r = [x for x in r if clube1 in (x[1], x[2]) and (not clube2 or clube2 in (x[1], x[2]))]
    return r


def cf_pac(slug, tem):
    return [x for x in pac(slug, "classificacao_final") if x["temporada"] == tem]


def jogos_pac(slug, tem, clube1=None, clube2=None):
    r = [x for x in pac(slug, "partidas") if x["temporada"] == tem]
    if clube1:
        r = [x for x in r if clube1 in (x["mandante"], x["visitante"]) and (not clube2 or clube2 in (x["mandante"], x["visitante"]))]
    return r
