# -*- coding: utf-8 -*-
"""RC6/AS8: varreduras no pacote de um commit (só leitura, git show).
Uso: python revisao/RC6/AS8/varredura.py <slug> <commit> [temporadas para refazer a tabela, separadas por vírgula]"""
import csv, io, re, subprocess, sys
from collections import Counter, defaultdict

slug, commit = sys.argv[1:3]
refazer = sys.argv[3].split(",") if len(sys.argv) > 3 else []


def ler(arq):
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if not r.returncode else []


P, G, C, E, K = ler("partidas"), ler("gols"), ler("classificacao_final"), ler("edicoes"), ler("cartoes")
pid = {p["id"]: p for p in P}
print(f"### {slug} @ {commit}: {len(P)} jogos, {len(G)} gols, {len(K)} cartões")

# 1. soma dos autores x placar
gp = defaultdict(Counter)
for g in G:
    gp[g["partida_id"]][g["clube"]] += 1
ruim = []; fora = []
for i, c in gp.items():
    p = pid.get(i)
    if not p:
        fora.append(i); continue
    clubes = {p["mandante"], p["visitante"]}
    for cl in c:
        if cl not in clubes:
            ruim.append((i, "clube fora do jogo", cl))
    try:
        gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
    except ValueError:
        continue
    if c[p["mandante"]] > gm or c[p["visitante"]] > gv:
        ruim.append((i, "autores a mais", f"{p['mandante']} {gm}-{gv} {p['visitante']}", dict(c)))
print("gols de jogo inexistente:", len(fora), fora[:5])
print("autores incoerentes:", len(ruim))
for r in ruim[:15]: print("   ", r)
# jogos com autores parciais por temporada
parc = Counter(); compl = Counter(); tot = Counter()
for p in P:
    try: n = int(p["gols_mandante"]) + int(p["gols_visitante"])
    except ValueError: continue
    k = sum(gp[p["id"]].values())
    if n:
        tot[p["temporada"]] += 1
        if k == n: compl[p["temporada"]] += 1
        elif k: parc[p["temporada"]] += 1
print("jogos com gols: completos / parciais por temporada (só onde há autor):")
print("   ", {t: (compl[t], parc[t], tot[t]) for t in sorted(tot) if compl[t] or parc[t]})
# 2. nomes
tipos = Counter(g["tipo"] for g in G); print("tipos:", dict(tipos))
sus = Counter()
for g in G:
    n = g["jogador"]
    if not n: continue
    if re.search(r"[\d()\[\]/;:|]|\b(pen|og|o\.g\.|own|penalty|p\.)\b|^\W|\W$|  |\?", n, re.I) or len(n) < 3:
        sus[n] += 1
print("nomes suspeitos:", len(sus), sus.most_common(25))
mins = Counter()
for g in G:
    m = g["minuto"]
    if m and (not m.isdigit() or int(m) > 130 or int(m) < 1): mins[m] += 1
print("minutos estranhos:", mins.most_common(10))
fontes = Counter(g["fonte"] for g in G); print("fontes dos gols:", fontes.most_common(8))
# 3. jogos
dup = Counter((p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"]))) for p in P if p["data"])
print("jogos repetidos (mesmo dia e clubes):", [k for k, v in dup.items() if v > 1][:10])
dia = Counter()
for p in P:
    if p["data"]:
        dia[(p["data"], p["mandante"])] += 1; dia[(p["data"], p["visitante"])] += 1
print("clube com 2 jogos no dia:", [k for k, v in dia.items() if v > 1][:15])
print("clube x ele mesmo:", [p["id"] for p in P if p["mandante"] == p["visitante"]])
hora = Counter(p["hora"][:2] for p in P if p["hora"]); print("horas (hh):", sorted(hora.items()))
pub = [int(p["publico"]) for p in P if p["publico"].isdigit()]
print("público: n", len(pub), "min", min(pub) if pub else None, "max", max(pub) if pub else None,
      "zeros", sum(1 for x in pub if x == 0), "não numérico", [p["publico"] for p in P if p["publico"] and not p["publico"].isdigit()][:5])
est = Counter(p["estadio"] for p in P if p["estadio"]); print("estádios distintos:", len(est), est.most_common(5))
# datas fora da janela
fora = []
for p in P:
    if not p["data"]: continue
    t = p["temporada"]; a = re.findall(r"\d{4}", t.replace("/", " "))
    y = int(p["data"][:4]); a0 = int(t[:4]); a1 = a0 + 1 if "/" in t else a0
    if y < a0 or y > a1: fora.append((p["id"], t, p["data"]))
print("datas fora da temporada:", len(fora), fora[:10])
# cartões
if K:
    print("cartões: campos", list(K[0].keys()), Counter(k.get("tipo") for k in K))
    kk = [k for k in K if k["partida_id"] in pid and k.get("clube") and k["clube"] not in (pid[k["partida_id"]]["mandante"], pid[k["partida_id"]]["visitante"])]
    print("cartão de clube fora do jogo:", len(kk))
# 4. refazer tabela
for t in refazer:
    tab = defaultdict(lambda: [0] * 7)
    for p in P:
        if p["temporada"] != t or p["fase"] not in ("Liga", "") : continue
        try: gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        except ValueError: continue
        for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
            r = tab[c]; r[0] += 1; r[4] += a; r[5] += b
            if a > b: r[1] += 1
            elif a == b: r[2] += 1
            else: r[3] += 1
    dif = []
    for c in C:
        if c["temporada"] != t: continue
        r = tab.get(c["clube"], [0] * 7)
        pub = [int(c[x] or 0) for x in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
        if r[:6] != pub: dif.append((c["clube"], r[:6], pub))
    print(f"tabela refeita {t}: {len(tab)} clubes, diferenças com a classificação: {len(dif)}")
    for d in dif: print("    ", d)
