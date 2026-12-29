"""OC10: regressão do pacote (base = site 6f89ec133; novo = 16520fc98, tah-2 222315857) nas tah-1, tah-2, tah-copa, nzl-1.
Uso: python -I oc10_regressao.py <dir_base> <dir_novo>  (cada um com <slug>/*.csv, tirados por git show)"""
import csv, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
B, N = Path(sys.argv[1]), Path(sys.argv[2])
CAMPOS = ["temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante", "gols_visitante",
          "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade", "publico", "fonte", "fonte_id",
          "gols_texto", "observacao"]


def ler(d, s, f):
    p = d / s / f
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


for s in ["tah-1", "tah-2", "tah-copa", "nzl-1"]:
    print("=" * 20, s)
    for f in ["edicoes.csv", "classificacao_final.csv", "fases.csv", "clubes.csv", "artilheiros.csv", "tabelas_publicadas.csv",
              "cartoes.csv"]:
        a, b = ler(B, s, f), ler(N, s, f)
        print(f, "igual" if a == b else f"MUDOU ({len(a)} -> {len(b)})")
    pa = {p["id"]: p for p in ler(B, s, "partidas.csv")}
    pn = {p["id"]: p for p in ler(N, s, "partidas.csv")}
    print("partidas", len(pa), "->", len(pn), "sumiram", sorted(set(pa) - set(pn))[:10], "novas", sorted(set(pn) - set(pa))[:10])
    mud = Counter()
    trocou_jogo = []
    perdeu_data = []
    mud_lin = defaultdict(list)
    for i in pa:
        if i not in pn:
            continue
        x, y = pa[i], pn[i]
        dif = [c for c in CAMPOS if x.get(c) != y.get(c)]
        for c in dif:
            mud[c] += 1
        if dif:
            mud_lin[tuple(dif)].append(i)
        if {x["mandante"], x["visitante"]} != {y["mandante"], y["visitante"]} or x["temporada"] != y["temporada"]:
            trocou_jogo.append((i, x["mandante"], x["visitante"], y["mandante"], y["visitante"]))
        if x["data"] and not y["data"]:
            perdeu_data.append((i, x["data"], y["observacao"][:80]))
        if (x["gols_mandante"], x["gols_visitante"]) != (y["gols_mandante"], y["gols_visitante"]) and \
                (x["mandante"], x["visitante"]) == (y["mandante"], y["visitante"]):
            print("  PLACAR MUDOU", i, x["mandante"], x["gols_mandante"], x["gols_visitante"], x["visitante"], "->",
                  y["gols_mandante"], y["gols_visitante"])
    print("campos mudados:", dict(mud))
    for k, v in sorted(mud_lin.items(), key=lambda kv: -len(kv[1])):
        print("  ", k, len(v), v[:6])
    print("trocou de jogo (par/temporada):", trocou_jogo)
    print("perdeu data:", len(perdeu_data), perdeu_data[:20])
    # mando trocado (mesmo par invertido)
    inv = [(i, pa[i]["data"], pa[i]["mandante"], pa[i]["visitante"], pn[i]["data"]) for i in pa if i in pn and
           (pa[i]["mandante"], pa[i]["visitante"]) == (pn[i]["visitante"], pn[i]["mandante"])]
    print("mando invertido:", len(inv))
    for z in inv:
        print("   ", z, "| placar novo", pn[z[0]]["gols_mandante"], pn[z[0]]["gols_visitante"], "base", pa[z[0]]["gols_mandante"], pa[z[0]]["gols_visitante"])
    # placar coerente com o mando invertido
    for z in inv:
        x, y = pa[z[0]], pn[z[0]]
        if (x["gols_mandante"], x["gols_visitante"]) != (y["gols_visitante"], y["gols_mandante"]):
            print("   ERRO placar não invertido junto", z)
    # por temporada: jogos, gols placar, datas vazias
    def resumo(p):
        r = defaultdict(lambda: [0, 0, 0])
        for x in p.values():
            r[x["temporada"]][0] += 1
            r[x["temporada"]][1] += int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0)
            r[x["temporada"]][2] += (x["data"] == "")
        return r
    ra, rn = resumo(pa), resumo(pn)
    for t in sorted(set(ra) | set(rn)):
        if ra.get(t) != rn.get(t):
            print("  temporada", t, "jogos/gols/sem-data", ra.get(t), "->", rn.get(t))
    # gols.csv
    ga, gn = ler(B, s, "gols.csv"), ler(N, s, "gols.csv")
    ca, cn = Counter(g["fonte"] for g in ga), Counter(g["fonte"] for g in gn)
    print("gols.csv", len(ga), "->", len(gn), dict(ca), "->", dict(cn))
    print("acrescimo preenchido", sum(1 for g in ga if g["acrescimo"]), "->", sum(1 for g in gn if g["acrescimo"]),
          Counter((pn[g["partida_id"]]["temporada"][:4] if g["partida_id"] in pn else "?") for g in gn if g["acrescimo"] and g["fonte"] == "FTF").most_common(3))
    rs_a = Counter((g["partida_id"], g["clube"], g["jogador"], g["minuto"]) for g in ga if g["fonte"] != "FTF")
    rs_n = Counter((g["partida_id"], g["clube"], g["jogador"], g["minuto"]) for g in gn if g["fonte"] != "FTF")
    print("gols não-FTF iguais?", rs_a == rs_n, "sumiram", len(rs_a - rs_n), "novos", len(rs_n - rs_a))
    if rs_a != rs_n:
        for k in list((rs_a - rs_n).elements())[:15]:
            print("    -", k)
        for k in list((rs_n - rs_a).elements())[:15]:
            print("    +", k)
    # soma dos autores = placar
    gp = defaultdict(Counter)
    for g in gn:
        gp[g["partida_id"]][g["clube"]] += 1
    bad = []
    for i, c in gp.items():
        p = pn.get(i)
        if not p:
            bad.append((i, "partida inexistente"))
            continue
        if sum(c.values()) == int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0):
            if (c[p["mandante"]], c[p["visitante"]]) != (int(p["gols_mandante"]), int(p["gols_visitante"])):
                bad.append((i, p["mandante"], p["visitante"], dict(c), p["gols_mandante"], p["gols_visitante"]))
        else:
            fts = Counter(g["fonte"] for g in gn if g["partida_id"] == i)
            if "FTF" in fts:
                bad.append((i, "FTF parcial", p["mandante"], p["visitante"], dict(c), p["gols_mandante"], p["gols_visitante"]))
    print("jogos com autores que não batem com o placar (FTF parcial ou lado errado):", len(bad), bad[:10])
    # conferencia
    fa, fn = {r["temporada"]: r for r in ler(B, s, "conferencia.csv")}, {r["temporada"]: r for r in ler(N, s, "conferencia.csv")}
    for t in sorted(set(fa) | set(fn)):
        if fa.get(t) != fn.get(t):
            a, b = fa.get(t, {}), fn.get(t, {})
            print("  conferencia", t, {k: (a.get(k), b.get(k)) for k in b if a.get(k) != b.get(k) and k != "observacao"},
                  "obs mudou" if a.get("observacao") != b.get("observacao") else "")
    # varreduras simples
    vs = Counter()
    for p in pn.values():
        if p["mandante"] == p["visitante"]:
            print("   clube x ele mesmo", p["id"])
        if p["data"]:
            vs[(p["data"], frozenset([p["mandante"], p["visitante"]]))] += 1
    print("jogo repetido mesmo dia:", [k for k, v in vs.items() if v > 1][:5])
    dia = Counter()
    for p in pn.values():
        if p["data"]:
            dia[(p["data"], p["mandante"])] += 1
            dia[(p["data"], p["visitante"])] += 1
    print("clube 2 jogos no mesmo dia:", [k for k, v in dia.items() if v > 1][:10])
