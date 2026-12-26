"""RC6/CC17: nas 20 ligas, todo gol do gols.csv aponta para um jogo que existe e cujo mandante ou visitante é o clube do gol;
compara a66277554 x atual. Uso: python -I revisao/RC6/CC17/gols_ids.py > revisao/RC6/CC17/gols_ids_saida.txt"""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
S = ["mex-1", "crc-1", "hon-1", "gua-1", "slv-1", "pan-1", "jam-1", "tri-1", "hai-1", "sur-1", "cuw-1", "dom-1", "cub-1",
     "guy-1", "pur-1", "lca-1", "atg-1", "vin-1", "usa-1", "can-1"]
def ler(rev, s, a):
    if rev is None:
        return list(csv.DictReader(open(f"data/coleta/{s}/pacote/{a}.csv", encoding="utf-8")))
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{rev}:data/coleta/{s}/pacote/{a}.csv"],
                                                          capture_output=True).stdout.decode("utf-8"))))
for s in S:
    out = []
    for rev in ("a66277554", None):
        P = {j["id"]: j for j in ler(rev, s, "partidas")}
        G = ler(rev, s, "gols")
        cp = [k for k in G[0].keys() if "partida" in k][0] if G else None
        ruim = [g for g in G if g[cp] not in P or g["clube"] not in (P[g[cp]]["mandante"], P[g[cp]]["visitante"])]
        ids = len(P) == len(set(P))
        out.append((len(G), len(ruim), ruim[:3]))
    print(f"{s}: gols {out[0][0]} -> {out[1][0]}; gol fora do jogo {out[0][1]} -> {out[1][1]}", out[1][2] if out[1][1] else "")
