from comum import *
import collections, json, re
S="ger-1"
art=q("select e.temporada,a.jogador,a.gols from artilheiro a join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and e.ano_inicio in (2001,2002,2003,2007,2008,2010,2024,2025)",S)
print("DE-008 banco",art)
sj=json.dumps(site(S),ensure_ascii=False)
for n in ["AÍLTON Gonçalves","AMOROSO dos","Élber de Souza","CHRISTIANSEN Tarín","TONI Varchetta","GRAFITE Edinaldo","GÓMEZ García","Harry Edward Kane"]:
    print("  site tem",n, n in sj)
# DE-009
ruins=["Goncalves da Silva Ailton","Marcelo Marcelinho","Eugen Anghel Ewerthon","Jeronimo Baretto Cacau","Francoaldo Franca","Cassio Lincoln","Cassio Souza Soares Lincoln","Bergantin Vinicius","De Deus Santos Leandro","Hennig Christian Maicon Chris","Mazzoli Athirson","Jirí Stajner","Antonio Salvo","Marcelo Jose Bordon"]
gj=collections.Counter(x["jogador"] for x in pac(S,"gols"))
print("DE-009 pacote", {n:gj[n] for n in ruins if gj[n]})
bj=dict(q("select g.jogador,count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? group by 1",S))
print("  banco", {n:bj[n] for n in ruins if n in bj}, "| site", [n for n in ruins if n in sj])
print("  certos", {n:bj.get(n) for n in ["Ailton","Aílton","Marcelinho","Ewerthon","Cacau","França","Lincoln","Vinícius","Leandro","Chris","Athirson","Jiří Štajner","Antonio Di Salvo","Marcelo Bordon"]})
# DE-010/011
r=q("""select e.ano_inicio,p.gols_mandante+p.gols_visitante,(select count(*) from gol g where g.partida_id=p.partida_id)
 from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and e.ano_inicio>=1963 and p.gols_mandante+p.gols_visitante>0""",S)
sem=collections.Counter(); tot=collections.Counter(); gtot=collections.Counter(); gaut=collections.Counter()
for a,g,n in r:
    k="1963-2000" if a<2001 else ("2001-2009" if a<2010 else "2010+")
    tot[k]+=1; sem[k]+= n==0; gtot[k]+=g; gaut[k]+=n
print("DE-010/011 jogos com gol / sem autor / gols / gols com autor:",{k:(tot[k],sem[k],gtot[k],gaut[k]) for k in tot})
print(" Union x Bochum 2024/25",[ (x[0],x[3],x[4]) for x in jogos_db(S,"2024/25","Union Berlin","Bochum")], q("""select count(*) from gol g join partida p using(partida_id) join edicao e using(edicao_id) join competicao co using(competicao_id) join clube m on m.clube_id=p.mandante_id where slug=? and temporada='2024/25' and m.nome='Union Berlin' and p.visitante_id=(select clube_id from clube where nome='Bochum')""",S))
