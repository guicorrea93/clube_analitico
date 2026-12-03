from comum import *
S="ita-1"
print("== IT-001 1945/46")
for x in cf_pac(S,"1945/46"): print(" P",x["posicao"],x["clube"],x["pontos"],x["situacao"],"|",x["observacao"])
for x in cf_db(S,"1945/46"): print(" B",x[0],x[1],x[8],x[10],"|",x[11])
print(ed(S,"1945/46"))
print("== IT-002 1947/48")
for x in cf_pac(S,"1947/48")[16:]: print(" P",x["posicao"],x["clube"],x["pontos"],x["situacao"],"|",x["observacao"])
for x in cf_db(S,"1947/48")[16:]: print(" B",x[0],x[1],x[8],x[10],"|",x[11])
for x in tab_site(S,"1947/48")[16:]: print(" S",x)
