"""Datas impossíveis: fora da temporada, dia 00, domingo (Escócia antiga), por competição."""
import sqlite3, sys, datetime
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
for slug in ["ned-1", "sco-1", "bel-1"]:
    rows = c.execute("""select e.temporada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, p.rodada
        from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug=? and p.data is not null""", (slug,)).fetchall()
    ruins = []
    for t, d, m, v, gm, gv, r in rows:
        a = int(t[:4])
        try:
            dt = datetime.date.fromisoformat(d)
        except Exception:
            ruins.append(("invalida", t, d, nome[m], nome[v], gm, gv)); continue
        ini = datetime.date(a, 7, 1) if "/" in t else datetime.date(a, 1, 1)
        fim = datetime.date(a + 1, 7, 15) if "/" in t else datetime.date(a, 12, 31)
        if not (ini <= dt <= fim):
            ruins.append(("fora da temporada", t, d, nome[m], nome[v], gm, gv))
    from collections import Counter
    print(slug, Counter(r[0] for r in ruins))
    for r in ruins:
        if r[0] != "invalida": print("  ", r)
    print("  invalidas por temporada:", Counter(r[1] for r in ruins if r[0] == "invalida"))
