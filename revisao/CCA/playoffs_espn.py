"""Datas das fases finais (tudo que não é 'Primeira fase') no banco x placar diário da ESPN guardado pela coleta.
uso: python -I revisao/CCA/playoffs_espn.py <slug> <pasta_espn> <prefixo_arquivo>   (ex.: mex-1 data/coleta/mex-1/espn mex1_)"""
import json, sys, sqlite3, datetime, glob, os, re
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
slug, pasta, pref = sys.argv[1:4]
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nomes = {}
for n, c in db.execute("select cn.nome, c.nome from clube_nome cn join clube c using(clube_id) where cn.fonte like '%espn%'"):
    nomes.setdefault(n, c)
ev = []
for f in sorted(glob.glob(os.path.join(pasta, pref + "*.json"))):
    for g in json.load(open(f, encoding="utf-8")):
        dt = datetime.datetime.fromisoformat(g["data_hora"].replace("Z", "+00:00")) - datetime.timedelta(hours=6)
        ev.append((dt.date(), nomes.get(g["mandante"], g["mandante"]), nomes.get(g["visitante"], g["visitante"]), str(g["gols_mandante"]), str(g["gols_visitante"])))
jogos = db.execute("""select e.temporada, p.data, f.nome, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante from partida p join edicao e using(edicao_id)
    join competicao c using(competicao_id) join fase f on f.fase_id=p.fase_id join clube cm on cm.clube_id=p.mandante_id
    join clube cv on cv.clube_id=p.visitante_id where c.slug=? and f.nome not in ('Primeira fase','Fase única') and p.data >= '2002-01-01'""", (slug,)).fetchall()
tot = 0; ruins = []
for t, d, fase, m, v, gm, gv in jogos:
    if not d: continue
    d = datetime.date.fromisoformat(d)
    cand = [e for e in ev if e[1] == m and e[2] == v and e[3] == str(gm) and e[4] == str(gv) and abs((e[0] - d).days) <= 40]
    if not cand: continue
    tot += 1
    ref = min(cand, key=lambda e: abs((e[0] - d).days))
    if abs((ref[0] - d).days) > 1: ruins.append((t, fase, m, v, gm, gv, d.isoformat(), ref[0].isoformat()))
print(f"{slug}: jogos de fase final (2002+) com par na ESPN (mesmo mando e placar): {tot}; data diferente (>1 dia): {len(ruins)}")
print(Counter(r[1] for r in ruins).most_common())
print("edições:", sorted(Counter(r[0] for r in ruins).items()))
with open(f"revisao/CCA/{slug}_fases_finais_datas.txt", "w", encoding="utf-8") as fo:
    for r in ruins: fo.write("\t".join(map(str, r)) + "\n")
for r in ruins[:8]: print("  ", r)
