"""RC6/AS3: diferença de jogos base x atual, com os nomes antigos levados aos novos (fusões/separações da coleta).
Uso: python -I jogos_norm.py <base> <atual> <slug>"""
import csv, sys
from collections import Counter
MAPA = {
 "tha-1": {"Sinthana": "BBCU", "Bangkok Metropolitan Administration": "RBAC", "Rattana Bundit": "RBAC",
           "Esan United": "Sisaket", "Sisaket United": "Sisaket"},
 "mas-1": {"Kelantan Darul Naim": "Kelantan The Real Warriors", "Royal Malaysian Air Force": "ATM"},
}
def ler(d):
    return list(csv.DictReader(open(f"{d}/partidas.csv", encoding="utf-8", newline="")))
base, atual, slug = sys.argv[1:4]
m = MAPA[slug]
def nb(c, t):
    if slug == "tha-1" and c == "Uthai Thani" and t < "2019":
        return "Air Force United"
    return m.get(c, c)
pb = ler(base); pa = ler(atual)
def k(p, f=lambda c, t: c):
    t = p["temporada"]
    return (t, p["data"], f(p["mandante"], t), f(p["visitante"], t), p["gols_mandante"], p["gols_visitante"])
kb = Counter(k(p, nb) for p in pb); ka = Counter(k(p) for p in pa)
sb = kb - ka; sa = ka - kb
print(f"depois de normalizar os nomes: {sum(sb.values())} só na base, {sum(sa.values())} só no atual")
# classificar: mando invertido (mesma data, clubes trocados, placar trocado), data mudada (mesmos clubes e placar), outros
sa_l = list(sa.elements()); sb_l = list(sb.elements())
usados = set()
cats = Counter(); linhas = []
for x in sb_l:
    t, d, h, v, gh, gv = x
    alvo = None
    for i, y in enumerate(sa_l):
        if i in usados: continue
        if y[0] != t: continue
        if y[1] == d and y[2] == v and y[3] == h and y[4] == gv and y[5] == gh:
            alvo = (i, "mando invertido"); break
    if not alvo:
        for i, y in enumerate(sa_l):
            if i in usados: continue
            if y[0] == t and y[2] == h and y[3] == v and y[4] == gh and y[5] == gv and y[1] != d:
                alvo = (i, "data mudada"); break
    if not alvo:
        for i, y in enumerate(sa_l):
            if i in usados: continue
            if y[0] == t and {y[2], y[3]} == {h, v} and y[1] != d:
                alvo = (i, "data+mando/placar"); break
    if not alvo:
        for i, y in enumerate(sa_l):
            if i in usados: continue
            if y[0] == t and y[1] == d and {y[2], y[3]} == {h, v}:
                alvo = (i, "placar/mando mudado"); break
    if alvo:
        usados.add(alvo[0]); cats[alvo[1]] += 1
        linhas.append(f"{alvo[1]}: {' '.join(x)}  ->  {' '.join(sa_l[alvo[0]])}")
    else:
        cats["só na base"] += 1; linhas.append(f"só na base: {' '.join(x)}")
for i, y in enumerate(sa_l):
    if i not in usados:
        cats["só no atual"] += 1; linhas.append(f"só no atual: {' '.join(y)}")
print(dict(cats))
for l in sorted(linhas): print(l)
