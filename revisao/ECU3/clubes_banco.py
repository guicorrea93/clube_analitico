"""Clubes do pacote x clubes do banco do mesmo país: os que já existem (mesmo nome), os novos, e os novos parecidos com
um do banco (possível duplicado) ou com nome de outro país. Uso: python -I revisao/ECU3/clubes_banco.py <slug> <PAIS>"""
import csv, sqlite3, sys, unicodedata, re, difflib
sys.stdout.reconfigure(encoding="utf-8")
s, pais = sys.argv[1], sys.argv[2]
sa = lambda x: re.sub(r"[^a-z0-9 ]", "", "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn").lower())
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
pid = db.execute("select pais_id from pais where codigo=? or sigla=?", (pais, pais)).fetchone() if False else None
cols = [r[1] for r in db.execute("pragma table_info(pais)")]
banco = {}
for cid, nome, cidade, pnome in db.execute("select c.clube_id, c.nome, c.cidade, p.* from clube c join pais p using(pais_id)".replace("p.*", "p." + cols[1])):
    banco[nome] = (cidade, pnome)
comps = {}
for nome, slug in db.execute("""select distinct c.nome, k.slug from clube c join (select edicao_id, clube_id from classificacao_final
    union select edicao_id, mandante_id from partida union select edicao_id, visitante_id from partida) x using(clube_id)
    join edicao e using(edicao_id) join competicao k using(competicao_id)"""):
    comps.setdefault(nome, set()).add(slug)
pc = list(csv.DictReader(open(f"data/coleta/{s}/pacote/clubes.csv", encoding="utf-8")))
exist = [r for r in pc if r["clube"] in banco]; novos = [r for r in pc if r["clube"] not in banco]
print(f"clubes no pacote: {len(pc)}; já no banco: {len(exist)}; novos: {len(novos)}")
for r in exist:
    cid, pn = banco[r["clube"]]
    print(f"  banco: {r['clube']} [{r['cidade']}/{r['pais']}] x banco [{cid}/{pn}] em {sorted(comps.get(r['clube'], []))}")
nomes_b = list(banco)
print("novos parecidos com um clube do banco:")
for r in novos:
    a = sa(r["clube"]); sim = []
    for b in nomes_b:
        rt = difflib.SequenceMatcher(None, a, sa(b)).ratio()
        tok = set(a.split()) - {"de", "fc", "sc", "club", "deportivo", "cd", "la", "el", "ecuador", "equador", "colombia", "atletico", "sporting", "cultural", "social", "y"}
        if rt > 0.8 or (tok and tok <= set(sa(b).split()) and len(tok) >= 1 and rt > 0.6): sim.append((round(rt, 2), b, banco[b][1]))
    if sim: print(f"  {r['clube']} [{r['cidade']}/{r['regiao']}]: {sorted(sim, reverse=True)[:3]}")
