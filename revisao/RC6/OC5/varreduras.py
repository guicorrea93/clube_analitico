# RC6/OC5: varreduras simples no pacote atual das 9 copas e comparação com o de 80eeaa61 (o que é novo).
import csv, io, subprocess, sys, re
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
SLUGS = ["cok-copa", "tah-copa", "ncl-copa", "tga-copa", "sam-copa", "asa-copa", "tuv-copa", "fij-copa", "sol-copa"]


def ler(slug, a, base=None):
    if base:
        t = subprocess.run(["git", "show", f"{base}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True).stdout.decode("utf-8")
        return list(csv.DictReader(io.StringIO(t)))
    with open(f"data/coleta/{slug}/pacote/{a}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def achados(slug, base=None):
    pa = ler(slug, "partidas", base)
    ed = {e["temporada"]: e for e in ler(slug, "edicoes", base)}
    cl = ler(slug, "clubes", base)
    out = set()
    rep = Counter()
    dia = defaultdict(list)
    for p in pa:
        m, v, d, t = p["mandante"], p["visitante"], p["data"], p["temporada"]
        if m == v:
            out.add(f"clube contra ele mesmo: {t} {d} {m}")
        if d:
            rep[(d, frozenset([m, v]))] += 1
            dia[(d, m)].append(p["id"]); dia[(d, v)].append(p["id"])
            if d.startswith("0000"):
                out.add(f"ano 0000: {p['id']}")
            e = ed.get(t)
            if e:
                a0, a1 = int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"])
                y = int(d[:4])
                if y < a0 or y > a1 + (1 if a1 == a0 else 0):
                    out.add(f"data fora da temporada: {t} {d} {m} x {v}")
        for n in (m, v):
            if re.fullmatch(r"[\d\s]+", n) or "�" in n or "Ã" in n:
                out.add(f"nome estranho: {n!r}")
        for c in ("observacao", "gols_texto"):
            if "�" in p[c] or "Ã©" in p[c]:
                out.add(f"caractere quebrado em {c}: {p['id']}")
    for k, n in rep.items():
        if n > 1:
            out.add(f"jogo repetido: {k[0]} {sorted(k[1])} x{n}")
    for k, ids in dia.items():
        if len(set(ids)) > 1:
            out.add(f"clube com 2 jogos no dia: {k[0]} {k[1]} ({len(set(ids))})")
    for e in ed.values():
        if e["vice"] and not e["campeao"]:
            out.add(f"vice sem campeão: {e['temporada']}")
    for c in cl:
        if re.fullmatch(r"[\d\s]+", c["clube"]) or "�" in c["clube"]:
            out.add(f"clube estranho: {c['clube']!r}")
    return out


for slug in SLUGS:
    a = achados(slug, "80eeaa61")
    b = achados(slug)
    print(f"[{slug}] varredura: {len(b)} (antes {len(a)}); novos: {len(b - a)}; sumiram: {len(a - b)}")
    for x in sorted(b - a):
        print("   NOVO", x)
    for x in sorted(a - b):
        print("   SAIU", x)
    for x in sorted(b & a):
        print("   já havia", x)
