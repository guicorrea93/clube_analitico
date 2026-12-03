from comum import *
for S in ["eng-1","esp-1","ita-1","ger-1","fra-1","por-1"]:
    b=dict(q("select e.temporada,count(p.partida_id) from edicao e join competicao co using(competicao_id) left join partida p using(edicao_id) where slug=? group by 1",S))
    s={e["id"]:(e["j"],len(e["jogos"]),len(e.get("xj",[]))) for e in site(S)["EDS"]}
    d=[(t,b[t],s.get(t)) for t in b if (s.get(t) or (0,))[0]!=b[t]]
    print(S,d)
