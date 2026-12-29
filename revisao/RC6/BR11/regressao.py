"""Regressão BR11: pacote do commit atual de cada liga x dfd9b513 (o que está no site)."""
import csv, io, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
LIGAS = ("bra-sc-1 bra-sp-1 bra-pa-1 bra-al-1 bra-am-1 bra-ba-1 bra-go-1 bra-mg-1 bra-pe-1 bra-pr-1 bra-rs-1 bra-rj-1 "
         "bra-ce-1 bra-mt-1 bra-sp-2 bra-serie-c bra-serie-d bra-copa-do-brasil").split()
BASE = "dfd9b513"
def show(c, slug, arq):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def chave(p):
    return (p["temporada"], p["data"], p["mandante"], p["visitante"])
for slug in LIGAS:
    atual = subprocess.run(["git", "log", "-1", "--format=%h", "origin/main", "--", f"data/coleta/{slug}/pacote"],
                           capture_output=True, text=True).stdout.strip()
    print(f"\n######## {slug} (atual {atual} x {BASE})")
    for arq in ("edicoes.csv", "classificacao_final.csv", "partidas.csv", "clubes.csv", "gols.csv", "fases.csv",
                "tabelas_publicadas.csv", "artilheiros.csv"):
        a, b = show(BASE, slug, arq), show(atual, slug, arq)
        if a == b: continue
        print(f"  [{arq}] {len(a)} -> {len(b)} linhas")
        if arq == "edicoes.csv":
            ea = {r["temporada"]: r for r in a}; eb = {r["temporada"]: r for r in b}
            for t in sorted(set(ea) | set(eb)):
                ra, rb = ea.get(t), eb.get(t)
                if not ra or not rb: print(f"    edição {t}: {'entrou' if rb else 'saiu'}"); continue
                for k in rb:
                    if ra.get(k) != rb.get(k):
                        print(f"    {t} {k}: {ra.get(k)!r} -> {rb.get(k)!r}"[:300])
        elif arq == "classificacao_final.csv":
            ca = defaultdict(dict); cb = defaultdict(dict)
            for r in a: ca[r["temporada"]][r["clube"]] = r
            for r in b: cb[r["temporada"]][r["clube"]] = r
            for t in sorted(set(ca) | set(cb)):
                xa, xb = ca.get(t, {}), cb.get(t, {})
                if set(xa) != set(xb): print(f"    {t} clubes: saíram {sorted(set(xa)-set(xb))} entraram {sorted(set(xb)-set(xa))}")
                pa = {c: r["posicao"] for c, r in xa.items()}; pb = {c: r["posicao"] for c, r in xb.items()}
                sa = {c: r["situacao"] for c, r in xa.items()}; sb = {c: r["situacao"] for c, r in xb.items()}
                mud = [c for c in xb if c in xa and (pa[c] != pb[c] or sa[c] != sb[c] or
                       any(xa[c][k] != xb[c][k] for k in ("jogos", "pontos", "ajuste_pontos", "gols_pro", "gols_contra")))]
                if mud:
                    print(f"    {t}: " + "; ".join(f"{c} pos {pa[c]}->{pb[c]} sit {sa[c]!r}->{sb[c]!r} pts {xa[c]['pontos']}->{xb[c]['pontos']} j {xa[c]['jogos']}->{xb[c]['jogos']}" for c in mud)[:600])
        elif arq == "partidas.csv":
            ia = {r["id"]: r for r in a}; ib = {r["id"]: r for r in b}
            ka = Counter(chave(r) for r in a); kb = Counter(chave(r) for r in b)
            sai = [k for k in ka if k not in kb]; ent = [k for k in kb if k not in ka]
            for k in sai: print(f"    jogo SAIU/mudou: {k}")
            for k in ent: print(f"    jogo ENTROU/mudou: {k}")
            outros = 0
            for i in sorted(set(ia) & set(ib)):
                ra, rb = ia[i], ib[i]
                dif = [k for k in rb if ra.get(k) != rb.get(k)]
                if dif:
                    if set(dif) <= {"observacao", "fonte", "gols_texto", "fonte_id", "hora", "estadio", "cidade", "publico"}:
                        outros += 1; continue
                    print(f"    {i}: " + "; ".join(f"{k} {ra.get(k)!r}->{rb.get(k)!r}" for k in dif)[:300])
            if outros: print(f"    (+{outros} jogos só com observação/fonte/hora/estádio/público)")
            for i in set(ia) - set(ib): print(f"    id sumiu {i}")
            for i in set(ib) - set(ia): print(f"    id novo {i}")
            # clube com 2 jogos no mesmo dia: novos
            def dobra(rs):
                c = Counter()
                for r in rs:
                    if r["data"]:
                        c[(r["data"], r["mandante"])] += 1; c[(r["data"], r["visitante"])] += 1
                return {k for k, v in c.items() if v > 1}
            nov = dobra(b) - dobra(a)
            if nov: print(f"    NOVOS clube 2 jogos no dia: {sorted(nov)[:10]}")
            va = sum(1 for r in a if not r["data"]); vb = sum(1 for r in b if not r["data"])
            if va != vb: print(f"    datas vazias {va} -> {vb}")
        else:
            sa_ = Counter(tuple(r.values()) for r in a); sb_ = Counter(tuple(r.values()) for r in b)
            print(f"    linhas que saíram {sum((sa_-sb_).values())}, entraram {sum((sb_-sa_).values())}")
            for x in list((sa_-sb_))[:4]: print(f"      - {x}"[:220])
            for x in list((sb_-sa_))[:4]: print(f"      + {x}"[:220])
