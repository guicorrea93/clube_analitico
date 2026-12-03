import sqlite3, sys, unicodedata, re
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def comps_do_clube(cid):
    q = """select distinct c.slug from competicao c join edicao e using(competicao_id) where e.edicao_id in
      (select edicao_id from classificacao_final where clube_id=? union select edicao_id from partida where mandante_id=? or visitante_id=?)"""
    return [r[0] for r in db.execute(q, (cid, cid, cid))]
def chave(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)
todos = db.execute("select clube_id, nome, (select codigo from pais where pais_id=clube.pais_id), cidade from clube").fetchall()
por_chave = {}
for cid, nome, p, cid_ in todos:
    por_chave.setdefault(chave(nome), []).append((cid, nome, p, cid_))
for slug in ["mex-1", "usa-1", "can-1"]:
    ids = [r[0] for r in db.execute("""select distinct clube_id from classificacao_final cf join edicao e using(edicao_id) join competicao c using(competicao_id) where c.slug=?
        union select distinct mandante_id from partida p join edicao e using(edicao_id) join competicao c using(competicao_id) where c.slug=?
        union select distinct visitante_id from partida p join edicao e using(edicao_id) join competicao c using(competicao_id) where c.slug=?""", (slug, slug, slug))]
    print("==", slug, len(ids), "clubes")
    for cid in ids:
        nome, p, cidade = db.execute("select nome, (select codigo from pais where pais_id=clube.pais_id), cidade from clube where clube_id=?", (cid,)).fetchone()
        cs = comps_do_clube(cid)
        outros = [x for x in por_chave.get(chave(nome), []) if x[0] != cid]
        if len(cs) > 1 or outros:
            print("  ", cid, nome, p, cidade, "| comps:", cs, "| homônimo sem acento:", outros)
