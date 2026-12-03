from comum import *
S="fra-1"
def show(t,a,b,cl):
    for x in jogos_pac(S,t,a,b): print("  P",x["data"],x["mandante"],x["gols_mandante"],"-",x["gols_visitante"],x["visitante"],x["resultado_especial"],"|",x["observacao"][:110])
    for x in jogos_db(S,t,a,b): print("  B",x[0],x[1],x[3],"-",x[4],x[2],x[5])
    for x in tab_site(S,t):
        if x[1] in cl: print("  S",x)
    for x in cf_db(S,t):
        if x[1] in cl: print("  BT",x[:10])
print("FR-003"); show("1951/52","Olympique de Marseille","Racing Paris",["Olympique de Marseille","Racing Paris","Rennes"])
print("FR-004"); show("1955/56","Nancy","Olympique de Marseille",["Olympique de Marseille","Nancy","Racing Paris","Sochaux"])
print("FR-006"); show("1992/93","Valenciennes","Olympique de Marseille",["Olympique de Marseille","Valenciennes"])
print("FR-007"); show("1947/48","Racing Paris","Stade Français",[])
print("FR-008"); show("1958/59","Sochaux","Rennes",["Sochaux","Rennes"])
