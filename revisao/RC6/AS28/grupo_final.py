# -*- coding: utf-8 -*-
"""RC6/AS28 (D-02 A): edições em que o título sai de uma fase de liga num grupo só (o campeão tem na observação o nome
da fase, não "campeão"): mostra a ordem do pacote dos clubes dessa fase e a tabela da fase pelos jogos dela (pontos da
edição; o empate nos pênaltis dá o ponto ao vencedor dos pênaltis se a edição diz "pênaltis"). Só leitura.
Uso: python revisao/RC6/AS28/grupo_final.py <slug> <commit>"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug, c = sys.argv[1:3]
def ler(a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
ed = {e["temporada"]: e for e in ler("edicoes")}
cl = defaultdict(list)
for r in ler("classificacao_final"):
    cl[r["temporada"]].append(r)
pt = defaultdict(list)
for p in ler("partidas"):
    pt[(p["temporada"], p["fase"].lower())].append(p)
for t, rows in cl.items():
    camp = [r for r in rows if r["situacao"] == "campeao"]
    if not camp:
        continue
    f = camp[0]["observacao"].split(";")[0].split(",")[0].strip().lower()
    if f in ("campeão", "") or "grupo" in camp[0]["observacao"].lower():
        continue
    fase_rows = [r for r in rows if r["observacao"].split(";")[0].split(",")[0].strip().lower() == f]
    jogos = pt.get((t, f), [])
    pv = int(ed[t]["pontos_vitoria"] or 2)
    tab = defaultdict(lambda: [0, 0, 0, 0])
    for p in jogos:
        try:
            gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        except ValueError:
            continue
        for cc, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
            x = tab[cc]; x[0] += 1; x[2] += a; x[3] += b
            x[1] += pv if a > b else (1 if a == b else 0)
    print(f"== {t} fase '{f}' ({len(jogos)} jogos): pacote:", [(r["posicao"], r["clube"]) for r in fase_rows])
    print("     tabela da fase pelos jogos:", sorted(((-v[1], -(v[2] - v[3]), -v[2], k) for k, v in tab.items()))[:8])
