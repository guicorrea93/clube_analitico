"""Revisão PAR3: acesso e queda. Campeão (e vice) da par-3 no ano N x clubes da par-2 no ano N+1 (banco); rebaixados da
par-2 no ano N x clubes da par-3 no N+1 (pacote); rebaixados da par-3 no N x par-3 do N+1. Uso: python -I revisao/PAR3/sobe_desce.py"""
import csv, sqlite3, sys, collections
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[2]
P = R / "data/coleta/par-3/pacote"
db = sqlite3.connect(f"file:{R/'db/futebol.db'}?mode=ro", uri=True)

def banco(slug):
    part = collections.defaultdict(set); sit = collections.defaultdict(dict); camp = {}
    for t, n in db.execute("""select e.temporada, c.nome from partida p join edicao e using(edicao_id) join competicao k using(competicao_id)
        join clube c on c.clube_id in (p.mandante_id, p.visitante_id) where k.slug=?""", (slug,)):
        part[t].add(n)
    for t, n, s in db.execute("""select e.temporada, c.nome, f.situacao from classificacao_final f join edicao e using(edicao_id)
        join competicao k using(competicao_id) join clube c using(clube_id) where k.slug=?""", (slug,)):
        part[t].add(n); sit[t][n] = s or ""
    for t, a, b in db.execute("""select e.temporada, (select nome from clube where clube_id=e.campeao_id), (select nome from clube where clube_id=e.vice_id)
        from edicao e join competicao k using(competicao_id) where k.slug=?""", (slug,)):
        camp[t] = (a, b)
    return part, sit, camp

p2, s2, c2 = banco("par-2")
p3 = collections.defaultdict(set); s3 = collections.defaultdict(dict); c3 = {}
for r in csv.DictReader(open(P / "partidas.csv", encoding="utf-8")):
    p3[r["temporada"]] |= {r["mandante"], r["visitante"]}
for r in csv.DictReader(open(P / "classificacao_final.csv", encoding="utf-8")):
    p3[r["temporada"]].add(r["clube"]); s3[r["temporada"]][r["clube"]] = r["situacao"]
for r in csv.DictReader(open(P / "edicoes.csv", encoding="utf-8")):
    c3[r["temporada"]] = (r["campeao"], r["vice"])
anos = sorted(c3, key=int)
for t in anos:
    n = str(int(t) + 1)
    if n == "2020": n = "2021"
    camp, vice = c3[t]
    linha = [t]
    if p2.get(n):
        linha.append(f"campeão {camp} na par-2 {n}: {'SIM' if camp in p2[n] else 'NÃO'}")
        if vice: linha.append(f"vice {vice} na par-2 {n}: {'sim' if vice in p2[n] else 'não'}")
    elif n in c2:
        linha.append(f"(par-2 {n} sem clubes; campeão/vice dela: {c2[n]})")
    # rebaixados
    rb3 = [c for c, s in s3.get(t, {}).items() if s == "rebaixado"]
    if rb3:
        linha.append("rebaixados: " + "; ".join(f"{c} {'(volta na par-3 '+n+'!)' if c in p3.get(n, set()) else ''}" for c in rb3))
    if p3.get(t) and p3.get(n):
        sai = sorted(p3[t] - p3[n]); entra = sorted(p3[n] - p3[t])
        linha.append(f"saem em {n}: {sai}")
        linha.append(f"entram em {n}: {entra}")
        # quem entra veio da par-2 (rebaixado)?
        rb2 = [c for c, s in s2.get(t, {}).items() if s == "rebaixado"]
        linha.append(f"rebaixados da par-2 {t}: {rb2} -> na par-3 {n}: {[c for c in rb2 if c in p3[n]]}")
        # quem sai foi para a par-2?
        linha.append(f"que saem e estão na par-2 {n}: {[c for c in sai if c in p2.get(n, set())]}")
    print("\n   ".join(linha))
