"""Consultas de leitura para conferir ids no banco (db/futebol.db, só leitura) e no painel (painel/dados/<slug>.js)."""
import json
import sqlite3
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
db = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)


def chave(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


@lru_cache(None)
def temporadas(slug):
    return [t for (t,) in db.execute("SELECT e.temporada FROM edicao e JOIN competicao c USING (competicao_id) WHERE c.slug = ? ORDER BY e.ano_inicio, e.edicao_id", (slug,))]


def T(slug, t):
    ts = temporadas(slug)
    if t in ts:
        return t
    c = [x for x in ts if x.startswith(t)]
    if len(c) == 1:
        return c[0]
    c = [x for x in ts if chave(t) in chave(x)]
    if len(c) == 1:
        return c[0]
    raise KeyError(f"{slug}: temporada {t!r} -> {c or ts[:5]}")


def eid(slug, t):
    return db.execute("SELECT e.edicao_id FROM edicao e JOIN competicao c USING (competicao_id) WHERE c.slug = ? AND e.temporada = ?", (slug, T(slug, t))).fetchone()[0]


def nome(cid):
    r = db.execute("SELECT nome FROM clube WHERE clube_id = ?", (cid,)).fetchone()
    return r[0] if r else None


def E(slug, t):
    e = eid(slug, t)
    r = db.execute("SELECT campeao_id, vice_id, observacao, oficial, formato, num_clubes, temporada FROM edicao WHERE edicao_id = ?", (e,)).fetchone()
    co = [n for (n,) in db.execute("SELECT c.nome FROM edicao_co_campeao x JOIN clube c USING (clube_id) WHERE edicao_id = ?", (e,))]
    nj = db.execute("SELECT count(*), sum(coalesce(gols_mandante,0)+coalesce(gols_visitante,0)), sum(data IS NULL) FROM partida WHERE edicao_id = ?", (e,)).fetchone()
    nc = db.execute("SELECT count(*) FROM classificacao_final WHERE edicao_id = ?", (e,)).fetchone()[0]
    return {"t": r[6], "campeao": nome(r[0]), "vice": nome(r[1]), "co": co, "obs": r[2] or "", "oficial": r[3], "formato": r[4],
            "num_clubes": r[5], "jogos": nj[0], "gols": nj[1] or 0, "sem_data": nj[2] or 0, "n_tab": nc}


def C(slug, t):
    """classificação: [pos, clube, J, V, E, D, GP, GC, pts, ajuste, situacao, obs]"""
    return [list(r) for r in db.execute("""SELECT f.posicao, c.nome, f.jogos, f.vitorias, f.empates, f.derrotas, f.gols_pro, f.gols_contra, f.pontos,
                                                  f.ajuste_pontos, f.situacao, coalesce(f.observacao, '') FROM classificacao_final f JOIN clube c USING (clube_id)
                                           WHERE f.edicao_id = ? ORDER BY f.posicao, c.nome""", (eid(slug, t),))]


def R(slug, t, clube):
    """linha da classificação do clube (nome exato, ou que contém / começa)"""
    rs = C(slug, t)
    for f in (lambda n: n == clube, lambda n: chave(n) == chave(clube), lambda n: chave(n).startswith(chave(clube)), lambda n: chave(clube) in chave(n)):
        x = [r for r in rs if f(r[1])]
        if len(x) == 1:
            return x[0]
    return None


def J(slug, t, *clubes, fase=None):
    """jogos: (fase, data, mandante, visitante, gm, gv, especial, obs)"""
    rs = db.execute("""SELECT f.nome, p.data, m.nome, v.nome, p.gols_mandante, p.gols_visitante, p.resultado_especial, coalesce(p.observacao,''),
                              p.penaltis_mandante, p.penaltis_visitante
                       FROM partida p JOIN fase f USING (fase_id) JOIN clube m ON m.clube_id = p.mandante_id JOIN clube v ON v.clube_id = p.visitante_id
                       WHERE p.edicao_id = ? ORDER BY p.data, p.partida_id""", (eid(slug, t),)).fetchall()
    for c in clubes:
        rs = [r for r in rs if chave(c) in chave(r[2]) or chave(c) in chave(r[3])]
    if fase:
        rs = [r for r in rs if chave(fase) in chave(r[0])]
    return rs


def fases(slug, t):
    return [r for r in db.execute("SELECT ordem, nome, tipo, formato_serie FROM fase WHERE edicao_id = ? ORDER BY ordem", (eid(slug, t),))]


def art(slug, t):
    return [r for r in db.execute("SELECT a.jogador, c.nome, a.gols FROM artilheiro a LEFT JOIN clube c USING (clube_id) WHERE edicao_id = ? ORDER BY gols DESC", (eid(slug, t),))]


def clube(n):
    return db.execute("SELECT c.clube_id, c.nome, p.codigo, c.regiao, c.cidade, c.observacao FROM clube c LEFT JOIN pais p USING (pais_id) WHERE c.nome = ?", (n,)).fetchall()


def clubes_como(txt):
    return db.execute("SELECT c.clube_id, c.nome, p.codigo, c.regiao, c.cidade FROM clube c LEFT JOIN pais p USING (pais_id) WHERE c.nome LIKE ?", (txt,)).fetchall()


@lru_cache(None)
def painel(slug):
    f = RAIZ / "painel" / "dados" / f"{slug}.js"
    if not f.exists():
        return None
    s = f.read_text(encoding="utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))


def P(slug, t):
    """(ED, EDS) do painel para a edição; None se a edição não está no painel"""
    d = painel(slug)
    if d is None:
        return None
    t = T(slug, t)
    for i, e in enumerate(d["EDS"]):
        if e["id"] == t:
            return d["ED"][i], e
    return None


def PT(slug, t):
    """tabela do painel: [clube, pos, J, V, E, D, GP, GC, ajuste, ...]"""
    x = P(slug, t)
    return x[1]["tab"] if x else None


def Ppos(slug, t, clube):
    tab = PT(slug, t) or []
    for r in tab:
        if r[0] == clube or chave(r[0]) == chave(clube):
            return r[1]
    for r in tab:
        if chave(clube) in chave(r[0]):
            return r[1]
    return "ausente"
