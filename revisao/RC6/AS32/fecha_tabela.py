"""AS32 (02/01/2027): tabela calculada dos jogos x classificacao_final de uma temporada (só leitura, git show).
Uso: python revisao/RC6/AS32/fecha_tabela.py <slug> <commit> <temporada> [pontos_vitoria=3]"""
import csv, io, subprocess, sys
from collections import defaultdict
slug, c, t = sys.argv[1:4]
pv = int(sys.argv[4]) if len(sys.argv) > 4 else 3
R = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
def ler(a):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"],
                                                          capture_output=True, cwd=R).stdout.decode())))
T = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
for p in ler("partidas"):
    if p["temporada"] != t:
        continue
    m, v = p["mandante"], p["visitante"]
    e = p["resultado_especial"]
    if p["gols_mandante"] != "" and e in ("", "awd", "wo_m", "wo_v"):
        gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        r = (gm > gv) - (gm < gv)
    elif e in ("vit_m", "wo_m"):
        gm = gv = 0; r = 1
    elif e in ("vit_v", "wo_v"):
        gm = gv = 0; r = -1
    elif e == "emp":
        gm = gv = 0; r = 0
    else:
        continue
    for cl, gp, gc, rr in ((m, gm, gv, r), (v, gv, gm, -r)):
        x = T[cl]; x[0] += 1; x[1 + (0 if rr > 0 else 1 if rr == 0 else 2)] += 1; x[4] += gp; x[5] += gc
ok = dif = 0
for r in ler("classificacao_final"):
    if r["temporada"] != t:
        continue
    x = T.get(r["clube"], [0] * 6)
    pub = [r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"], r["gols_contra"]]
    calc = [str(v) for v in x]
    if pub == calc:
        ok += 1
    else:
        dif += 1
        print(f"  {r['posicao']:>3} {r['clube']}: tabela {pub} jogos {calc}")
print(f"{slug} {t}: {ok} clubes batem, {dif} diferem")
