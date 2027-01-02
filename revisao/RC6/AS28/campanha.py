# -*- coding: utf-8 -*-
"""RC6/AS28: confere a ordem da classificação final contra a D-295 (sem isento: a campanha toda, com os mata-matas),
calculando a campanha PELOS JOGOS do partidas.csv (empate nos pênaltis = empate; awd/wo pelo placar gravado; vit_m/vit_v/emp
sem placar = resultado sem gols). Dentro de cada bloco da mesma fase (1º termo da observação, sem o grupo), aponta os pares
(a acima de b) em que b tem campanha melhor: pontos (ou pontos por jogo se o nº de jogos difere), depois saldo e gols pró.
Fora: linhas "saiu no meio", "excluído", e as edições cuja observação diz "tabela agregada" (D-74).
Uso: python revisao/RC6/AS28/campanha.py <slug> <commit> [temporada...]  (só leitura, git show)"""
import csv, io, re, subprocess, sys
from collections import defaultdict

slug, commit = sys.argv[1:3]
so = set(sys.argv[3:])


def ler(arq):
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


ed = {e["temporada"]: e for e in ler("edicoes")}
cl = defaultdict(list)
for r in ler("classificacao_final"):
    cl[r["temporada"]].append(r)
camp = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))  # j, pts, gp, gc
for p in ler("partidas"):
    t = p["temporada"]
    pv = int(ed[t]["pontos_vitoria"] or 3) if t in ed else 3
    re_ = p["resultado_especial"]
    m, v = p["mandante"], p["visitante"]
    try:
        gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
    except ValueError:
        if re_ == "vit_m":
            gm, gv = 1, 0
        elif re_ == "vit_v":
            gm, gv = 0, 1
        elif re_ == "emp":
            gm, gv = 0, 0
        else:
            continue
        sem = True
    else:
        sem = False
    if re_ in ("n/p", "anulado"):
        continue
    for c, a, b in ((m, gm, gv), (v, gv, gm)):
        x = camp[t][c]
        x[0] += 1
        x[1] += pv if a > b else (1 if a == b else 0)
        if not sem:
            x[2] += a; x[3] += b


def fase(o):
    f = o.split(";")[0].split(",")[0].strip()
    return re.sub(r"\s*\(.*", "", f)


def num(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


tot = 0
for t in sorted(cl):
    if so and t not in so:
        continue
    obs_ed = ed.get(t, {}).get("observacao", "")
    if "tabela agregada" in obs_ed:
        continue
    ls = sorted(cl[t], key=lambda x: num(x["posicao"]) or 999)
    blocos = defaultdict(list)
    for x in ls:
        if "saiu no meio" in x["observacao"] or "excluído" in x["observacao"] or not x["posicao"]:
            continue
        f = fase(x["observacao"])
        if not f or f.startswith("grupo do") or "empate" in f:
            continue  # tabela única / grupo do título: a ordem da tabela (desempate oficial)
        if f in ("campeão", "vice", "3º lugar", "4º lugar", "final", "disputa do 3º lugar"):
            continue
        blocos[f].append(x)
    for f, b in blocos.items():
        for i in range(len(b)):
            for k in range(i + 1, len(b)):
                a, c = b[i], b[k]
                ja, pa, gpa, gca = camp[t][a["clube"]]
                jc, pc, gpc, gcc = camp[t][c["clube"]]
                pa += num(a["ajuste_pontos"]); pc += num(c["ajuste_pontos"])
                if not ja or not jc or ja < num(a["jogos"]) or jc < num(c["jogos"]):
                    continue  # jogos incompletos no partidas.csv: a tabela da página manda
                if ja == jc:
                    ka, kc = (pa, gpa - gca, gpa), (pc, gpc - gcc, gpc)
                else:
                    ka, kc = (pa / ja, (gpa - gca) / ja, gpa / ja), (pc / jc, (gpc - gcc) / jc, gpc / jc)
                if kc > ka:
                    tot += 1
                    so_desempate = kc[0] == ka[0]
                    print(("  (desempate) " if so_desempate else "") + f"{t} [{f}] {a['posicao']} {a['clube']} ({ja} j, {pa} pts, {gpa}-{gca}) acima de "
                          f"{c['posicao']} {c['clube']} ({jc} j, {pc} pts, {gpc}-{gcc})")
print("total de pares invertidos:", tot)
