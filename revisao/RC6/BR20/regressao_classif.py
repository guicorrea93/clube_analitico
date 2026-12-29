"""BR20 (29/12): classificação final dos 27 estaduais, base no site (6121ddd97; RN e RO também dfd9b513) x fa589a5a9.
Só leitura (git show). Saída: regressao_classif.txt."""
import csv, io, subprocess, sys
from collections import defaultdict

NOVO = "fa589a5a9"
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()


def show(rev, caminho):
    r = subprocess.run(["git", "show", f"{rev}:{caminho}"], capture_output=True)
    if r.returncode:
        return None
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def por_ed(linhas):
    d = defaultdict(list)
    for l in linhas or []:
        d[l["temporada"]].append(l)
    for k in d:
        d[k].sort(key=lambda l: int(l["posicao"]))
    return d


def resumo(slug, base_rev, out):
    a = por_ed(show(base_rev, f"data/coleta/{slug}/pacote/classificacao_final.csv"))
    b = por_ed(show(NOVO, f"data/coleta/{slug}/pacote/classificacao_final.csv"))
    ea = {e["temporada"]: e for e in show(base_rev, f"data/coleta/{slug}/pacote/edicoes.csv") or []}
    eb = {e["temporada"]: e for e in show(NOVO, f"data/coleta/{slug}/pacote/edicoes.csv") or []}
    mud = 0
    tot = 0
    probs = []
    for t in sorted(set(a) | set(b)):
        la, lb = a.get(t, []), b.get(t, [])
        tot += 1
        oa = [l["clube"] for l in la]
        ob = [l["clube"] for l in lb]
        if oa != ob:
            mud += 1
        sa = {l["clube"]: l["situacao"] for l in la}
        sb = {l["clube"]: l["situacao"] for l in lb}
        for sit in ("campeao", "vice"):
            xa = [c for c, s in sa.items() if s == sit]
            xb = [c for c, s in sb.items() if s == sit]
            if xa != xb:
                probs.append(f"  {t} {sit}: {xa} -> {xb}")
        ra = {c for c, s in sa.items() if "rebaix" in s}
        rb = {c for c, s in sb.items() if "rebaix" in s}
        if ra != rb:
            probs.append(f"  {t} rebaixados: -{sorted(ra - rb)} +{sorted(rb - ra)}")
        if oa[2:3] != ob[2:3]:
            probs.append(f"  {t} 3º: {oa[2:3]} -> {ob[2:3]}" + (f" (fonte {lb[2]['fonte'][:12]})" if len(lb) > 2 else ""))
        if set(oa) != set(ob):
            probs.append(f"  {t} clubes: -{sorted(set(oa) - set(ob))} +{sorted(set(ob) - set(oa))}")
        # números de cada clube iguais?
        na = {l["clube"]: tuple(l[k] for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")) for l in la}
        nb = {l["clube"]: tuple(l[k] for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")) for l in lb}
        dif = [c for c in na if c in nb and na[c] != nb[c]]
        if dif:
            probs.append(f"  {t} números mudaram: {dif[:4]}{'...' if len(dif) > 4 else ''}")
        for k in ("campeao", "vice"):
            if (ea.get(t) or {}).get(k) != (eb.get(t) or {}).get(k):
                probs.append(f"  {t} edicoes.{k}: {(ea.get(t) or {}).get(k)} -> {(eb.get(t) or {}).get(k)}")
        # vice calculado (situacao vice) x 2º da tabela
        if len(lb) > 1 and any(l["situacao"] == "vice" for l in lb) and lb[1]["situacao"] != "vice":
            probs.append(f"  {t} vice fora do 2º lugar")
    out.write(f"{slug} (base {base_rev}): {tot} edições, ordem mudou em {mud}\n")
    for p in probs:
        out.write(p + "\n")


BASE = sys.argv[1] if len(sys.argv) > 1 else "6121ddd97"
saida = "revisao/RC6/BR20/regressao_classif.txt" if BASE == "6121ddd97" else f"revisao/RC6/BR20/regressao_classif_{BASE}.txt"
with open(saida, "w", encoding="utf-8") as out:
    for uf in UFS:
        slug = f"bra-{uf}-1"
        resumo(slug, BASE, out)
        if uf in ("rn", "ro") and BASE == "6121ddd97":
            resumo(slug, "dfd9b513", out)
