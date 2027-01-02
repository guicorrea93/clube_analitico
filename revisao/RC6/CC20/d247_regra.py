"""RC6 / CC20: nas 51 edições com ordem mudada pela D-247 (430c1fe4), qual ordem as regras de hoje dão (D-02/D-263/D-268/D-295):
por clube, as fases jogadas, os jogos e pontos por fase; isento (fases diferentes) -> pontos da última fase de liga que todos
jogaram (D-268); sem isento -> campanha toda (D-02 A); grupos de tamanhos diferentes na mesma fase -> pontos por jogo (D-247/D-263).
Uso: python -I revisao/RC6/CC20/d247_regra.py > revisao/RC6/CC20/d247_regra_saida.txt"""
import csv, io, subprocess, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
def ler(s, a, ref):
    t = subprocess.run(["git", "show", f"{ref}:data/coleta/{s}/pacote/{a}.csv"], capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t)))
for s in "crc cub gua hai hon jam mex nca pan tca usa".split():
    s += "-1"
    A, N = defaultdict(list), defaultdict(list)
    for r in ler(s, "classificacao_final", "e0e2d069f"): A[r["temporada"]].append(r)
    for r in ler(s, "classificacao_final", "origin/main"): N[r["temporada"]].append(r)
    ed = {e["temporada"]: e for e in ler(s, "edicoes", "origin/main")}
    J = defaultdict(list)
    for j in ler(s, "partidas", "origin/main"): J[j["temporada"]].append(j)
    for t in N:
        pa = {r["clube"]: r for r in A[t]}; pn = {r["clube"]: r for r in N[t]}
        mud = [c for c in pn if c in pa and pa[c]["posicao"] != pn[c]["posicao"]]
        if not mud: continue
        pv = int(ed[t]["pontos_vitoria"] or 3); pe = int(ed[t].get("pontos_empate") or 1)
        est = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))  # clube -> (fase,grupo) -> [j, pts, gs]
        for j in J[t]:
            if j["gols_mandante"] == "" and j["resultado_especial"] not in ("vit_m", "vit_v", "emp"): continue
            fg = (j["fase"], j["grupo"])
            for c, gp, gc, lado in ((j["mandante"], j["gols_mandante"], j["gols_visitante"], "m"), (j["visitante"], j["gols_visitante"], j["gols_mandante"], "v")):
                e = est[c][fg]; e[0] += 1
                if j["resultado_especial"] == "emp": e[1] += pe; continue
                if j["resultado_especial"] in ("vit_m", "vit_v"):
                    e[1] += pv if j["resultado_especial"] == "vit_" + lado else 0; continue
                gp, gc = int(gp), int(gc)
                e[1] += pv if gp > gc else pe if gp == gc else 0
        sa = sorted(mud, key=lambda c: int(pa[c]["posicao"])); sn = sorted(mud, key=lambda c: int(pn[c]["posicao"]))
        print(f"{s} {t}: antes {[(pa[c]['posicao'], c) for c in sa]} | agora {[(pn[c]['posicao'], c) for c in sn]}")
        for c in sa:
            fs = "; ".join(f"{f}{('/' + g) if g else ''}: {v[0]}j {v[1]}p" for (f, g), v in sorted(est[c].items()))
            print(f"    {c} (total {pn[c]['jogos']}j {pn[c]['pontos']}p): {fs}")
