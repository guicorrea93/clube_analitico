from comum import *
S="ita-1"
casos=[("IT-003","1929/30","Cremonese","Milan"),("IT-004","1930/31","Legnano","Lazio"),("IT-005","1963/64","Bari","Genoa"),
       ("IT-006","1952/53","Torino","Palermo FC"),("IT-007","1962/63","Napoli","Palermo FC")]
for i,t,a,b in casos:
    print("==",i,t)
    for x in jogos_pac(S,t,a,b): print(" P",x["data"],x["mandante"],x["gols_mandante"],"-",x["gols_visitante"],x["visitante"],x["resultado_especial"],"|",x["observacao"])
    for x in jogos_db(S,t,a,b): print(" B",x[:7])
    for x in jogos_site(S,t):
        if a in x[1:3] and b in x[1:3]: print(" S",x)
    for x in tab_site(S,t):
        if x[1] in (a,b): print(" ST",x)
    for x in cf_pac(S,t):
        if x["clube"] in (a,b): print(" PT",x["clube"],x["gols_pro"],x["gols_contra"],x["pontos"])
