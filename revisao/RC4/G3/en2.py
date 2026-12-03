from comum import *
import collections
S="eng-1"
# jogos com gols e sem nenhum gol com autor, desde 2002/03
r=q("""select e.temporada,p.data,m.nome,v.nome,p.gols_mandante+p.gols_visitante, (select count(*) from gol g where g.partida_id=p.partida_id)
 from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id
 where slug=? and e.ano_inicio>=2002 and p.gols_mandante+p.gols_visitante>0""",S)
sem=[x for x in r if x[5]==0]; dif=[x for x in r if x[5]!=x[4]]
print("EN-016 banco: jogos com gol e 0 autores desde 2002:",len(sem),sem[:5],"| soma!=placar:",len(dif),dif[:5])
gp=collections.Counter(x["partida_id"] for x in pac(S,"gols"))
pp=[x for x in pac(S,"partidas") if int(x["temporada"][:4])>=2002 and x["gols_mandante"] and int(x["gols_mandante"])+int(x["gols_visitante"])>0 and gp[x["id"]]==0]
print(" pacote sem autor:",len(pp))
print(" site art 2014/15", eds(S,"2014/15")["art"][:3], "artof", eds(S,"2014/15")["artof"][:2])
print(" jogo City x United 2014/15:", q("""select g.jogador,g.minuto,g.fonte from gol g join partida p using(partida_id) join edicao e using(edicao_id) join competicao co using(competicao_id) join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where slug=? and temporada='2014/15' and m.nome='Manchester City' and v.nome='Manchester United'""",S))
