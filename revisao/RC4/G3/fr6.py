from comum import *
S="fra-1"
print("FR-010",[x[:12] for x in cf_db(S,"2008/09") if x[1]=="Le Havre"],[x for x in tab_site(S,"2008/09") if x[1]=="Le Havre"])
A=lambda t: q("select a.jogador,c.nome,a.gols,a.fonte from artilheiro a join edicao e using(edicao_id) join competicao co using(competicao_id) left join clube c on c.clube_id=a.clube_id where slug=? and temporada=?",S,t)
for t in ["1979/80","1983/84","1992/93"]: print("FR-011",t,A(t),eds(S,t)["artof"])
print("FR-012",q("select nome from clube where nome like 'Toulouse%'"), [ (e["id"]) for e in site(S)["EDS"] if any(r[0]=="Toulouse FC (1937)" for r in e["tab"])][:3], [ (e["id"]) for e in site(S)["EDS"] if any(r[0]=="Toulouse" for r in e["tab"])][:3])
print("FR-013",[(x["clube"],x["nomes_fonte"][:120]) for x in pac(S,"clubes") if x["clube"] in ("Lyon","SO Montpellier","Montpellier")])
print("   banco clube.observacao",q("select nome,observacao from clube where nome in ('Lyon','SO Montpellier','Montpellier')"))
print("   clube_nome Lyon",q("select cn.nome,cn.ano_inicio,cn.ano_fim,cn.fonte from clube_nome cn join clube c using(clube_id) where c.nome='Lyon'")[:8])
