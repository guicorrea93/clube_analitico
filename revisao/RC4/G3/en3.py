from comum import *
import re, collections
S="eng-1"
r=q("""select e.temporada,p.arbitro from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and e.ano_inicio>=2000""",S)
print("total",len(r),"vazios",sum(1 for x in r if not x[1]))
fmt=collections.Counter()
for t,a in r:
    if not a: fmt["vazio"]+=1
    elif "," in a: fmt["virgula"]+=1
    elif re.match(r"^[A-Z]\.? ",a): fmt["inicial"]+=1
    else: fmt["completo"]+=1
print(fmt)
print([x for x in r if x[1] and ("Ellar" in x[1] or "Elleray" in x[1])][:3], sum(1 for x in r if x[1]=="David Ellaray"))
print(collections.Counter(a for t,a in r if t=="2001/02").most_common(5))
pk=collections.Counter((x["arbitro"] or "")[:1] for x in pac(S,"partidas") if int(x["temporada"][:4])>=2000)
print(sum(1 for x in pac(S,"partidas") if int(x["temporada"][:4])>=2000 and "," in (x["arbitro"] or "")))
# Everton x Charlton 2000/01
print([x[9] for x in jogos_db(S,"2000/01","Everton","Charlton")])
