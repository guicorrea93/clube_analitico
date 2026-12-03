"""MLS 1996: o banco tem mandante e visitante trocados? Compara com o transfermarkt (mandante primeiro) nos dois sentidos."""
import sys, sqlite3, datetime, importlib.util
sys.stdout.reconfigure(encoding="utf-8")
spec = importlib.util.spec_from_file_location("tm", "revisao/CCA/tm_comparar.py")
src = open("revisao/CCA/tm_comparar.py", encoding="utf-8").read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "tm", "exec"), ns)
tm = ns["tm_jogos"](["data/cache/revisao/CCA/tmus_mls_1995.html"])
M = {"D.C. United": "DC United", "New York/New Jersey Metrostars": "New York Red Bulls", "Kansas City Wiz": "Sporting Kansas City",
     "Dallas Burn": "FC Dallas", "San Jose Clash": "San Jose Earthquakes", "Tampa Bay Mutiny (1994 - 2002)": "Tampa Bay Mutiny"}
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
jogos = db.execute("""select p.data, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante, p.publico from partida p join edicao e using(edicao_id)
  join competicao c using(competicao_id) join clube cm on cm.clube_id=p.mandante_id join clube cv on cv.clube_id=p.visitante_id
  join fase f on f.fase_id=p.fase_id where c.slug='usa-1' and e.temporada='1996' and f.nome='Primeira fase'""").fetchall()
mesmo = inv = nada = 0
ex = []
for g in tm:
    m, v = M.get(g["m"], g["m"]), M.get(g["v"], g["v"])
    d = datetime.date.fromisoformat(g["data"])
    perto = [j for j in jogos if abs((datetime.date.fromisoformat(j[0]) - d).days) <= 1]
    if any(j[1] == m and j[2] == v for j in perto): mesmo += 1
    elif any(j[1] == v and j[2] == m for j in perto):
        inv += 1
        if len(ex) < 5: ex.append((g["data"], g["m"], g["res"], g["v"], [j for j in perto if j[1] == v and j[2] == m][0]))
    else: nada += 1
print(f"MLS 1996, fase regular: TM {len(tm)} jogos; mesmo mando {mesmo}; mando invertido {inv}; sem par por data {nada}")
for x in ex: print("  ", x)
