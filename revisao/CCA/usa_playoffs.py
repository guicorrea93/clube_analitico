"""usa-1: datas e fases dos jogos de playoffs no banco x placar diário da ESPN (data/coleta/usa-1/espn, 2002-2025).
Também lista, para 1996-2025, os anos sem fase 'Final' (MLS Cup) e a data do último jogo."""
import json, sys, sqlite3, datetime, re, os
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
ALIAS = {"D.C. United": "DC United", "LA Galaxy": "Los Angeles Galaxy", "MetroStars": "New York Red Bulls", "Kansas City Wizards": "Sporting Kansas City",
         "Dallas Burn": "FC Dallas", "Montreal Impact": "CF Montréal", "CF Montreal": "CF Montréal", "Seattle Sounders FC": "Seattle Sounders",
         "Vancouver Whitecaps FC": "Vancouver Whitecaps", "Houston Dynamo FC": "Houston Dynamo", "LAFC": "Los Angeles FC", "Columbus Crew SC": "Columbus Crew",
         "Chicago Fire FC": "Chicago Fire", "Sporting KC": "Sporting Kansas City", "New York City FC": "New York City FC", "Minnesota United FC": "Minnesota United",
         "Atlanta United FC": "Atlanta United", "Orlando City SC": "Orlando City", "St. Louis CITY SC": "St. Louis City SC", "Portland Timbers": "Portland Timbers"}
def nm(x): return ALIAS.get(x, x)
tot = dif = 0; ruins = []
for ano in range(2002, 2026):
    f = f"data/coleta/usa-1/espn/usa1_{ano}.json"
    if not os.path.exists(f): continue
    espn = json.load(open(f, encoding="utf-8"))
    ev = []
    for g in espn:
        dt = datetime.datetime.fromisoformat(g["data_hora"].replace("Z", "+00:00")) - datetime.timedelta(hours=6)
        ev.append((dt.date(), nm(g["mandante"]), nm(g["visitante"]), g["gols_mandante"], g["gols_visitante"]))
    jogos = db.execute("""select p.data, f.nome, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante from partida p join edicao e using(edicao_id)
        join competicao c using(competicao_id) join fase f on f.fase_id=p.fase_id join clube cm on cm.clube_id=p.mandante_id
        join clube cv on cv.clube_id=p.visitante_id where c.slug='usa-1' and e.temporada=? and f.nome!='Primeira fase'""", (str(ano),)).fetchall()
    for d, fase, m, v, gm, gv in jogos:
        if not d: continue
        d = datetime.date.fromisoformat(d)
        cand = [e for e in ev if {e[1], e[2]} == {m, v} and e[0] >= datetime.date(ano, 9, 1)]
        if not cand: continue
        tot += 1
        best = min(cand, key=lambda e: abs((e[0] - d).days))
        # o jogo certo: mesmo mando e mesmo placar
        same = [e for e in cand if e[1] == m and e[2] == v and str(e[3]) == str(gm) and str(e[4]) == str(gv)]
        ref = min(same, key=lambda e: abs((e[0] - d).days)) if same else best
        if abs((ref[0] - d).days) > 1:
            dif += 1; ruins.append((ano, fase, m, v, gm, gv, d.isoformat(), ref[0].isoformat()))
print(f"playoffs 2002-2025 com par na ESPN: {tot}; data diferente (>1 dia): {dif}")
from collections import Counter
print(Counter(r[0] for r in ruins))
with open("revisao/CCA/usa_playoffs_datas.txt", "w", encoding="utf-8") as fo:
    for r in ruins: fo.write("\t".join(map(str, r)) + "\n")
for r in ruins[:12]: print("  ", r)
print("\nanos sem fase 'Final':")
for (t,) in db.execute("select temporada from edicao e join competicao c using(competicao_id) where c.slug='usa-1' and ano_inicio>=1996 order by ano_inicio"):
    n = db.execute("select count(*) from partida p join edicao e using(edicao_id) join competicao c using(competicao_id) join fase f on f.fase_id=p.fase_id where c.slug='usa-1' and e.temporada=? and f.nome='Final'", (t,)).fetchone()[0]
    if n == 0: print("  ", t)
