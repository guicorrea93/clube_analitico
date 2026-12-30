"""BR27 (30/12, 2ª): campeões, vices, 3º e rebaixados do 8e11eb4a8 contra o site (f0a64d701 para as 22 recarregadas em 30/12;
6121ddd97 para am ba ma mg pa rs sc se; dfd9b513 para rn) e contra o f0a64d701 (o que a revisão viu em 30/12).
Saída: regressao.txt (cada mudança, com a fonte da linha e as posições nas tabelas publicadas)."""
import csv, io, subprocess, sys
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
SITE = {u: "f0a64d701" for u in UFS}
for u in "am ba ma mg pa rs sc se".split(): SITE[u] = "6121ddd97"
SITE["rn"] = "dfd9b513"
NOVO, F0 = "8e11eb4a8", "f0a64d701"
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
    return "-" if not l else f"{l['posicao']}º {l['clube']} ({l['jogos']} J {l['pontos']} p {l['vitorias']} V aj {l['ajuste_pontos']})"
out = open("revisao/RC6/BR27/regressao.txt", "w", encoding="utf-8")
tot = defaultdict(int)
for uf in UFS:
    s = f"bra-{uf}-1"
    for nome, base in (("SITE", SITE[uf]), ("F0", F0)):
        if nome == "F0" and SITE[uf] == F0: continue
        b, n, eb, en = cf(base, s), cf(NOVO, s), ed(base, s), ed(NOVO, s)
        tp = defaultdict(lambda: defaultdict(dict))
        for l in show(NOVO, f"data/coleta/{s}/pacote/tabelas_publicadas.csv"):
            tp[l["temporada"]][(l["fase"], l["grupo"])][l["clube"]] = l["posicao"]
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
                out.write(f"[{nome} {base}] {s} {t} 3º: {o['clube']} -> {x['clube']} | fonte: {x['fonte'][:60]}\n")
                out.write(f"     agora {r(x)}; {r(no)} | antes {r(o)}\n")
                for k, v in tp[t].items():
                    if x["clube"] in v or o["clube"] in v:
                        out.write(f"     tabela '{k[0]}'{'/' + k[1] if k[1] else ''} ({len(v)}): {x['clube']} {v.get(x['clube'], '-')}, {o['clube']} {v.get(o['clube'], '-')}\n")
            rb = {l["clube"] for l in bl if l["situacao"] == "rebaixado"}
            rn = {l["clube"] for l in nl if l["situacao"] == "rebaixado"}
            if rb != rn:
                tot[(nome, "reb")] += 1
                out.write(f"[{nome} {base}] {s} {t} REBAIXADOS: saem {sorted(rb - rn)} entram {sorted(rn - rb)} | agora {sorted(rn)}\n")
            pb = [l["clube"] for l in bl]; pn = [l["clube"] for l in nl]
            if pb != pn and len(pb) == len(pn):
                tot[(nome, "ordem")] += 1
print(dict(tot))
out.write(f"TOTAIS: {dict(tot)}\n")
out.close()
