"""Conferência da classificação da bol-2 no pacote: para cada clube, a campanha recalculada (jogos das fases que não são
"Desempate..." + tabelas publicadas das fases sem jogos) contra a classificacao_final.csv; mostra também se a diferença é
explicada pelos jogos dos desempates (RC5-137) ou por uma fase contada duas vezes (jogos de uma fase + tabela de outra
fase com o mesmo conteúdo). Uso (na raiz): python -I revisao/BOL2/checar.py"""
import csv, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/bol-2/pacote/"
L = lambda f: list(csv.DictReader(open(P + f, encoding="utf-8")))
ed = {r["temporada"]: r for r in L("edicoes.csv")}
jogos = defaultdict(list)
for r in L("partidas.csv"): jogos[r["temporada"]].append(r)
tab = defaultdict(list)
for r in L("tabelas_publicadas.csv"): tab[r["temporada"]].append(r)
cf = defaultdict(list)
for r in L("classificacao_final.csv"): cf[r["temporada"]].append(r)

def soma(js):
    s = defaultdict(lambda: [0] * 6)
    for j in js:
        if j["gols_mandante"] == "": continue
        m, v, gm, gv = j["mandante"], j["visitante"], int(j["gols_mandante"]), int(j["gols_visitante"])
        for a, ga, gb in ((m, gm, gv), (v, gv, gm)):
            x = s[a]; x[0] += 1; x[1] += ga > gb; x[2] += ga == gb; x[3] += ga < gb; x[4] += ga; x[5] += gb
    return s

for t in ed:
    js = jogos[t]
    if not js: continue
    fases_jogos = {j["fase"] for j in js}
    normal = [j for j in js if not j["fase"].startswith("Desempate")]
    desemp = [j for j in js if j["fase"].startswith("Desempate")]
    s = soma(normal); sd = soma(desemp)
    fases_tab = defaultdict(list)
    for r in tab[t]: fases_tab[r["fase"]].append(r)
    so_tab = [f for f in fases_tab if f not in fases_jogos]
    for f in so_tab:
        for r in fases_tab[f]:
            x = s[r["clube"]]
            for i, k in enumerate(("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")):
                x[i] += int(r[k] or 0)
    for r in cf[t]:
        c = r["clube"]
        got = [int(r[k] or 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
        esp = s.get(c, [0] * 6)
        if got != esp:
            com_d = [a + b for a, b in zip(esp, sd.get(c, [0] * 6))]
            motivo = "soma os desempates" if got == com_d else "outro"
            print(f"{t}\t{r['posicao']}\t{c}\tpacote {got}\trecalculado {esp}\t{motivo}\tfases só com tabela: {so_tab}")
