"""Revisão PER2: pacote per-2 x banco local (db/futebol.db, só leitura): edições, campeão, vice, jogos (temporada + data +
clubes + placar) e classificação. Uso (na raiz): python -I revisao/PER2/pacote_x_banco.py"""
import csv, sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/per-2/pacote/"
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(db.execute("select clube_id, nome from clube"))
ed_db = {t: (nome.get(c), nome.get(v)) for t, c, v in db.execute(
    "select e.temporada, e.campeao_id, e.vice_id from edicao e join competicao k using(competicao_id) where k.slug='per-2'")}
ed_pk = {r["temporada"]: (r["campeao"] or None, r["vice"] or None) for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
print("edições: pacote", len(ed_pk), "banco", len(ed_db), "campeão/vice diferentes:",
      [(t, ed_pk[t], ed_db.get(t)) for t in ed_pk if ed_pk[t] != ed_db.get(t)])
j_db = Counter((t, d or "", nome[m], nome[v], gm, gv) for t, d, m, v, gm, gv in db.execute(
    "select e.temporada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante from partida p "
    "join edicao e using(edicao_id) join competicao k using(competicao_id) where k.slug='per-2'"))
j_pk = Counter((r["temporada"], r["data"], r["mandante"], r["visitante"], int(r["gols_mandante"]) if r["gols_mandante"] else None,
                int(r["gols_visitante"]) if r["gols_visitante"] else None) for r in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")))
print("jogos: pacote", sum(j_pk.values()), "banco", sum(j_db.values()), "só no pacote", sum((j_pk - j_db).values()),
      "só no banco", sum((j_db - j_pk).values()))
print("   exemplos só no pacote:", list((j_pk - j_db))[:3], "só no banco:", list((j_db - j_pk))[:3])
c_db = Counter((t, nome[c], pos, pts) for t, c, pos, pts in db.execute(
    "select e.temporada, f.clube_id, f.posicao, f.pontos from classificacao_final f join edicao e using(edicao_id) "
    "join competicao k using(competicao_id) where k.slug='per-2'"))
c_pk = Counter((r["temporada"], r["clube"], int(r["posicao"]), int(r["pontos"]) if r["pontos"] else None)
               for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")))
print("classificação: pacote", sum(c_pk.values()), "banco", sum(c_db.values()), "só no pacote", sum((c_pk - c_db).values()),
      "só no banco", sum((c_db - c_pk).values()), list(c_db - c_pk)[:3])
