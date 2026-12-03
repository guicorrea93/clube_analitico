import sys, re, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
def n(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(c\.? ?f\.?|c\.? ?d\.?|r\.? ?c\.?|a\.? ?c\.?|f\.? ?c\.?|club|deportivo|futbol|f\.? ?v\.?|uanl|unam)\b", " ", s)
    return re.sub(r"[^a-z]", "", s)
EQ = {"americadomexico": "america", "realclubespana": "espana", "pumas": "unam", "tigres": "tigres", "leonesnegros": "udeg",
      "tecos": "uag", "atleticocelaya": "celaya", "tamopicomadero": "tampicomadero", "selecaojalisco": "jalisco",
      "mexicocricketclub": "mexicocricket", "mexicocountryclub": "mexicocountry", "popofc": "popopark", "mexicofc1907": "mexico",
      "deportivoespanholdemexico": "espanol", "sanluisfc": "sanluis", "torosneza": "torosneza"}
es = [l.rstrip("\n").split(" ¦ ") for l in open("revisao/CCA/mex_campeoes_es.txt", encoding="utf-8")]
db = [l.rstrip("\n").split("\t") for l in open("revisao/CCA/edicoes_mex-1.txt", encoding="utf-8")]
db = [d for d in db if not d[1].startswith(("1920/21", "1921/22"))]
es = [e for e in es if not e[0].startswith(("1920-1921", "1921-1922"))]
print(len(es), len(db))
def igual(a, b):
    a2, b2 = n(a), n(b)
    a2 = EQ.get(a2, a2)
    return bool(a2) and bool(b2) and (a2 in b2 or b2 in a2)
dif = 0
for d, e in zip(db, es):
    camp, vice = d[6], d[7]
    ok_c = igual(camp, e[1]) if camp != "None" else ("suspend" in e[1].lower() or "cancel" in e[1].lower() or "anul" in e[1].lower() or not e[1])
    ok_v = igual(vice, e[3] if len(e) > 3 else "") if vice != "None" else True
    if not (ok_c and ok_v):
        dif += 1
        print(f"{d[1]:<22} banco: {camp} / {vice}   |  es: {e[0]}: {e[1]} / {e[3] if len(e)>3 else ''}")
print("diferenças:", dif)
