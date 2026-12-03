"""Classificação final do pacote x ordem da tabela publicada (tabelas_publicadas.csv) nas edições de tabela única.
Mostra os clubes que mudaram de posição (o podio() do importar põe o vice da LISTA de campeões em 2º).
Uso: python -I revisao/AFA/ordem_x_tabela.py"""
import csv, os, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def ler(slug, arq):
    return list(csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq), encoding="utf-8")))


for slug in ["egy-1", "mar-1", "alg-1", "tun-1"]:
    tp = defaultdict(lambda: defaultdict(list))
    for r in ler(slug, "tabelas_publicadas.csv"):
        tp[r["temporada"]][(r["fase"], r["grupo"])].append(r)
    cf = defaultdict(list)
    for r in ler(slug, "classificacao_final.csv"):
        cf[r["temporada"]].append(r)
    eds = {e["temporada"]: e for e in ler(slug, "edicoes.csv")}
    for t, tabs in tp.items():
        nossa = sorted(cf.get(t, []), key=lambda r: int(r["posicao"] or 99))
        n = len(nossa)
        # a tabela publicada com o mesmo número de clubes (a "final")
        cands = [v for v in tabs.values() if len(v) == n]
        if not cands:
            continue
        tab = sorted(cands[-1], key=lambda r: int(r["posicao"] or 99))
        ordem_tab = [r["clube"] for r in tab]
        ordem_nossa = [r["clube"] for r in nossa]
        if ordem_tab != ordem_nossa and set(ordem_tab) == set(ordem_nossa):
            mov = [(c, ordem_tab.index(c) + 1, ordem_nossa.index(c) + 1) for c in ordem_tab if ordem_tab.index(c) != ordem_nossa.index(c)]
            pts = {r["clube"]: r["pontos"] for r in tab}
            print(f"{slug} {t}: vice {eds[t]['vice']!r}; tabela publicada 2º {ordem_tab[1]!r} ({pts[ordem_tab[1]]} p) ; "
                  + "; ".join(f"{c} {a}º->{b}º ({pts[c]}p)" for c, a, b in mov))
