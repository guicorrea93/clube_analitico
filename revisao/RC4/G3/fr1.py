from comum import *
S="fra-1"
print("== FR-001 rebaixados")
casos={"1932/33":["CA Paris","Excelsior Roubaix","SC Nîmes","SO Montpellier"],"1933/34":["Excelsior Roubaix","SC Nîmes","SO Montpellier"],"1934/35":["Excelsior Roubaix"],
 "1935/36":["Excelsior Roubaix"],"1936/37":["Excelsior Roubaix"],"1938/39":["Excelsior Roubaix","Fives","Olympique Lillois","RC Roubaix","Antibes"],"1966/67":["Toulouse FC (1937)","Toulouse"]}
for t,cs in casos.items():
    b=[(x[1],x[10]) for x in cf_db(S,t) if x[1] in cs]
    p=[(x["clube"],x["situacao"]) for x in cf_pac(S,t) if x["clube"] in cs]
    reb=[x[1] for x in cf_db(S,t) if x[10]=="rebaixado"]
    print(t,"B",b,"| rebaixados:",reb)
    if p!=b: print("   P",p)
for t in ["1933/34","1934/35","1935/36","1936/37"]:
    e=eds(S,t); print(t,"faixas",(e.get("cor") or {}).get("faixas"))
