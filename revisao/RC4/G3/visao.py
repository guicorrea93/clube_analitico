from comum import *
for s in ["eng-1","esp-1","ita-1","ger-1","fra-1","por-1"]:
    S=site(s); n=len(S["EDS"]); nj=sum(e["j"] for e in S["EDS"])
    (ne,)=q("select count(*) from edicao e join competicao c using(competicao_id) where slug=?",s)[0]
    (nj2,)=q("select count(*) from partida p join edicao e using(edicao_id) join competicao c using(competicao_id) where slug=?",s)[0]
    print(s,"site eds",n,"jogos",nj,"| banco eds",ne,"jogos",nj2,"| pacote jogos",len(pac(s,"partidas")),"eds",len(pac(s,"edicoes")), "ultima",S["EDS"][-1]["id"])
