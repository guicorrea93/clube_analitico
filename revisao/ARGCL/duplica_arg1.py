"""A copa da liga e as supercopas duplicam jogos da arg-1 (pacote e banco)? Mesmo par de clubes a até 1 dia.
Uso: python -I revisao/ARGCL/duplica_arg1.py"""
import csv, sqlite3, sys, datetime as dt
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.stdout.reconfigure(encoding="utf-8")
arg1 = {}
for p in csv.DictReader(open(RAIZ / "data/coleta/arg-1/pacote/partidas.csv", encoding="utf-8")):
    if p["data"][:4] >= "2012": arg1.setdefault(frozenset((p["mandante"], p["visitante"])), []).append(("pacote", p["temporada"], p["fase"], p["data"]))
con = sqlite3.connect(f"file:{RAIZ / 'db/futebol.db'}?mode=ro", uri=True)
for t, f, d, m, v in con.execute("""SELECT e.temporada, f.nome, p.data, cm.nome, cv.nome FROM partida p JOIN edicao e USING(edicao_id)
        JOIN fase f USING(fase_id) JOIN competicao co ON co.competicao_id=e.competicao_id JOIN clube cm ON cm.clube_id=p.mandante_id
        JOIN clube cv ON cv.clube_id=p.visitante_id WHERE co.slug='arg-1' AND p.data>='2012'"""):
    arg1.setdefault(frozenset((m, v)), []).append(("banco", t, f, d))
tot = 0
for s in ["arg-copa-liga", "arg-supercopa", "arg-supercopa-internacional", "arg-trofeo-campeones", "arg-copa-campeonato"]:
    n = dup = 0
    for p in csv.DictReader(open(RAIZ / "data/coleta" / s / "pacote/partidas.csv", encoding="utf-8")):
        n += 1; d = dt.date.fromisoformat(p["data"])
        hit = [x for x in arg1.get(frozenset((p["mandante"], p["visitante"])), []) if x[3] and abs((dt.date.fromisoformat(x[3]) - d).days) <= 1]
        if hit: dup += 1; print(s, p["temporada"], p["data"], p["mandante"], p["visitante"], hit)
    print(s, n, "jogos;", dup, "também na arg-1"); tot += dup
print("total", tot)
