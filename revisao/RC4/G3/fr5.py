from comum import *
import re, collections
S="fra-1"
bk={}
for t,d,m,v in q("""select e.temporada,p.data,m.nome,v.nome from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
   join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id where co.slug=?""",S):
    bk[(t,m,v)]=d
pk={(x["temporada"],x["mandante"],x["visitante"]):x["data"] for x in pac(S,"partidas")}
c=collections.Counter(); naoach=[]
for l in open(RAIZ/"revisao/FR/datas_tm_ogol_lista.txt",encoding="utf-8"):
    if l.startswith("#"): continue
    f=l.rstrip("\n").split("\t")
    t=f[0]; a,b=f[1].split(" x ",1); tm=f[3].split()[1]; dias=int(f[5].split()[0])
    k=(t,a,b)
    if k not in bk: naoach.append(k); continue
    grp="3+" if dias>=3 else "1-2"
    c[(grp,"banco=TM" if bk[k]==tm else "banco!=TM", "pac=banco" if pk.get(k)==bk[k] else "pac!=banco")]+=1
print(c, naoach[:5])
