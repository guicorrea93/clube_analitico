"""BR36 (02/01/2027, 2ª): campeões, vices, 3º, rebaixados e ordem do dfaa0825b contra o site (518a58421 para as 28
recarregadas pelo 19c20a345; f0a64d701 para bra-serie-c e bra-pi-1; 6121ddd97 para bra-se-1) e contra o 518a58421
(o que a revisão viu). Saída: regressao.txt."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
SL = [f"bra-{u}-1" for u in UFS] + ["bra-sp-2", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]
SITE = {s: "518a58421" for s in SL}
SITE["bra-serie-c"] = SITE["bra-pi-1"] = "f0a64d701"; SITE["bra-se-1"] = "6121ddd97"
NOVO, ANT = "dfaa0825b", "518a58421"
_cache = {}
def show(rev, c):
    k = (rev, c)
    if k not in _cache:
        r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
        _cache[k] = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
    return _cache[k]
def cf(rev, s):
    d = defaultdict(list)
    for l in show(rev, f"data/coleta/{s}/pacote/classificacao_final.csv"): d[l["temporada"]].append(l)
    for k in d: d[k].sort(key=lambda l: int(l["posicao"]))
    return d
def ed(rev, s):
    return {l["temporada"]: l for l in show(rev, f"data/coleta/{s}/pacote/edicoes.csv")}
def r(l):
    return "-" if not l else f"{l['posicao']}º {l['clube']} ({l['jogos']} J {l['pontos']} p)"
out = open("revisao/RC6/BR36/regressao.txt", "w", encoding="utf-8")
tot = defaultdict(int)
bases = lambda s: [("SITE", SITE[s])] + ([("518", ANT)] if SITE[s] != ANT else [])
for s in SL:
    for nome, base in bases(s):
        b, n, eb, en = cf(base, s), cf(NOVO, s), ed(base, s), ed(NOVO, s)
        for t in sorted(set(en) | set(eb)):
            e1, e2 = eb.get(t, {}), en.get(t, {})
            for c in ("campeao", "vice", "co_campeao"):
                if e1.get(c, "") != e2.get(c, ""):
                    tot[(nome, c)] += 1
                    out.write(f"[{nome} {base}] {s} {t} {c.upper()}: {e1.get(c)!r} -> {e2.get(c)!r}\n")
            bl, nl = b.get(t, []), n.get(t, [])
            if len(nl) != len(bl):
                tot[(nome, "nclubes")] += 1
                out.write(f"[{nome}] {s} {t} nº clubes {len(bl)} -> {len(nl)}\n")
            if len(nl) >= 3 and len(bl) >= 3 and nl[2]["clube"] != bl[2]["clube"]:
                tot[(nome, "3")] += 1
                o, x = bl[2], nl[2]
                no = next((l for l in nl if l["clube"] == o["clube"]), None)
                out.write(f"[{nome} {base}] {s} {t} 3º: {o['clube']} -> {x['clube']} | fonte: {x['fonte'][:70]}\n")
                out.write(f"     agora {r(x)}; {r(no)} | antes {r(o)}\n")
            rb = {l["clube"] for l in bl if l["situacao"] == "rebaixado"}
            rn = {l["clube"] for l in nl if l["situacao"] == "rebaixado"}
            if rb != rn:
                tot[(nome, "reb")] += 1
                out.write(f"[{nome} {base}] {s} {t} REBAIXADOS: saem {sorted(rb - rn)} entram {sorted(rn - rb)} | agora {sorted(rn)}\n")
            pb = [l["clube"] for l in bl]; pn = [l["clube"] for l in nl]
            if pb != pn:
                tot[(nome, "ordem")] += 1
                out.write(f"[{nome}] {s} {t} ORDEM mudou: " + "; ".join(f"{i+1} {a}->{c}" for i, (a, c) in enumerate(zip(pb, pn)) if a != c)[:500] + "\n")
            # pontos/jogos por clube
            db = {l["clube"]: (l["jogos"], l["pontos"]) for l in bl}
            dn = {l["clube"]: (l["jogos"], l["pontos"]) for l in nl}
            ch = [f"{c} {db[c][0]}J{db[c][1]}p->{dn[c][0]}J{dn[c][1]}p" for c in dn if c in db and db[c] != dn[c]]
            if ch:
                tot[(nome, "jp")] += 1
                out.write(f"[{nome}] {s} {t} J/PTS: " + "; ".join(ch)[:500] + "\n")
print(dict(tot))
out.write(f"TOTAIS: {dict(tot)}\n")
out.close()
