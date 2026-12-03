"""Compara os jogos de uma edição do banco com a página do transfermarkt (gesamtspielplan).
Uso: python -I revisao/ASI/comparar_tm.py <slug> <temporada> <url_tm> [--amostra N]
Mapeia nomes do TM para o banco por votos (mesma data e mesmo placar), depois casa jogos pelo par de clubes
(e data mais próxima). Imprime: casados, placar diferente, data diferente, sobrando de cada lado."""
import sqlite3, sys, os, collections, datetime, random
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.getcwd(), "revisao", "ASI"))
import tm, baixar
slug, temp, url = sys.argv[1], sys.argv[2], sys.argv[3]
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
rows = c.execute("""select p.data, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante, f.nome, p.resultado_especial, p.penaltis_mandante, p.penaltis_visitante
 from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f on f.fase_id=p.fase_id
 join clube cm on cm.clube_id=p.mandante_id join clube cv on cv.clube_id=p.visitante_id where co.slug=? and e.temporada=?""", (slug, temp)).fetchall()
arq = baixar.pegar(url, browser=True)
T = tm.ler(arq)
# votos de nomes
votos = collections.defaultdict(collections.Counter)
por_data = collections.defaultdict(list)
for r in rows: por_data[r[0]].append(r)
for t in T:
    for r in por_data.get(t["data"], []):
        if (r[3], r[4]) == (t["gm"], t["gv"]):
            votos[t["m"]][r[1]] += 1; votos[t["v"]][r[2]] += 1
mapa = {k: v.most_common(1)[0][0] for k, v in votos.items()}
# casa por par
B = collections.defaultdict(list)
for r in rows: B[(r[1], r[2])].append(r)
cas = 0; dif_placar = []; dif_data = []; sobra_tm = []
usados = set()
for t in T:
    m, v = mapa.get(t["m"]), mapa.get(t["v"])
    cands = [r for r in B.get((m, v), []) if id(r) not in usados]
    if not cands:
        sobra_tm.append(t); continue
    def dist(r):
        try: return abs((datetime.date.fromisoformat(r[0]) - datetime.date.fromisoformat(t["data"])).days)
        except Exception: return 9999
    r = min(cands, key=dist); usados.add(id(r)); cas += 1
    if (r[3], r[4]) != (t["gm"], t["gv"]): dif_placar.append((t, r))
    if r[0] != t["data"]: dif_data.append((t, r))
sobra_b = [r for r in rows if id(r) not in usados]
print(f"{slug} {temp}: banco {len(rows)} jogos, TM {len(T)}; casados {cas}; placar diferente {len(dif_placar)}; data diferente {len(dif_data)}; só TM {len(sobra_tm)}; só banco {len(sobra_b)}")
nm = [k for k in votos if k not in mapa]
for t, r in dif_placar: print("  PLACAR", t["data"], t["m"], t["res"], t["v"], "| banco:", r[0], r[1], r[3], "x", r[4], r[2], r[5], r[6] or "", r[7] if r[7] is not None else "", r[8] if r[8] is not None else "")
for t, r in dif_data[:40]: print("  DATA", t["data"], t["m"], t["res"], t["v"], "| banco:", r[0], r[5])
if len(dif_data) > 40: print("  ... mais", len(dif_data) - 40)
for t in sobra_tm[:15]: print("  SO_TM", t)
for r in sobra_b[:15]: print("  SO_BANCO", r)
