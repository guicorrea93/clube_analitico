from comum import *
S="fra-1"
print("== FR-002")
for t in ["1973/74","1974/75","1975/76"]:
    b=cf_db(S,t)
    print(t,"ajustes",[(x[1],x[9]) for x in b if x[9]][:8], "obs ed:",ed_db(S,t)[0][3])
    print("   pac pts", [(x["clube"],x["pontos"],x["ajuste_pontos"]) for x in cf_pac(S,t)][:4])
    print("   site", tab_site(S,t)[:3], {k:eds(S,t).get(k) for k in ("pe","pd","pv")})
    print("   edicoes", [(x["pontos_vitoria"],x.get("pontos_empate"),x.get("pontos_derrota")) for x in pac(S,"edicoes") if x["temporada"]==t])
    r=q("""select min(r.pontos) from classificacao_rodada r join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and temporada=?""",S,t)
    print("   min pontos rodada",r)
print(pac(S,"edicoes")[0].keys())
