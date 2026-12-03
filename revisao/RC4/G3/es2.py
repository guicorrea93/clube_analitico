from comum import *
S="esp-1"
print("QE-002", [(x["posicao"],x["clube"],x["fonte"]) for x in cf_pac(S,"1960/61")][5:8])
print(" B",[(x[0],x[1]) for x in cf_db(S,"1960/61")][5:8]); print(" S",[(x[0],x[1]) for x in tab_site(S,"1960/61")][5:8])
print("QE-003", [(x["data"],x["hora"],x["mandante"],x["visitante"]) for x in jogos_pac(S,"2003/04","Barcelona","Sevilla")])
print(" B",[x[:3]+(x[8],) for x in jogos_db(S,"2003/04","Barcelona","Sevilla")])
print("QE-004")
for t,a,b in [("2004/05","Real Madrid","Real Sociedad"),("2023/24","Granada","Athletic Bilbao")]:
    print(" P",[(x["data"],x["mandante"],x["visitante"],x["observacao"]) for x in jogos_pac(S,t,a,b)])
    print(" B",[(x[0],x[1],x[2],x[6]) for x in jogos_db(S,t,a,b)])
print("QE-007 esp")
import re
ing=re.compile(r"\b(the|were|was|would|have|points|qualified|deducted|relegated|Head-to-head)\b")
for s in ["esp-1","eng-1","ger-1","fra-1","por-1","ita-1"]:
    pp=[(x["temporada"],x["clube"],x["observacao"]) for x in pac(s,"classificacao_final") if ing.search(x["observacao"] or "")]
    bb=q("select e.temporada,c.nome,cf.observacao from classificacao_final cf join edicao e using(edicao_id) join competicao co using(competicao_id) join clube c using(clube_id) where slug=? and cf.observacao is not null",s)
    bb=[x for x in bb if ing.search(x[2])]
    # códigos crus (3 letras maiúsculas sozinhas)
    cod=[(x["temporada"],x["clube"],x["observacao"]) for x in pac(s,"classificacao_final") if re.fullmatch(r"[A-Z0-9ÇÃ]{2,4}",(x["observacao"] or "").strip())]
    codb=[x for x in q("select e.temporada,c.nome,cf.observacao from classificacao_final cf join edicao e using(edicao_id) join competicao co using(competicao_id) join clube c using(clube_id) where slug=? and cf.observacao is not null",s) if re.fullmatch(r"[A-Z0-9ÇÃ]{2,4}",x[2].strip())]
    print(s,"inglês pacote",len(pp),"banco",len(bb),"| códigos pacote",len(cod),"banco",len(codb), pp[:2], bb[:2], cod[:3])
