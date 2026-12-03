from comum import *
S="por-1"
def show(t,a,b,cl):
    for x in jogos_pac(S,t,a,b): print("  P",x["data"],x["mandante"],x["gols_mandante"],"-",x["gols_visitante"],x["visitante"],x["resultado_especial"],"|",x["observacao"][:120])
    for x in jogos_db(S,t,a,b): print("  B",x[0],x[1],x[3],"-",x[4],x[2],x[5])
    for x in jogos_site(S,t):
        if a in x[1:3] and b in x[1:3]: print("  SJ",x)
    for x in tab_site(S,t):
        if x[1] in cl: print("  S",x)
print("PT-002"); show("1994/95","Benfica","Sporting",["Benfica","Sporting"])
print("PT-003", [(x[0],x[1],x[8]) for x in cf_db(S,"1944/45")][:8], ed_db(S,"1944/45"), ed(S,"1944/45"), [(x[0],x[1]) for x in tab_site(S,"1944/45")][:8])
print("PT-004"); show("1986/87","Braga","Benfica",["Benfica","Braga","Académica","Portimonense","Rio Ave","Marítimo"])
print("PT-005", [(x[0],x[1],x[8]) for x in cf_db(S,"2005/06")][11:15], [(x[0],x[1]) for x in tab_site(S,"2005/06")][11:15])
print("PT-006", [(x[0],x[1],x[8],x[9],x[11]) for x in cf_db(S,"2007/08") if x[1] in ("Porto","União de Leiria")], [x for x in tab_site(S,"2007/08") if x[1] in ("Porto","União de Leiria")])
print("PT-007"); show("1980/81","Benfica","Espinho",["Benfica","Espinho"])
print("PT-009"); show("1974/75","CUF","Vitória de Setúbal",["CUF","Vitória de Setúbal"])
