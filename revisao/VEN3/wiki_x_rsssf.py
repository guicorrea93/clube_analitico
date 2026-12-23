"""Revisão VEN3: jogos de 2006/07 a 2010/11 (fonte do pacote: RSSSF) x jogos das páginas da Wikipédia em espanhol da mesma
temporada (que a coleta só usou para as tabelas): placar e data, casando por temporada + par de clubes (mandante, visitante).
Uso: python -I revisao/VEN3/wiki_x_rsssf.py"""
import csv, sys, collections
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "coleta" / "ven-3")); sys.path.insert(0, str(R / "coleta" / "comum-sulamerica"))
from wikipedia_jogos import jogos
from clubes_ven3 import clube
import edicoes
P = collections.defaultdict(list)
for r in csv.DictReader(open(R / "data/coleta/ven-3/pacote/partidas.csv", encoding="utf-8")):
    P[r["temporada"]].append(r)
tot = collections.Counter()
for e in edicoes.EDICOES:
    if not e.trechos or e.wiki is None or e.temporada not in ("2006/07", "2007/08", "2008/09", "2009/10", "2010/11"):
        continue
    try:
        js = jogos(e.wiki)
    except Exception as x:
        print(e.temporada, "erro leitor", x); continue
    pac = collections.defaultdict(list)
    for r in P[e.temporada]:
        if r["fonte"].startswith("RSSSF"):
            pac[(r["fase"].split(":")[0], r["mandante"], r["visitante"])].append(r)
    n = ok_p = ok_d = 0; dif = []; sem = []
    for j in js:
        try:
            m = clube(j.mandante, e.ano_inicio, e.temporada) if clube.__code__.co_argcount > 2 else clube(j.mandante, e.ano_inicio)
            v = clube(j.visitante, e.ano_inicio, e.temporada) if clube.__code__.co_argcount > 2 else clube(j.visitante, e.ano_inicio)
        except Exception:
            m, v = j.mandante, j.visitante
        m = e.nomes.get(j.mandante, m) if hasattr(e, "nomes") else m
        v = e.nomes.get(j.visitante, v) if hasattr(e, "nomes") else v
        fz = (getattr(j, "fase", "") or "").split(":")[0]
        cand = pac.get((fz, m, v), [])
        if not cand:
            sem.append(f"[{fz}] {j.data} {j.mandante} {j.gm}-{j.gv} {j.visitante} [{m} x {v}]"); continue
        n += 1
        best = min(cand, key=lambda r: (r["data"] != (j.data or ""), (r["gols_mandante"], r["gols_visitante"]) != (str(j.gm), str(j.gv))))
        if (best["gols_mandante"], best["gols_visitante"]) == (str(j.gm), str(j.gv)) or (best["resultado_especial"] and j.gm is None):
            ok_p += 1
        else:
            dif.append(f"[{fz}] {best['data']} {m} {best['gols_mandante']}-{best['gols_visitante']} {v}  | wiki {j.data} {j.gm}-{j.gv} ({j.texto})")
        if best["data"] == (j.data or ""):
            ok_d += 1
    tot["casados"] += n; tot["placar"] += ok_p; tot["data"] += ok_d
    print(f"== {e.temporada}: wiki {len(js)} jogos; casados {n}; placar igual {ok_p}; data igual {ok_d}; sem par no pacote {len(sem)}")
    for d in dif[:30]: print("   PLACAR", d)
    for s in sem[:8]: print("   SEM", s)
print(tot)
