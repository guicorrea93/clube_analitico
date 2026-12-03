"""Pacote x banco x painel: edições, campeão, vice, jogos, clubes da classificação."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys
from base import SLUGS, pacote, painel, banco

sys.stdout.reconfigure(encoding="utf-8")
con = banco()
for slug in SLUGS:
    ed, porj, porc = pacote(slug)
    P = painel(slug)
    eds = {e["id"]: e for e in P["EDS"]}
    edp = {(e["t"] or str(e["ano"])): e for e in P["ED"]}
    (cid,) = con.execute("select competicao_id from competicao where slug=?", (slug,)).fetchone()
    db = {}
    for t, eid, cam, vic in con.execute("""select e.temporada, e.edicao_id, (select nome from clube where clube_id=e.campeao_id),
            (select nome from clube where clube_id=e.vice_id) from edicao e where competicao_id=?""", (cid,)):
        nj = con.execute("select count(*) from partida where edicao_id=?", (eid,)).fetchone()[0] \
            if con.execute("pragma table_info(partida)").fetchall() and any(c[1] == 'fase_id' for c in con.execute("pragma table_info(partida)")) else None
        ncf = con.execute("select count(*) from classificacao_final where edicao_id=?", (eid,)).fetchone()[0]
        db[t] = (cam, vic, nj, ncf)
    print(f"== {slug}: pacote {len(ed)} edições, banco {len(db)}, painel {len(eds)}")
    dif = 0
    for e in ed:
        t = e["temporada"]
        pj = len(porj.get(t, []))
        pc = len(porc.get(t, []))
        d = db.get(t)
        s = eds.get(t)
        h = edp.get(t)
        prob = []
        if d is None:
            prob.append("sem no banco")
        else:
            if d[0] != (e["campeao"] or None):
                prob.append(f"campeao banco {d[0]} x pacote {e['campeao']}")
            if d[1] != (e["vice"] or None):
                prob.append(f"vice banco {d[1]} x pacote {e['vice']}")
            if d[2] is not None and d[2] != pj:
                prob.append(f"jogos banco {d[2]} x pacote {pj}")
            if d[3] != pc:
                prob.append(f"classif banco {d[3]} x pacote {pc}")
        if s is None:
            prob.append("sem no painel")
        else:
            if s["j"] != pj:
                prob.append(f"jogos painel {s['j']} x pacote {pj}")
            if len(s["tab"]) != pc:
                prob.append(f"tab painel {len(s['tab'])} x pacote {pc}")
        if h and h.get("campeao") != (e["campeao"] or None):
            prob.append(f"campeao painel {h.get('campeao')} x pacote {e['campeao']}")
        if h and h.get("vice") != (e["vice"] or None):
            prob.append(f"vice painel {h.get('vice')} x pacote {e['vice']}")
        # campeão é o 1º da classificação?
        c1 = [c for c in porc.get(t, []) if c["posicao"] == "1"]
        if c1 and e["campeao"] and c1[0]["clube"] != e["campeao"]:
            prob.append(f"1º da tabela {c1[0]['clube']} x campeão {e['campeao']}")
        c2 = [c for c in porc.get(t, []) if c["posicao"] == "2"]
        if c2 and e["vice"] and c2[0]["clube"] != e["vice"]:
            prob.append(f"2º da tabela {c2[0]['clube']} x vice {e['vice']}")
        if prob:
            dif += 1
            print(" ", t, "; ".join(prob))
    print("  edições com diferença:", dif)
