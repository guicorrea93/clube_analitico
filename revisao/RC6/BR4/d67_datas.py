"""RC6/BR4: nos 8 anos da D-67 (vindos do Futebol Nacional), jogos que já estavam no pacote de 10/12 (773deb0b) com data
e que agora têm outra data (casados por clubes sem mando + placar). Só leitura. Grava d67_datas_saida.txt"""
import csv, io, subprocess, sys
from collections import defaultdict
from datetime import date
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
ANOS = {"bra-rj-1": ["1980"], "bra-rs-1": ["1970", "1978", "1979"], "bra-pr-1": ["1924", "1955", "1980", "1996"]}
def d(s): a, m, dd = map(int, s.split("-")); return date(a, m, dd)
out = []
for s, anos in ANOS.items():
    old = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"773deb0b:data/coleta/{s}/pacote/partidas.csv"], cwd=RAIZ, capture_output=True).stdout.decode())))
    cur = list(csv.DictReader(open(RAIZ / f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")))
    for a in anos:
        idx = defaultdict(list)
        for q in old:
            if q["temporada"] == a and q["data"]:
                k = frozenset([q["mandante"], q["visitante"]])
                pl = (q["mandante"], q["gols_mandante"], q["gols_visitante"])
                idx[k].append(q)
        dif = []; casados = 0
        for p in cur:
            if p["temporada"] != a or not p["data"]: continue
            k = frozenset([p["mandante"], p["visitante"]])
            cand = [q for q in idx.get(k, []) if (q["mandante"] == p["mandante"] and (q["gols_mandante"], q["gols_visitante"]) == (p["gols_mandante"], p["gols_visitante"])) or (q["mandante"] == p["visitante"] and (q["gols_mandante"], q["gols_visitante"]) == (p["gols_visitante"], p["gols_mandante"]))]
            if not cand: continue
            casados += 1
            if all(q["data"] != p["data"] for q in cand):
                best = min(cand, key=lambda q: abs((d(q["data"]) - d(p["data"])).days))
                dd = (d(p["data"]) - d(best["data"])).days
                dif.append((abs(dd), f'{a} {p["data"]} (10/12: {best["data"]} {best["fonte"]}, {dd:+d} d) {p["mandante"]} {p["gols_mandante"]}-{p["gols_visitante"]} {p["visitante"]} [{p["fase"]}]'))
        out.append(f"# {s} {a}: casados {casados}, data diferente {len(dif)} (>3 dias: {sum(1 for x in dif if x[0] > 3)})")
        out += ["  " + x[1] for x in sorted(dif, reverse=True)]
(Path(__file__).resolve().parent / "d67_datas_saida.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(x for x in out if x.startswith("#")))
