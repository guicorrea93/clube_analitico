# Regressão dos jogos por conteúdo (não por id): base 06582ab0 x atual. Uso: python -I regressao_jogos.py <SCRATCH/RC6/SA8> <slug>
import csv, sys, os
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
R, s = sys.argv[1], sys.argv[2]
def ler(t):
    return list(csv.DictReader(open(os.path.join(R, t, s, "partidas.csv"), encoding="utf-8")))
pb, pa = ler("base"), ler("atual")
def fmt(p): return f"{p['id']} [{p['data']}] {p['fase']} | {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} {p['resultado_especial']} ({p['fonte_id']})"
livres = list(range(len(pa)))
usado = [False] * len(pa)
idx = defaultdict(list)
for j, p in enumerate(pa):
    idx[(p["temporada"], p["mandante"], p["visitante"])].append(j)
idx2 = defaultdict(list)
for j, p in enumerate(pa):
    idx2[(p["temporada"], frozenset((p["mandante"], p["visitante"])))].append(j)
par = {}
# passo 1: mesmo mando, mesmo placar, mesma data
for passo in range(4):
    for i, b in enumerate(pb):
        if i in par: continue
        cands = idx[(b["temporada"], b["mandante"], b["visitante"])] if passo < 3 else idx2[(b["temporada"], frozenset((b["mandante"], b["visitante"])))]
        for j in cands:
            a = pa[j]
            if usado[j]: continue
            mesmo_placar = (a["gols_mandante"], a["gols_visitante"]) == (b["gols_mandante"], b["gols_visitante"])
            if passo == 0 and not (mesmo_placar and a["data"] == b["data"]): continue
            if passo == 1 and not (a["fonte_id"] == b["fonte_id"]): continue
            if passo == 2 and not mesmo_placar: continue
            par[i] = j; usado[j] = True; break
sumiu = [b for i, b in enumerate(pb) if i not in par]
novos = [a for j, a in enumerate(pa) if not usado[j]]
print(f"{s}: base {len(pb)} atual {len(pa)} pareados {len(par)} sumiram {len(sumiu)} novos {len(novos)}")
for b in sumiu: print("  SUMIU", fmt(b))
for a in novos: print("  NOVO ", fmt(a))
c = Counter()
for i, j in par.items():
    b, a = pb[i], pa[j]
    if b["data"] and not a["data"]:
        c["perdeu_data"] += 1; print("  PERDEU_DATA", fmt(b), "| obs:", a["observacao"][:110])
    elif a["data"] and not b["data"]:
        c["ganhou_data"] += 1; print("  GANHOU_DATA", fmt(a))
    elif a["data"] != b["data"]:
        c["data"] += 1; print("  DATA", b["data"], "->", fmt(a))
    if (b["mandante"], b["visitante"]) != (a["mandante"], a["visitante"]):
        c["mando"] += 1; print("  MANDO", fmt(b), "=>", fmt(a))
    if (b["gols_mandante"], b["gols_visitante"], b["resultado_especial"]) != (a["gols_mandante"], a["gols_visitante"], a["resultado_especial"]) and (b["mandante"], b["visitante"]) == (a["mandante"], a["visitante"]):
        c["placar"] += 1; print("  PLACAR", fmt(b), "=>", fmt(a))
    if b["fase"] != a["fase"]: c["fase"] += 1
    if b["id"] != a["id"]: c["id_mudou"] += 1
print("resumo", dict(c))
# ids que passaram a apontar outro jogo
ib = {p["id"]: p for p in pb}
mud = [a["id"] for a in pa if a["id"] in ib and frozenset((ib[a["id"]]["mandante"], ib[a["id"]]["visitante"])) != frozenset((a["mandante"], a["visitante"]))]
print("partida_id que mudaram de jogo:", len(mud), "por temporada:", dict(Counter(x[:4] for x in mud)))
