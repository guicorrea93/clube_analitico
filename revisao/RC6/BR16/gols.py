"""BR16: gols que entraram (fa589a5a9 x 6121ddd97): por jogo, se a conta bate com o placar, e amostra do texto."""
import csv, io, subprocess, sys, random
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
BASE, ATUAL = "6121ddd97", "fa589a5a9"
LIGAS = sys.argv[1:] or "bra-sp-1 bra-serie-c bra-ce-1 bra-rj-1 bra-sc-1 bra-pa-1 bra-mg-1".split()
def show(c, slug, arq):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
random.seed(16)
for slug in LIGAS:
    P = {r["id"]: r for r in show(ATUAL, slug, "partidas.csv")}
    ga, gb = show(BASE, slug, "gols.csv"), show(ATUAL, slug, "gols.csv")
    ca = Counter(g["partida_id"] for g in ga); cb = Counter(g["partida_id"] for g in gb)
    por = defaultdict(list)
    for g in gb: por[g["partida_id"]].append(g)
    novos = [i for i in cb if cb[i] != ca.get(i, 0)]
    print(f"\n#### {slug}: gols {len(ga)} -> {len(gb)}; jogos com contagem mudada: {len(novos)}")
    ruins = []
    for i in novos:
        p = P[i]; gs = por[i]
        try: gm, gv = int(p["gols_mandante"] or 0), int(p["gols_visitante"] or 0)
        except ValueError: gm = gv = 0
        lm = sum(1 for g in gs if g["clube"] == p["mandante"]); lv = sum(1 for g in gs if g["clube"] == p["visitante"])
        if lm != gm or lv != gv or lm + lv != len(gs): ruins.append((i, p, lm, lv, gs))
    print(f"  conta diferente do placar: {len(ruins)}")
    for i, p, lm, lv, gs in ruins[:15]:
        print(f"   {i} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: lidos {lm}+{lv} de {len(gs)} | {p['gols_texto'][:200]}")
    for i in random.sample(novos, min(6, len(novos))):
        p = P[i]
        print(f"  AMOSTRA {i} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | {p['gols_texto'][:220]}")
        print("     -> " + "; ".join(f"{g['clube']}:{g['jogador']} {g['minuto']}{('+'+g['acrescimo']) if g['acrescimo'] else ''}{(' '+g['tipo']) if g['tipo'] else ''}" for g in por[i])[:400])
    # gols que saíram de jogos que já tinham
    saiu = [i for i in ca if cb.get(i, 0) < ca[i]]
    if saiu: print(f"  jogos que PERDERAM gols: {len(saiu)} ex.: {saiu[:8]}")
