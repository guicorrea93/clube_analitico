from comum import *
import json
S="eng-1"
print("EN-004", [x for x in pac(S,"artilheiros") if x["temporada"]=="1905/06"])
print(" B",q("select a.jogador,a.gols,a.fonte from artilheiro a join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and temporada='1905/06'",S))
print(" S",eds(S,"1905/06")["artof"])
print("EN-010 notas", [(t,ed(S,t)["nota"]) for t in ["1890/91","1990/91","1996/97","2009/10","2023/24"]])
print(" tab 2023/24", [x for x in tab_site(S,"2023/24") if x[9]])
print("EN-009: rb key?", [k for k in eds(S,"1987/88").keys()], eds(S,"1987/88")["ac"])
c=site(S)["CUR"]["campeoes"]
print("RC-003", c["pc_desde"], c["pc20_desde"], [(x["t"],x["c"],x["vant"]) for x in c["apertados"]])
print("QE-005", [(x["data"],x["mandante"],x["visitante"]) for x in jogos_pac(S,"1953/54","Sheffield Wednesday","Aston Villa")], [x[:3] for x in jogos_db(S,"1953/54","Sheffield Wednesday","Aston Villa")])
