"""Jogos com data impossível: o mesmo clube com 2+ jogos na mesma data. Lista por competição e edição."""
# PN4: cópia de revisao/tela/datas_repetidas.py com as 100 competições do seletor (03/12/2026)
import sqlite3
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
q = """with x as (select p.partida_id, p.edicao_id, p.data, p.mandante_id cl from partida p where data is not null
               union all select p.partida_id, p.edicao_id, p.data, p.visitante_id from partida p where data is not null),
     d as (select edicao_id, data, cl from x group by 1,2,3 having count(*)>1)
select co.slug, e.temporada, count(distinct x.partida_id), min(cn.nome||' em '||x.data)
from x join d using(edicao_id, data, cl) join edicao e using(edicao_id) join competicao co using(competicao_id) join clube cn on cn.clube_id=x.cl
where co.slug in ('bra-serie-a','bra-serie-b','bra-serie-c','bra-serie-d','bra-al-1','bra-am-1','bra-ba-1','bra-ce-1','bra-go-1','bra-mg-1','bra-mt-1','bra-pa-1','bra-pe-1','bra-pr-1','bra-rj-1','bra-rs-1','bra-sc-1','bra-sp-1','bra-sp-2','bra-copa-do-brasil','alg-1','ang-1','arg-1','arg-2','arg-copa','aut-1','bel-1','bol-1','can-1','chi-1','chi-copa','cmr-1','cod-1','cok-1','col-1','col-2','col-copa','crc-1','cuw-1','cyp-1','cze-1','den-1','ecu-1','ecu-2','ecu-copa','egy-1','eng-1','esp-1','fij-1','fra-1','gdr-1','ger-1','gha-1','gre-1','gua-1','hai-1','hon-1','irn-1','ita-1','jam-1','jpn-1','kor-1','ksa-1','mar-1','mex-1','mli-1','ncl-1','ned-1','nga-1','nor-1','nzl-1','pan-1','par-1','par-copa','per-1','png-1','pol-1','por-1','rsa-1','sam-1','sco-1','sdn-1','slv-1','sol-1','sui-1','sur-1','tah-1','tan-1','tch-1','tri-1','tun-1','tur-1','uae-1','uru-1','uru-2','uru-copa','usa-1','van-1','ven-1','ven-copa') group by 1,2 order by 1,2"""
for r in c.execute(q): print(*r, sep="\t")
