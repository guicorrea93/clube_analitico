# -*- coding: utf-8 -*-
"""RC6/AS12: mesmo jogador com 2+ grafias no mesmo clube e temporada (gols.csv), base x commit (mas-1 RC5-325,
irn-1 RC5-326). Chave: nome sem acento, minúsculo, só letras, palavras em ordem. Também: minuto 0 e lixo no nome.
Uso: python -I -X utf8 revisao/RC6/AS12/grafias.py <slug> <base> <commit>   Só leitura."""
import csv, io, re, subprocess, sys, unicodedata
from collections import Counter, defaultdict

slug, base, com = sys.argv[1:4]


def ler(r, a):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{r}:data/coleta/{slug}/pacote/{a}.csv"],
                                                          capture_output=True).stdout.decode("utf-8-sig"))))


def chave(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return " ".join(sorted(re.sub(r"[^a-z ]", " ", n).split()))


for r in (base, com):
    P = {p["id"]: p["temporada"] for p in ler(r, "partidas")}
    G = ler(r, "gols")
    g = defaultdict(Counter)
    for x in G:
        if x["jogador"]:
            g[(P.get(x["partida_id"], "?"), x["clube"], chave(x["jogador"]))][x["jogador"]] += 1
    duplos = {k: v for k, v in g.items() if len(v) > 1}
    print(f"{slug} {r}: grupos com 2+ grafias {len(duplos)}, gols {sum(sum(v.values()) for v in duplos.values())}")
    for k, v in sorted(duplos.items())[:15]:
        print("    ", k, dict(v))
    # um nome dentro do outro (prenome a mais), mesmo clube e temporada
    por = defaultdict(set)
    for (t, c, _), v in g.items():
        for n in v:
            por[(t, c)].add(n)
    dentro = []
    for (t, c), ns in por.items():
        ks = {n: chave(n).split() for n in ns}
        for a in ns:
            for b in ns:
                if a < b and len(ks[a]) != len(ks[b]):
                    sa, sb = set(ks[a]), set(ks[b])
                    if (sa <= sb or sb <= sa) and min(len(sa), len(sb)) >= 2:
                        dentro.append((t, c, a, b))
    print(f"   um nome dentro do outro (2+ palavras em comum): {len(dentro)}", dentro[:8])
    print("   minuto 0:", sum(1 for x in G if x["minuto"] == "0"),
          "| lixo no nome:", Counter(x["jogador"] for x in G if re.search(r"\[|\(|\xa0|�|S\.n\.|&[a-z]+;", x["jogador"])).most_common(5))
