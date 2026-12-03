"""Totais por edição: pacote x banco x site (G5)."""
import collections, sys
from comum import *
con = banco()
for slug in sys.argv[1:]:
    pk = collections.Counter(r["temporada"] if "temporada" in r else r.get("edicao") for r in pacote(slug))
    bk = dict(con.execute("select e.temporada,count(*) from partida p join edicao e using(edicao_id) join competicao c using(competicao_id) where c.slug=? group by 1",(slug,)).fetchall())
    d = site(slug)
    sk = {str(e["id"]): e["j"] for e in d["EDS"]}
    print(slug, "pacote", sum(pk.values()), "banco", sum(bk.values()), "site", sum(sk.values()), "edições", len(pk), len(bk), len(sk))
    for k in sorted(set(pk)|set(bk)|set(sk)):
        a,b,c = pk.get(k), bk.get(k), sk.get(k)
        if not (a==b==c): print("  DIF", k, a, b, c)
