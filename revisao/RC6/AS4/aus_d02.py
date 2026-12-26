"""RC6/AS4: AUS1-001 (D-02) e AUS1-002 conferidos de forma independente.

Para cada temporada com fase final no pacote atual: números esperados = linha da fase regular do pacote de 16/12
(480d940d7, só fase regular, RSSSF) + os jogos da fase final do pacote atual; ordem esperada = campeão, vice, grupo do
título (2002/03, pela ordem publicada D-74), fase alcançada, pontos da campanha toda, saldo, gols pró, posição na fase
regular. Compara com o classificacao_final.csv atual. Uso: python revisao/RC6/AS4/aus_d02.py
"""
import csv, io, subprocess, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ALC = {"Eliminatória": 1, "Semifinal de classificação": 1, "Semifinal menor": 2, "Semifinal maior": 2, "Semifinais": 3,
       "Preliminar da Grand Final": 3, "Decisão da conferência": 4, "Final": 5}


def git(arq):
    t = subprocess.run(["git", "show", f"480d940d7:data/coleta/aus-1/pacote/{arq}"], capture_output=True).stdout.decode()
    return list(csv.DictReader(io.StringIO(t)))


def atual(arq):
    return list(csv.DictReader(open(f"data/coleta/aus-1/pacote/{arq}", encoding="utf-8")))


old = defaultdict(dict)
for r in git("classificacao_final.csv"):
    old[r["temporada"]][r["clube"].replace("Falcons 2000", "Eastern Pride")] = r
cur = defaultdict(list)
for r in atual("classificacao_final.csv"):
    cur[r["temporada"]].append(r)
E = {r["temporada"]: r for r in atual("edicoes.csv")}
jog = defaultdict(list)
for p in atual("partidas.csv"):
    jog[p["temporada"]].append(p)
GT2003 = ["Perth Glory", "Olympic Sharks", "Adelaide City", "Parramatta Power", "Northern Spirit", "Newcastle Jets"]

out = []
tot_ordem = tot_num = 0
for tp, e in E.items():
    finais = [p for p in jog[tp] if p["fase"] not in ("Liga",)]
    if not finais:
        continue
    pv = int(e["pontos_vitoria"] or 3)
    alc = defaultdict(int)
    ext = defaultdict(lambda: [0] * 7)
    for p in finais:
        for c in (p["mandante"], p["visitante"]):
            alc[c] = max(alc[c], ALC.get(p["fase"], 0))
        if p["gols_mandante"] == "":
            continue
        gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
            x = ext[c]; x[0] += 1; x[1 + (0 if a > b else 1 if a == b else 2)] += 1; x[4] += a; x[5] += b
            x[6] += pv if a > b else 1 if a == b else 0
    linhas = []
    for c, r in old[tp].items():
        reg = [int(r[k] or 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")]
        tot = [reg[i] + ext[c][i] for i in range(7)]
        linhas.append((c, int(r["posicao"]), alc.get(c, 0), tot))
    camp, vice = e["campeao"], e["vice"]
    gt = {c: i for i, c in enumerate(GT2003)} if tp == "2002/03" else {}
    def k(x):
        c, pos, a, t = x
        if not a:
            return (c != camp, c != vice, gt.get(c, 99), 0, 0, 0, 0, pos)
        return (c != camp, c != vice, gt.get(c, 99), -a, -t[6], -(t[4] - t[5]), -t[4], pos)
    esp = sorted(linhas, key=k)
    atu = [r["clube"] for r in sorted(cur[tp], key=lambda r: int(r["posicao"]))]
    d_ord = [(i, x[0], atu[i - 1] if i - 1 < len(atu) else None) for i, x in enumerate(esp, 1)
             if i - 1 >= len(atu) or atu[i - 1] != x[0]]
    curd = {r["clube"]: r for r in cur[tp]}
    d_num = []
    for c, pos, a, t in linhas:
        r = curd.get(c)
        if not r:
            d_num.append(f"{c} ausente"); continue
        v = [int(r[k] or 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")]
        if v != t:
            d_num.append(f"{c}: pacote {v} esperado {t}")
    tot_ordem += len(d_ord); tot_num += len(d_num)
    out.append(f"{tp}: ordem difere em {len(d_ord)}; números diferem em {len(d_num)}; top6 pacote {atu[:6]}")
    for i, c, a in d_ord:
        out.append(f"   pos {i}: esperado {c}, pacote {a}")
    for x in d_num:
        out.append("   " + x)
out.append(f"TOTAL ordem {tot_ordem}; números {tot_num}")
open("revisao/RC6/AS4/aus_d02.txt", "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
