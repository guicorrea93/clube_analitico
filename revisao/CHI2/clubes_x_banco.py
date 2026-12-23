"""Clubes da chi-2 (pacote) contra o banco (clubes do Chile, chi-1 e chi-copa) e os pacotes chi-1, chi-copa e chi-3.
Uso (na raiz): python -I revisao/CHI2/clubes_x_banco.py > revisao/CHI2/clubes_x_banco_saida.txt"""
import csv, sqlite3, sys, unicodedata, difflib
sys.stdout.reconfigure(encoding="utf-8")
def k(s): return "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(ch) != "Mn")
P = "data/coleta/%s/pacote/"
def L(slug, f): return list(csv.DictReader(open(P % slug + f, encoding="utf-8")))
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
bd = {}
for cid, nome, pais, reg, cid_ in db.execute("select clube_id,nome,pais_id,regiao,cidade from clube"):
    bd.setdefault(k(nome), []).append((cid, nome, pais, reg, cid_))
comps = {}
for slug in ("chi-1", "chi-copa"):
    cid = db.execute("select competicao_id from competicao where slug=?", (slug,)).fetchone()[0]
    s = set()
    for (n,) in db.execute("select distinct c.nome from partida p join edicao e using(edicao_id) join clube c on c.clube_id in (p.mandante_id,p.visitante_id) where e.competicao_id=?", (cid,)): s.add(n)
    for (n,) in db.execute("select distinct c.nome from classificacao_final f join edicao e using(edicao_id) join clube c using(clube_id) where e.competicao_id=?", (cid,)): s.add(n)
    comps[slug] = s
pk = {}
for slug in ("chi-1", "chi-copa", "chi-3"):
    try: pk[slug] = {r["clube"]: r for r in L(slug, "clubes.csv")}
    except Exception as ex: print("sem", slug, ex)
chi_bd = [v for vs in bd.values() for v in vs if v[2] == 10]
for r in L("chi-2", "clubes.csv"):
    n = r["clube"]; hits = bd.get(k(n), [])
    onde = [s for s in comps if n in comps[s]] + [s + "(pac)" for s in pk if n in pk[s]]
    linha = f"{n} | {r['regiao']} / {r['cidade']} / {r['pais']}"
    if not hits:
        sim = difflib.get_close_matches(k(n), [k(x[1]) for x in chi_bd], n=3, cutoff=0.75)
        print(f"NOVO  {linha} | parecidos no banco: {sim} | em: {onde}")
    else:
        for h in hits:
            dif = "" if (h[3] or "", h[4] or "") == (r["regiao"], r["cidade"]) and h[2] == 10 else f"  <-- banco: pais {h[2]} {h[3]} / {h[4]}"
            print(f"BANCO {linha} | em: {onde}{dif}")
    for s in pk:
        x = pk[s].get(n)
        if x and (x["regiao"], x["cidade"]) != (r["regiao"], r["cidade"]): print(f"   DIF pacote {s}: {x['regiao']} / {x['cidade']}")
