"""Revisão CHI3: coerência da chi-3 (pacote) com a chi-2 (pacote, ainda fora do banco) e a chi-1 (banco):
1) o campeão (e o vice) de cada edição estão na chi-2 da temporada seguinte?
2) clube na chi-3 e na chi-2 (ou chi-1) na mesma temporada;
3) os rebaixados da chi-2 (pacote) aparecem na chi-3 seguinte?
4) os "ascendidos"/"descendidos" da ficha da Wikipédia es de cada edição (lista em revisao/CHI3/paginas_es_saida.txt) x
   pacote (situacao) e x chi-2 seguinte.
Uso (na raiz): python -I revisao/CHI3/acesso.py"""
import csv, re, sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
L = lambda s, f: list(csv.DictReader(open(f"data/coleta/{s}/pacote/{f}", encoding="utf-8")))


def clubes(s):
    d = defaultdict(set)
    for r in L(s, "partidas.csv"): d[r["temporada"]] |= {r["mandante"], r["visitante"]}
    for r in L(s, "classificacao_final.csv"): d[r["temporada"]].add(r["clube"])
    return d


c3, c2 = clubes("chi-3"), clubes("chi-2")
ed3 = {r["temporada"]: r for r in L("chi-3", "edicoes.csv")}
ed2 = {r["temporada"]: r for r in L("chi-2", "edicoes.csv")}
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
c1 = defaultdict(set)
for t, c in db.execute("""select e.temporada, cl.nome from classificacao_final f join edicao e using(edicao_id)
                          join competicao co using(competicao_id) join clube cl using(clube_id) where co.slug='chi-1'"""):
    c1[t].add(c)
fim = lambda e: int(e["ano_fim"])
ini = lambda e: int(e["ano_inicio"])


def seguinte(eds, e):
    """primeira temporada da outra liga que começa depois do fim desta; a Transición de 2013 (1º semestre) e as
    temporadas 2013/14 a 2016/17 (que acabam no 1º semestre) são seguidas pela que começa no mesmo ano"""
    f = fim(e) - (1 if e["temporada"] == "2013 Transición" or fim(e) > ini(e) else 0)
    cand = sorted((x for x in eds.values() if ini(x) > f), key=lambda x: (ini(x), "Transición" not in x["temporada"], x["temporada"]))
    return cand[0]["temporada"] if cand else None


print("== 1) campeão e vice da chi-3 x chi-2 seguinte")
for t, e in ed3.items():
    s = seguinte(ed2, e)
    if not s: print(f"{t}\tsem chi-2 seguinte no pacote"); continue
    st = lambda c: "chi-2 " + s if c in c2[s] else ("chi-1" if any(c in c1[k] for k in c1 if k.startswith(s[:4])) else "AUSENTE")
    print(f"{t}\tcampeão {e['campeao']}: {st(e['campeao'])}\tvice {e['vice']}: {st(e['vice'])}")
print("\n== 2) clube na chi-3 e na chi-2/chi-1 na mesma temporada")
for t in ed3:
    a = c3[t] & c2.get(t, set()); b = c3[t] & c1.get(t, set())
    if a or b: print(f"{t}\tchi-2: {sorted(a)}  chi-1: {sorted(b)}")
print("\n== 3) rebaixados da chi-2 (pacote) x chi-3 seguinte")
for r in L("chi-2", "classificacao_final.csv"):
    if r["situacao"] != "rebaixado": continue
    e = ed2[r["temporada"]]
    if fim(e) < 1980: continue
    s = seguinte(ed3, e)
    if s: print(f"chi-2 {r['temporada']} {r['clube']} rebaixado\t{'na chi-3 ' + s if r['clube'] in c3[s] else 'NÃO está na chi-3 ' + s}")
print("\n== 4) ficha es (ascendidos/descendidos) x pacote")
reb = defaultdict(set)
for r in L("chi-3", "classificacao_final.csv"):
    if r["situacao"] == "rebaixado": reb[r["temporada"]].add(r["clube"])
for l in open("revisao/CHI3/paginas_es_saida.txt", encoding="utf-8"):
    t = l.split("\t")[0]
    m = re.search(r"'descendidos': '([^']*)'", l)
    a = re.search(r"'ascendidos': '([^']*)'", l)
    desc = m.group(1) if m and "}}" not in m.group(1) and "anterior" not in m.group(1) else ""
    print(f"{t}\tficha: sobe [{a.group(1) if a else ''}] desce [{desc}]\tpacote rebaixados: {sorted(reb[t])}")
