"""Revisão CHI3/BOL3: clubes do pacote <slug> x banco (db/futebol.db, só leitura) e x os pacotes de todas as coletas:
1) nome do pacote que já existe no banco com outro país ou outra cidade/região (homônimo que o painel juntaria);
2) nome do pacote igual ao de outro pacote (data/coleta/*/pacote/clubes.csv) com outro país ou cidade;
3) clubes novos (fora do banco) parecidos com um do banco do mesmo país (mesmo clube com outro nome?).
Uso (na raiz): python -I revisao/CHI3/clubes_x_banco.py chi-3 CHI"""
import csv, glob, sqlite3, sys, unicodedata, re
sys.stdout.reconfigure(encoding="utf-8")
slug, pais = sys.argv[1], sys.argv[2]
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
B = {}
for nome, sig, reg, cid in db.execute("select c.nome, p.codigo, c.regiao, c.cidade from clube c left join pais p using(pais_id)"):
    B[nome] = (sig, reg or "", cid or "")
pk = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/clubes.csv", encoding="utf-8")))
outros = {}
for f in glob.glob("data/coleta/*/pacote/clubes.csv"):
    s = f.replace("\\", "/").split("/")[2]
    if s == slug: continue
    for r in csv.DictReader(open(f, encoding="utf-8")):
        outros.setdefault(r["clube"], []).append((s, r.get("pais", ""), r.get("cidade", ""), r.get("regiao", "")))
n = lambda s: re.sub(r"[^a-z ]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())
print("== 1) no banco com outro país/cidade")
for r in pk:
    b = B.get(r["clube"])
    if b and (b[0] != r["pais"] or (b[2] and r["cidade"] and n(b[2]) != n(r["cidade"]))):
        print(f"{r['clube']}\tpacote {r['pais']} {r['cidade']} ({r['regiao']})\tbanco {b}")
print("== 2) em outros pacotes com outro país/cidade")
for r in pk:
    for s, p, c, g in outros.get(r["clube"], []):
        if p != r["pais"] or (c and r["cidade"] and n(c) != n(r["cidade"])):
            print(f"{r['clube']}\tpacote {r['pais']} {r['cidade']}\t{s}: {p} {c} ({g})")
print("== 3) novos (fora do banco) com palavra-chave igual a um clube do banco do mesmo país")
paisb = {k: v for k, v in B.items() if v[0] == pais}
STOP = {"de", "del", "la", "el", "los", "las", "club", "deportes", "deportivo", "unido", "union", "municipal", "atletico",
        "real", "sport", "san", "santa", "fc", "cd", "reservas", "chile", "bolivia", "universidad", "juventud", "independiente"}
for r in pk:
    if r["clube"] in B: continue
    pal = {w for w in n(r["clube"]).split() if w not in STOP and len(w) > 3}
    viz = [k for k in paisb if pal & {w for w in n(k).split() if w not in STOP and len(w) > 3}]
    print(f"{r['clube']} ({r['cidade'] or r['regiao'] or '-'})\tnovo\t{'parecidos no banco: ' + '; '.join(viz) if viz else ''}")
