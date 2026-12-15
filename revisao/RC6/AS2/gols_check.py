"""RC6 (AS2): gols.csv 10/12 (773deb0b) -> atual: autores por temporada e por jogo (casado por temporada+clubes+data
sem o ano), e gols do jogo que não existe ou passam do placar. Só leitura. Uso: python -I revisao/RC6/AS2/gols_check.py"""
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from regressao import ler  # noqa: E402
sys.stdout.reconfigure(encoding="utf-8")
for slug in ["ksa-1", "uae-1", "irn-1"]:
    res = {}
    for nome, rev in [("1012", "773deb0b"), ("atual", None)]:
        par = {p["id"]: p for p in ler(slug, "partidas", rev)}
        gols = ler(slug, "gols", rev)
        por_t = collections.Counter(); por_j = collections.Counter(); orfaos = 0
        for g in gols:
            p = par.get(g["partida_id"])
            if not p:
                orfaos += 1; continue
            por_t[p["temporada"]] += 1
            por_j[(p["temporada"], p["mandante"], p["visitante"], p["fase"], p["rodada"])] += 1
        demais = 0
        for p in par.values():
            k = (p["temporada"], p["mandante"], p["visitante"], p["fase"], p["rodada"])
            try:
                if por_j[k] > int(p["gols_mandante"]) + int(p["gols_visitante"]):
                    demais += 1
            except ValueError:
                pass
        res[nome] = (por_t, por_j, orfaos, demais, len(gols))
    a, b = res["1012"], res["atual"]
    print(f"{slug}: gols {a[4]} -> {b[4]}; órfãos {a[2]} -> {b[2]}; jogos com mais autores que gols {a[3]} -> {b[3]}")
    for t in sorted(set(a[0]) | set(b[0])):
        if a[0][t] != b[0][t]:
            print(f"   {t}: autores {a[0][t]} -> {b[0][t]}")
    dj = [(k, a[1][k], b[1][k]) for k in set(a[1]) | set(b[1]) if a[1][k] != b[1][k]]
    print(f"   jogos com nº de autores diferente: {len(dj)}", sorted(dj)[:10])
