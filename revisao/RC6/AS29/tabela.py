# -*- coding: utf-8 -*-
"""RC6/AS29: refaz a tabela (J V E D GP GC) de uma temporada pelos jogos do pacote no commit, contando
vit_m/vit_v/emp sem placar como resultado (sem gols), e compara com a classificacao_final.
Uso: python revisao/RC6/AS29/tabela.py <slug> <commit> <temporada> [rodada_max] [fase]  (só leitura)"""
import csv, io, subprocess, sys
from collections import defaultdict
slug, commit, temp = sys.argv[1:4]
rmax = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] not in ("", "-") else None
fase = sys.argv[5] if len(sys.argv) > 5 else None
def ler(a):
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
T = defaultdict(lambda: [0]*7)  # J V E D GP GC semplacar
for p in ler("partidas"):
    if p["temporada"] != temp: continue
    if fase and p["fase"] != fase: continue
    if rmax and (not p["rodada"].isdigit() or int(p["rodada"]) > rmax): continue
    m, v, e = p["mandante"], p["visitante"], p["resultado_especial"]
    gm, gv = p["gols_mandante"], p["gols_visitante"]
    if e in ("n/p", "adiado", "anulado"): continue
    if gm != "" and gv != "":
        gm, gv = int(gm), int(gv); res = "m" if gm > gv else "v" if gv > gm else "e"
        if e == "awd" and gm == gv == 0: res = "d2"
    elif e in ("vit_m", "wo_m"): res, gm, gv = "m", 0, 0
    elif e in ("vit_v", "wo_v"): res, gm, gv = "v", 0, 0
    elif e == "emp": res, gm, gv = "e", 0, 0
    else:
        print("  sem resultado:", p["id"], m, v, e); continue
    for c, gp, gc, r in ((m, gm, gv, res), (v, gv, gm, {"m": "v", "v": "m"}.get(res, res))):
        t = T[c]; t[0] += 1; t[4] += gp; t[5] += gc
        if r == "m": t[1] += 1
        elif r == "e": t[2] += 1
        else: t[3] += 1
        if gm == gv == 0 and e in ("vit_m", "vit_v", "emp"): t[6] += 1
print(f"{slug} {temp} (commit {commit}{', até a rodada ' + str(rmax) if rmax else ''})")
cf = {r["clube"]: r for r in ler("classificacao_final") if r["temporada"] == temp}
for c, t in sorted(T.items(), key=lambda x: -(x[1][1]*3 + x[1][2])):
    f = cf.get(c)
    fs = f"{f['posicao']:>2} {f['jogos']} {f['vitorias']} {f['empates']} {f['derrotas']} {f['gols_pro']}-{f['gols_contra']} {f['pontos']}" if f else "-"
    ok = f and [str(x) for x in t[:4]] == [f["jogos"], f["vitorias"], f["empates"], f["derrotas"]]
    print(f"  {c:32} jogos {t[0]:>2} {t[1]:>2} {t[2]:>2} {t[3]:>2} {t[4]:>3}-{t[5]:<3} (sem placar {t[6]}) | classif: {fs} {'OK' if ok else '<<'}")
