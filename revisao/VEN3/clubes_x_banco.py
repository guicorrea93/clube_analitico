"""Revisão PAR3/VEN3: clubes do pacote x banco (nome, cidade, país; em que competições do país o clube já está; nomes
parecidos no banco). Uso: python -I revisao/PAR3/clubes_x_banco.py <slug> <pais_id>"""
import csv, sqlite3, sys, re, unicodedata, collections
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[2]
slug, pais = sys.argv[1], sys.argv[2]
db = sqlite3.connect(f"file:{R/'db/futebol.db'}?mode=ro", uri=True)
def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"\b(fc|club|sc|cd|ac|fbc|de|del|la|el|futbol|sport|deportivo|atletico)\b|[^a-z0-9 ]", " ", s).split()
banco = {}
for cid, n, c, rg, p in db.execute("select c.clube_id,c.nome,c.cidade,c.regiao,p.codigo from clube c left join pais p using(pais_id)" if 0 else
                                    "select clube_id,nome,cidade,regiao,pais_id from clube"):
    banco[n] = (cid, c, rg, p)
comps = collections.defaultdict(set)
for n, s in db.execute("""select distinct c.nome,k.slug from partida p join edicao e using(edicao_id) join competicao k using(competicao_id)
    join clube c on c.clube_id in (p.mandante_id,p.visitante_id) where k.pais_id=?""", (int(pais),)):
    comps[n].add(s)
for n, s in db.execute("""select distinct c.nome,k.slug from classificacao_final f join edicao e using(edicao_id) join competicao k using(competicao_id)
    join clube c using(clube_id) where k.pais_id=?""", (int(pais),)):
    comps[n].add(s)
nomes_pais = [n for n, v in banco.items() if str(v[3]) == pais]
for r in csv.DictReader(open(R / f"data/coleta/{slug}/pacote/clubes.csv", encoding="utf-8")):
    n = r["clube"]
    if n in banco:
        cid, c, rg, p = banco[n]
        flag = "" if (c or "") == (r["cidade"] or "") else f"  <<cidade banco={c} pacote={r['cidade']}"
        if str(p) != pais: flag += f"  <<PAÍS banco={p}"
        print(f"BANCO  {n} [{cid}] {sorted(comps.get(n, []))}{flag}")
    else:
        tk = set(norm(n)) - {"reservas"}
        pare = [m for m in nomes_pais if tk and len(tk & set(norm(m))) >= max(1, len(tk) - 1)]
        print(f"NOVO   {n} ({r['cidade']}) parecidos no banco: {pare[:6]}")
