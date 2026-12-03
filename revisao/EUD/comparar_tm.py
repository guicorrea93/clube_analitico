"""Bloco C: placar e data dos jogos do pacote contra o transfermarkt (fonte que a coleta não usou).
Uso: python -I revisao/EUD/comparar_tm.py <slug> <temporada> [<temporada> ...]"""
import datetime as dt
import sys, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tm import jogos as tm_jogos
from base import pacote
from casar import casar

sys.stdout.reconfigure(encoding="utf-8")


def saison(slug, t):
    if "/" in t:
        return int(t[:4])
    return int(t) - 1   # ano civil: o transfermarkt usa o ano anterior


def comparar(slug, temporadas, fases=None):
    ed, porj, porc = pacote(slug)
    tot = defaultdict(int)
    for t in temporadas:
        pj = [p for p in porj.get(t, []) if not p["fase"].startswith("Desempate") and (not fases or p["fase"] in fases)]
        tj, u = tm_jogos(slug, saison(slug, t))
        if not tj or (tj[0]["data"] and abs(int(tj[0]["data"][:4]) - int(t[:4])) > 1):
            print(f"{t}: transfermarkt sem a temporada ({u})")
            continue
        clubes = {p["mandante"] for p in pj} | {p["visitante"] for p in pj}
        mp = casar(slug, {j["m"] for j in tj} | {j["v"] for j in tj}, clubes)
        sem = sorted(n for n, c in mp.items() if not c)
        por = defaultdict(list)
        for j in tj:
            a, b = mp.get(j["m"]), mp.get(j["v"])
            if a and b:
                por[(a, b)].append(j)
        linhas = []
        n = ok = okd = 0
        for p in pj:
            cand = por.get((p["mandante"], p["visitante"]), [])
            n += 1
            if not cand:
                tot["sem_par"] += 1
                linhas.append(f"sem o jogo no TM: {p['data']} {p['mandante']} x {p['visitante']} {p['gols_mandante']}-{p['gols_visitante']} ({p['fase']})")
                continue
            d0 = dt.date.fromisoformat(p["data"]) if p["data"] else None
            j = min(cand, key=lambda c: abs((dt.date.fromisoformat(c["data"]) - d0).days) if (d0 and c["data"]) else 0)
            gm = p["gols_mandante"]; gv = p["gols_visitante"]
            if gm == "" or (int(gm), int(gv)) != (j["gm"], j["gv"]):
                tot["placar"] += 1
                linhas.append(f"PLACAR {p['data']} {p['mandante']} x {p['visitante']}: pacote {gm}-{gv} {p['resultado_especial']} | TM {j['txt']} {j['data']}")
            else:
                ok += 1
            if d0 and j["data"]:
                dd = (dt.date.fromisoformat(j["data"]) - d0).days
                if dd:
                    tot["data_1" if abs(dd) == 1 else "data_2+"] += 1
                    linhas.append(f"DATA({dd:+d}) {p['mandante']} x {p['visitante']} {gm}-{gv}: pacote {p['data']} | TM {j['data']}")
                else:
                    okd += 1
        tot["jogos"] += n; tot["placar_ok"] += ok; tot["data_ok"] += okd
        print(f"{t}: pacote {len(pj)} jogos, TM {len(tj)}; placar ok {ok}/{n}; data ok {okd}; sem casar no TM {sem}; {u}")
        for l in linhas:
            print("    " + l)
    print(dict(tot))
    return tot


if __name__ == "__main__":
    comparar(sys.argv[1], sys.argv[2:])
