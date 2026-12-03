from comum import *
S="ger-1"
for t in ["1964/65","1971/72","1994/95","1979/80","2025/26","1981/82"]:
    print(t,"ED pac:",[x["observacao"] for x in pac(S,"edicoes") if x["temporada"]==t])
    print("   banco:",ed_db(S,t)[0][3])
    print("   site nota:",ed(S,t)["nota"], "| faixas", (eds(S,t).get("cor") or {}).get("faixas"))
print([(x[0],x[1],x[10],x[11]) for x in cf_db(S,"1964/65")][12:16])
print([(x[0],x[1]) for x in tab_site(S,"1979/80")][:4], ed(S,"1979/80"))
n=sum(1 for x in pac(S,"edicoes") if "Relegation" in (x["observacao"] or "")); print("edições com Relegation na obs:",n)
