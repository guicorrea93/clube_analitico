"""RC6 / CC4: diferenças campo a campo entre o pacote de 773deb0b e o atual (partidas, classificação, edições,
artilheiros, fases), nas 8 ligas do grupo. Só leitura.
Uso: python -I revisao/RC6/CC4/diff_detalhe.py [slug ...]  -> revisao/RC6/CC4/diff_detalhe_saida.txt
Partidas: casadas pelo id do pacote só para achar a diferença; a saída identifica o jogo por temporada + data + clubes."""
import csv
import io
import os
import subprocess
import sys
from collections import Counter

REF = "773deb0b"
COMPS = sys.argv[1:] or ["mex-1", "usa-1", "can-1", "cuw-1", "crc-1", "hon-1", "gua-1", "slv-1"]
SAIDA = os.path.join("revisao", "RC6", "CC4", "diff_detalhe_saida.txt")


def ler(slug, arq, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
        if r.returncode:
            return []
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    p = f"data/coleta/{slug}/pacote/{arq}.csv"
    if not os.path.exists(p):
        return []
    return list(csv.DictReader(open(p, encoding="utf-8", newline="")))


def jogo(p):
    return f"{p['temporada']} {p['fase']} {p['data'] or '(sem data)'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}"


out = []
for slug in COMPS:
    out.append(f"===== {slug}")
    a = {p["id"]: p for p in ler(slug, "partidas")}
    r = {p["id"]: p for p in ler(slug, "partidas", REF)}
    tipos = Counter()
    for i in sorted(set(a) | set(r)):
        x, y = r.get(i), a.get(i)
        if x is None:
            out.append(f"  partida NOVA: {jogo(y)}"); tipos["nova"] += 1; continue
        if y is None:
            out.append(f"  partida SUMIU: {jogo(x)}"); tipos["sumiu"] += 1; continue
        campos = [k for k in ("temporada", "fase", "grupo", "rodada", "data", "mandante", "visitante", "gols_mandante",
                              "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio",
                              "cidade", "publico", "observacao") if x.get(k) != y.get(k)]
        if campos:
            tipos["|".join(campos)] += 1
            out.append(f"  partida MUDOU [{','.join(campos)}]: {jogo(x)}  ->  "
                       + "; ".join(f"{k}: {x.get(k)!r} -> {y.get(k)!r}" for k in campos))
    out.append(f"  resumo partidas: {dict(tipos)}")
    # gols
    ga, gr = ler(slug, "gols"), ler(slug, "gols", REF)
    ca = Counter(tuple(g.values()) for g in ga)
    cr = Counter(tuple(g.values()) for g in gr)
    out.append(f"  gols: {len(gr)} -> {len(ga)}; linhas novas {sum((ca - cr).values())}, saíram {sum((cr - ca).values())}")
    for k in list((cr - ca))[:40]:
        out.append(f"    gol saiu: {k}")
    for k in list((ca - cr))[:40]:
        out.append(f"    gol entrou: {k}")
    # classificação
    ka = {(c["temporada"], c["clube"]): c for c in ler(slug, "classificacao_final")}
    kr = {(c["temporada"], c["clube"]): c for c in ler(slug, "classificacao_final", REF)}
    n = Counter()
    for k in sorted(set(ka) | set(kr)):
        x, y = kr.get(k), ka.get(k)
        if x is None:
            out.append(f"  classif NOVA: {k} {dict(y)}"); continue
        if y is None:
            out.append(f"  classif SUMIU: {k} {dict(x)}"); continue
        campos = [c for c in x if c != "fonte" and x.get(c) != y.get(c)]
        if campos:
            n["|".join(campos)] += 1
            out.append(f"  classif MUDOU {k[0]} {k[1]}: " + "; ".join(f"{c}: {x.get(c)!r} -> {y.get(c)!r}" for c in campos))
    out.append(f"  resumo classificação: {dict(n)}")
    for arq, chave in (("edicoes", ("temporada",)), ("artilheiros", ("temporada", "jogador")), ("fases", ("temporada", "ordem")),
                       ("tabelas_publicadas", None), ("clubes", ("clube",))):
        A, R = ler(slug, arq), ler(slug, arq, REF)
        if chave is None:
            sa, sr = Counter(tuple(x.values()) for x in A), Counter(tuple(x.values()) for x in R)
            out.append(f"  {arq}: {len(R)} -> {len(A)}; novas {sum((sa - sr).values())}, saíram {sum((sr - sa).values())}")
            for k in list(sr - sa)[:20]:
                out.append(f"    saiu: {k}")
            for k in list(sa - sr)[:20]:
                out.append(f"    entrou: {k}")
            continue
        da = {tuple(x[c] for c in chave): x for x in A}
        dr = {tuple(x[c] for c in chave): x for x in R}
        for k in sorted(set(da) | set(dr)):
            x, y = dr.get(k), da.get(k)
            if x is None:
                out.append(f"  {arq} NOVA: {dict(y)}")
            elif y is None:
                out.append(f"  {arq} SUMIU: {dict(x)}")
            else:
                campos = [c for c in x if x.get(c) != y.get(c)]
                if campos:
                    out.append(f"  {arq} MUDOU {k}: " + "; ".join(f"{c}: {x.get(c)!r} -> {y.get(c)!r}" for c in campos))
open(SAIDA, "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(out), "linhas em", SAIDA)
