# RC6 / OC11: o que a parte 2 (16520fc98) mudou nas partidas (16520fc98^ -> 16520fc98) e o que mudou desde a base do site
# (base -> 16520fc98), por liga. Jogo pelo conteúdo (temporada, mandante, visitante, placar, fase), não pelo id.
# Só leitura. python -I revisao/RC6/OC11/oc11_diff.py
import csv, io, subprocess, sys
from collections import Counter, defaultdict
sys.path.insert(0, "revisao/RC6/OC11")
from oc11_datas import BASE, CUR, ANT  # noqa: E402  (main() roda junto; é rápido)

SAIDA = "revisao/RC6/OC11/oc11_diff_saida.txt"


def ler(slug, arq, rev):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig")))) if not r.returncode else []


def chave(p):
    return (p["temporada"], p["fase"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])


def comparar(slug, ra, rb, L, rot):
    A, B = ler(slug, "partidas", ra), ler(slug, "partidas", rb)
    da, db = defaultdict(list), defaultdict(list)
    for p in A: da[chave(p)].append(p)
    for p in B: db[chave(p)].append(p)
    c = Counter(); ex = defaultdict(list)
    for k in da.keys() | db.keys():
        xa, xb = da.get(k, []), db.get(k, [])
        if len(xa) != len(xb):
            c["jogo saiu/entrou"] += 1; ex["jogo saiu/entrou"].append(f"{k}: {len(xa)} -> {len(xb)}"); continue
        # casa por fonte_id quando há repetidos
        xb2 = {p["fonte_id"]: p for p in xb}
        for pa in xa:
            pb = xb2.get(pa["fonte_id"]) or (xb[0] if len(xb) == 1 else None)
            if pb is None:
                c["sem par"] += 1; continue
            if pa["id"] != pb["id"]:
                c["id mudou"] += 1; ex["id mudou"].append(f"{pa['id']} -> {pb['id']} {k[0]} {k[2]} {k[4]}-{k[5]} {k[3]} ({pa['data'] or '-'} -> {pb['data'] or '-'})")
            if pa["data"] and not pb["data"]:
                t = "perdeu a data"
            elif not pa["data"] and pb["data"]:
                t = "ganhou data"
            elif pa["data"] != pb["data"]:
                t = "data mudou"
            elif pa["observacao"] != pb["observacao"]:
                t = "só a nota mudou"
            else:
                t = None
            if t:
                c[t] += 1
                ex[t].append(f"{pb['id']} {k[1][:16]} {k[2]} {k[4]}-{k[5]} {k[3]}: {pa['data'] or '-'} -> {pb['data'] or '-'} | {pb['fonte_id'][:40]} | nota {pa['observacao'][:70]!r} -> {pb['observacao'][:140]!r}")
            outras = [col for col in pa if col not in ("id", "data", "observacao") and pa[col] != pb.get(col)]
            if outras:
                c["outras colunas: " + ",".join(outras)] += 1
                ex["outras colunas: " + ",".join(outras)].append(f"{pb['id']} {k[2]} x {k[3]}: " + "; ".join(f"{col} {pa[col]!r}->{pb[col]!r}" for col in outras)[:250])
    L.append(f"== {slug} [{rot}] jogos {len(A)} -> {len(B)}: " + "; ".join(f"{k} {v}" for k, v in sorted(c.items())))
    for k in sorted(ex):
        L.append(f"  -- {k} ({len(ex[k])})")
        L += ["     " + e for e in sorted(ex[k])[:400]]


def main():
    L = []
    for slug in BASE:
        comparar(slug, ANT, CUR, L, "parte 2")
    L.append("\n\n########## BASE DO SITE -> 16520fc98 ##########")
    for slug in BASE:
        comparar(slug, BASE[slug], CUR, L, f"site {BASE[slug]}")
    open(SAIDA, "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(l for l in L if l.startswith("==") or l.startswith("#")))


if __name__ == "__main__":
    main()
