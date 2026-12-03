from comum import *
S="fra-1"
t="1946/47"
alvo=[("Lens","Le Havre",8,0),("Lille","Le Havre",3,0),("Olympique de Marseille","Bordeaux",0,0),("SO Montpellier","Stade Français",1,3),("CO Roubaix-Tourcoing","Bordeaux",4,1),("CO Roubaix-Tourcoing","Lens",5,2),("CO Roubaix-Tourcoing","SO Montpellier",2,1),("Rouen","Sète",6,1),("Strasbourg","Rouen",2,1)]
js=jogos_db(S,t)
nomes=set(x[1] for x in js)
print(sorted(nomes))
for a,b,gm,gv in alvo:
    j=[x for x in js if x[1]==a and x[2]==b]
    p=[x for x in jogos_pac(S,t,a,b) if x["mandante"]==a]
    print(a,b,"alvo",gm,gv,"| B",[(x[3],x[4],x[5]) for x in j],"| P",[(x["gols_mandante"],x["gols_visitante"],x["resultado_especial"]) for x in p], "| S",[x[3:5] for x in jogos_site(S,t) if x[1]==a and x[2]==b])
for x in tab_site(S,t): print(" S",x)
print(ed_db(S,t))
