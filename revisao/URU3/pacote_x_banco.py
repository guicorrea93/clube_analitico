"""uru-3: pacote x banco local (db/futebol.db, só leitura): edições, campeão/vice, jogos (por temporada+data+clubes+placar)
e classificação (temporada+clube). Uso (na raiz): python -I revisao/URU3/pacote_x_banco.py"""
import csv, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/uru-3/pacote/"
L = lambda f: list(csv.DictReader(open(P + f, encoding="utf-8")))
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
cid = db.execute("select competicao_id from competicao where slug='uru-3'").fetchone()[0]
nome = dict(db.execute("select clube_id, nome from clube"))
ed_b = {r[0]: r for r in db.execute("select temporada, campeao_id, vice_id, edicao_id, num_clubes from edicao where competicao_id=?", (cid,))}
ed_p = {r["temporada"]: r for r in L("edicoes.csv")}
print("edições pacote/banco:", len(ed_p), len(ed_b), "faltam no banco:", set(ed_p) - set(ed_b), "sobram:", set(ed_b) - set(ed_p))
for t, r in ed_p.items():
    b = ed_b.get(t)
    if b and (nome.get(b[1]) != r["campeao"] or nome.get(b[2]) != r["vice"]):
        print("campeão/vice", t, r["campeao"], r["vice"], "| banco", nome.get(b[1]), nome.get(b[2]))
cols = [d[1] for d in db.execute("pragma table_info(partida)")]
print("colunas partida:", cols)
jb = Counter()
for t, d, m, v, gm, gv in db.execute("""select e.temporada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante
        from partida p join edicao e using(edicao_id) where e.competicao_id=?""", (cid,)):
    jb[(t, d or "", nome[m], nome[v], "" if gm is None else str(gm), "" if gv is None else str(gv))] += 1
jp = Counter((r["temporada"], r["data"], r["mandante"], r["visitante"], r["gols_mandante"], r["gols_visitante"]) for r in L("partidas.csv"))
print("jogos pacote/banco:", sum(jp.values()), sum(jb.values()), "só no pacote:", list((jp - jb).items())[:10], "só no banco:", list((jb - jp).items())[:10])
cb = {}
for t, c, pos, j, pts, sit in db.execute("""select e.temporada, f.clube_id, f.posicao, f.jogos, f.pontos, f.situacao
        from classificacao_final f join edicao e using(edicao_id) where e.competicao_id=?""", (cid,)):
    cb[(t, nome[c])] = (str(pos), "" if j is None else str(j), "" if pts is None else str(pts), sit or "")
cp = {(r["temporada"], r["clube"]): (r["posicao"], r["jogos"], r["pontos"], r["situacao"]) for r in L("classificacao_final.csv")}
print("classificação pacote/banco:", len(cp), len(cb))
for k in sorted(set(cp) | set(cb)):
    if cp.get(k) != cb.get(k): print("classif", k, "pacote", cp.get(k), "banco", cb.get(k))
cl = {r["clube"]: r for r in L("clubes.csv")}
faltam = [c for c in cl if c not in set(nome.values())]
print("clubes do pacote ausentes no banco:", faltam)
