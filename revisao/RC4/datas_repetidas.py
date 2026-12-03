"""Jogos com data impossível: o mesmo clube com 2+ jogos na mesma data. Lista por competição e edição. Cópia RC4: as 20 competições revisadas até 22/11."""
import os, sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
DB = os.environ.get("RC4_DB", "db/futebol.db")
c = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
L = ["bra-serie-a", "bra-serie-b", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil", "bra-sp-1", "bra-sp-2", "arg-1", "uru-1", "par-1", "chi-1", "col-1", "per-1", "ecu-1", "eng-1", "esp-1", "ita-1", "ger-1", "fra-1", "por-1"]  # RC4
q = """with x as (select p.partida_id, p.edicao_id, p.data, p.mandante_id cl from partida p where data is not null
               union all select p.partida_id, p.edicao_id, p.data, p.visitante_id from partida p where data is not null),
     d as (select edicao_id, data, cl from x group by 1,2,3 having count(*)>1)
select co.slug, e.temporada, count(distinct x.partida_id), min(cn.nome||' em '||x.data)
from x join d using(edicao_id, data, cl) join edicao e using(edicao_id) join competicao co using(competicao_id) join clube cn on cn.clube_id=x.cl
where co.slug in (%s) group by 1,2 order by 1,2""" % ",".join("'%s'" % s for s in L)
for r in c.execute(q): print(*r, sep="\t")
