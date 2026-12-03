from comum import *
import collections, json
S="fra-1"
for t,a,b in [("2000/01","Saint-Étienne","Toulouse"),("2013/14","Nantes","Bastia"),("2016/17","Bastia","Lyon"),("1990/91","Toulon","PSG"),("2006/07","Nantes","Toulouse")]:
    print("FR-016",t,[(x[1],x[3],x[4],x[2],x[5],x[6]) for x in jogos_db(S,t,a,b) if x[1]==a])
for t,a,b in [("1935/36","Valenciennes","Olympique de Marseille"),("1937/38","Excelsior Roubaix","Valenciennes"),("1945/46","Bordeaux","Sète"),("1950/51","Toulouse FC (1937)","Lille")]:
    print("FR-017",t,[(x[1],x[3],x[4],x[2]) for x in jogos_db(S,t,a,b)])
print("FR-018",[(x[0],x[1]) for x in cf_db(S,"1953/54") if x[1] in ("Metz","Nancy")],[(x[0],x[1]) for x in tab_site(S,"1953/54") if x[1] in ("Metz","Nancy")])
cr=collections.Counter((int(x["temporada"][:4])<1962, x["criterio"][:60]) for x in pac(S,"fases")); print("   ",cr)
print("   banco", q("select e.ano_inicio<1962, substr(f.criterio,1,60), count(*) from fase f join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? group by 1,2",S))
A=q("select e.temporada,a.jogador from artilheiro a join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=?",S)
nomes=set(j for _,j in A)
for n in ['Tadeusz "Thadée" Cisowski','Thadée Cisowski','Touré Sékou','Sékou Touré','André "Trello" Abbeglen','André Abegglen','Robert Furois "Mercier"','Robert Mercier','Deszö Kronenberger "Koranyi"','Désiré Koranyi','Edouard Kargulewicz "Kargu"','Édouard Kargu','Pedro Correia "Pauleta"','Pauleta','Boksic','Alen Bokšić','Zlatan Ibrahimović','Vahid Halilhodžić','Ibrahimovic','Halilhodzic']:
    print("  FR-019",n, n in nomes)
print("FR-021",q("select nome from clube where nome like '%vian%'"), "Evian" in json.dumps(site(S),ensure_ascii=False), "Évian" in json.dumps(site(S),ensure_ascii=False))
