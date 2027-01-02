"""BR30: disputas do 3º lugar no 596e7d9d7, nas 27 ligas: jogos entre os dois clubes que caíram na semifinal (ou na fase
de nome 'Disputa do 3º lugar'), depois da semifinal. Confere se o vencedor (agregado; pênaltis) está à frente do perdedor
na classificação. Saída: terceiro_lugar.txt."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
def show(c):
    r = subprocess.run(["git", "show", f"596e7d9d7:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
out = open("revisao/RC6/BR30/terceiro_lugar.txt", "w", encoding="utf-8")
n = ruim = 0
for uf in UFS:
    s = f"bra-{uf}-1"
    parts = defaultdict(list)
    for p in show(f"data/coleta/{s}/pacote/partidas.csv"): parts[p["temporada"]].append(p)
    cls = defaultdict(dict)
    for l in show(f"data/coleta/{s}/pacote/classificacao_final.csv"): cls[l["temporada"]][l["clube"]] = l
    for t, ps in parts.items():
        semi = [p for p in ps if p["fase"] == "Semifinal"]
        fin = {c for p in ps if p["fase"] == "Final" for c in (p["mandante"], p["visitante"])}
        if not semi: continue
        perd = {c for p in semi for c in (p["mandante"], p["visitante"])} - fin
        if len(perd) != 2: continue
        x, y = sorted(perd)
        fim_semi = max(p["data"] for p in semi if p["data"]) if any(p["data"] for p in semi) else ""
        jogos = [p for p in ps if {p["mandante"], p["visitante"]} == {x, y} and p["fase"] != "Semifinal"
                 and (p["data"] >= fim_semi or "lugar" in p["fase"])]
        if not jogos: continue
        n += 1
        gx = gy = px = py = 0
        for p in jogos:
            if p["gols_mandante"] == "": continue
            a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
            if p["mandante"] == y: a, b = b, a
            gx += a; gy += b
            if p["penaltis_mandante"]:
                pa, pb = int(p["penaltis_mandante"]), int(p["penaltis_visitante"])
                if p["mandante"] == y: pa, pb = pb, pa
                px, py = pa, pb
        venc = x if (gx, px) > (gy, py) else y if (gy, py) > (gx, px) else None
        ox, oy = cls[t].get(x), cls[t].get(y)
        if not ox or not oy: continue
        acima = x if int(ox["posicao"]) < int(oy["posicao"]) else y
        ok = venc is None or venc == acima
        ruim += not ok
        out.write(f"{'ERRO ' if not ok else ''}{s} {t}: {x} {gx}-{gy} {y}{f' (pen {px}-{py})' if px or py else ''} "
                  f"[{', '.join(sorted({p['fase'] for p in jogos}))}] | vencedor {venc} | pacote {ox['posicao']}º {x}, {oy['posicao']}º {y}\n")
out.write(f"TOTAL {n} disputas; vencedor atrás do perdedor: {ruim}\n")
out.close()
print(n, ruim)
