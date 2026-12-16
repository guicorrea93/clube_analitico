"""uru-3 (pacote) x Wikipédia es (Primera División Amateur de Uruguay, "Ediciones disputadas") e x uru-2/uru-1 do banco:
campeão e vice; campeão (e outros ascensos da es) na uru-2 seguinte; clube na uru-2 e na uru-3 no mesmo ano; quem cai da
uru-2 aparece na uru-3 seguinte. Uso (na raiz): python -I revisao/URU3/acesso.py"""
import csv, sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/uru-3/pacote/"
L = lambda f: list(csv.DictReader(open(P + f, encoding="utf-8")))
ed = {r["temporada"]: r for r in L("edicoes.csv")}
cf = defaultdict(list)
for r in L("classificacao_final.csv"): cf[r["temporada"]].append(r)
jog = defaultdict(set)
for r in L("partidas.csv"):
    jog[r["temporada"]] |= {r["mandante"], r["visitante"]}
for t, rs in cf.items(): jog[t] |= {r["clube"] for r in rs}
# es: (temporada do pacote) -> (campeão, vice, outros ascensos)  [texto da página, revisao/URU3/es_primera_amateur.txt]
ES = {"1972": ("Salus", "", ""), "1973": ("Villa Española", "", "Uruguay Montevideo"), "1974": ("Misiones", "La Luz", ""),
 "1975": ("Progreso", "", "Miramar"), "1976": ("La Luz", "", ""), "1977": ("Salus", "", ""), "1978": ("Progreso", "", ""),
 "1979": ("Universidad Mayor", "El Tanque", "Alto Perú, Oriental, Basáñez"), "1980": ("Villa Española", "Uruguay Montevideo", ""),
 "1981": ("Platense", "", ""), "1982": ("Cerrito", "Parque del Plata", ""), "1983": ("Huracán", "", ""), "1984": ("Villa Teresa", "", ""),
 "1985": ("Sportivo Italiano", "", ""), "1986": ("El Tanque Sisley", "", ""), "1987": ("Villa Española", "", ""), "1988": ("Colón", "", ""),
 "1989": ("Basáñez", "La Luz", ""), "1990": ("Huracán", "La Luz", ""), "1991": ("Fénix", "Villa Teresa", ""),
 "1992": ("La Luz", "Villa Española", ""), "1993": ("Uruguay Montevideo", "Juventud", ""), "1994": ("Platense", "Juventud", ""),
 "1995": ("Juventud", "", ""), "1996": ("Villa Española", "Salus", ""), "1997": ("El Tanque Sisley", "Villa Teresa", ""),
 "1998": ("Cerrito", "Villa Teresa", ""), "1999": ("Villa Teresa", "Uruguay Montevideo", ""), "2000": ("Colón", "Oriental", ""),
 "2001": ("La Luz", "Boston River", ""), "2002": ("Uruguay Montevideo", "La Luz", ""), "2003": ("La Luz", "Albion", ""),
 "2004": ("Oriental", "Boston River", ""), "2005": ("Platense", "Boston River", ""), "2006": ("Boston River", "Alto Perú", ""),
 "2007/08": ("Oriental", "Villa Teresa", ""), "2008/09": ("Oriental", "Torque", ""), "2009/10": ("Huracán", "Uruguay Montevideo", ""),
 "2010/11": ("Villa Teresa", "Colón", ""), "2011/12": ("Torque", "Canadian", ""), "2012/13": ("Canadian", "Uruguay Montevideo", ""),
 "2013/14": ("Villa Española", "Oriental", ""), "2014/15": ("Oriental", "Basáñez", ""), "2015/16": ("Cerrito", "Basáñez", ""),
 "2017": ("Albion", "Colón", ""), "2018": ("Bella Vista", "Colón", ""), "2019": ("Rocha", "Uruguay Montevideo", ""),
 "2020": ("Uruguay Montevideo", "Colón", ""), "2021": ("Miramar Misiones", "La Luz", ""), "2022": ("Tacuarembó", "Oriental", "Bella Vista, Potencia"),
 "2023": ("Colón", "Cooper", ""), "2024": ("Artigas", "Central Español", ""), "2025": ("Paysandú", "Huracán", ""),
 "2026": ("Bella Vista", "Bella Italia", "")}
def igual(a, b):
    import unicodedata
    n = lambda s: unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    a, b = n(a), n(b)
    a = a.replace("montevideo city torque", "torque").replace("oriental de la paz", "oriental").replace("de paso de la arena", "")
    return bool(b) and (b in a or a.split()[0] == b.split()[0])
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def clubes_comp(slug):
    d = defaultdict(set)
    for t, c in db.execute("""select e.temporada, cl.nome from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
                              join clube cl on cl.clube_id in (p.mandante_id, p.visitante_id) where co.slug=?""", (slug,)):
        d[t].add(c)
    for t, c in db.execute("""select e.temporada, cl.nome from classificacao_final f join edicao e using(edicao_id) join competicao co using(competicao_id)
                              join clube cl using(clube_id) where co.slug=?""", (slug,)):
        d[t].add(c)
    return d
u2 = clubes_comp("uru-2"); u1 = clubes_comp("uru-1")
reb2 = defaultdict(set)
for t, c in db.execute("""select e.temporada, cl.nome from classificacao_final f join edicao e using(edicao_id) join competicao co using(competicao_id)
                          join clube cl using(clube_id) where co.slug='uru-2' and f.situacao='rebaixado'"""):
    reb2[t].add(c)
ini = lambda t: int(t[:4])
def seguinte(d, t):
    ks = sorted((k for k in d if ini(k) > ini(t) or (k != t and ini(k) == ini(t) and "/" in k)), key=ini)
    return ks[0] if ks else None
def anterior(d, t):
    ks = sorted((k for k in d if ini(k) < ini(t)), key=ini)
    return ks[-1] if ks else None
print("== campeão e vice x Wikipédia es")
for t, (c, v, o) in ES.items():
    e = ed[t]
    ok_c = igual(e["campeao"], c); ok_v = (not v) or igual(e["vice"] or "-", v)
    if not ok_c or not ok_v or (v and not e["vice"]):
        print(f"{t}\tpacote {e['campeao']} / {e['vice'] or '-'}\tes {c} / {v or '-'}")
print("== campeão na uru-2 seguinte (banco)")
for t, e in ed.items():
    if not e["campeao"] or ini(t) < 1942: continue
    s = seguinte(u2, t)
    if s and e["campeao"] not in u2[s] and e["campeao"] not in u1.get(s, set()):
        print(f"{t}\t{e['campeao']} não está na uru-2 {s}")
print("== clube na uru-2 (ou uru-1) e na uru-3 no mesmo ano")
for t in sorted(jog, key=ini):
    a = jog[t] & u2.get(t, set()); b = jog[t] & u1.get(t, set())
    if a or b: print(f"{t}\turu-2: {sorted(a)}  uru-1: {sorted(b)}")
print("== rebaixados da uru-2 (banco) e a uru-3 seguinte")
for t in sorted(reb2, key=ini):
    s = seguinte(jog, t)
    for c in sorted(reb2[t]):
        if ini(t) >= 1994 and s and c not in jog[s]:
            print(f"uru-2 {t}: {c} rebaixado; não está na uru-3 {s}")
print("== clubes novos da uru-3 (não estavam na uru-3 anterior) que vieram de onde?")
for t in sorted(jog, key=ini):
    if ini(t) < 1997 or not jog[t]: continue
    a = anterior({k: v for k, v in jog.items() if v}, t)
    if not a: continue
    u2a = u2.get(anterior(u2, t) or "", set()) if anterior(u2, t) else set()
    novos = jog[t] - jog[a]
    for c in sorted(novos):
        print(f"{t}\tnovo: {c}\t{'caiu da uru-2 ' + str(anterior(u2, t)) if c in u2a else ''}")
