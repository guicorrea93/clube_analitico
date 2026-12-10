# RC5 / EU2: regressões entre o pacote de 03/12 (fd10782e) e o atual, por edição, + varreduras simples.
# Uso: python -I revisao/RC5/EU2/regressoes.py [slug ...]  (rodar da raiz do projeto)
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, sys, re, collections, datetime

BASE = "fd10782e"
SLUGS = sys.argv[1:] or ["sco-1", "ned-1", "gdr-1", "cze-1", "tch-1", "aut-1", "ger-1", "fra-1", "por-1", "ita-1"]


def ler_old(slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"], capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def ler_new(slug, arq):
    try:
        with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def gi(x):
    try:
        return int(x)
    except Exception:
        return 0


def janela(ed):
    a, b = gi(ed.get("ano_inicio")), gi(ed.get("ano_fim"))
    if not a:
        t = ed["temporada"]
        a = int(t[:4]); b = a + 1 if "/" in t else a
    if b > a:
        return datetime.date(a, 6, 1), datetime.date(b, 8, 31)
    return datetime.date(a, 1, 1), datetime.date(a, 12, 31)


def resumo(slug, ler):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes.csv")}
    cl = ler(slug, "classificacao_final.csv")
    pa = ler(slug, "partidas.csv")
    r = {}
    for t, e in eds.items():
        r[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), terceiro="", jogos=0, gols=0, clubes_cl=0,
                    datas_vazias=0, fora_janela=0, ano0000=0, clubes=set())
    for c in cl:
        t = c["temporada"]
        if t not in r:
            continue
        r[t]["clubes_cl"] += 1
        r[t]["clubes"].add(c["clube"])
        if c["posicao"] == "3" and not r[t]["terceiro"]:
            r[t]["terceiro"] = c["clube"]
    for p in pa:
        t = p["temporada"]
        if t not in r:
            r[t] = dict(campeao="(sem edicao)", vice="", terceiro="", jogos=0, gols=0, clubes_cl=0, datas_vazias=0,
                        fora_janela=0, ano0000=0, clubes=set())
        x = r[t]
        x["jogos"] += 1
        x["gols"] += gi(p["gols_mandante"]) + gi(p["gols_visitante"])
        x["clubes"].add(p["mandante"]); x["clubes"].add(p["visitante"])
        d = p["data"]
        if not d:
            x["datas_vazias"] += 1
        elif d.startswith("0000"):
            x["ano0000"] += 1
        elif t in eds:
            try:
                dd = datetime.date.fromisoformat(d)
                i, f = janela(eds[t])
                if not (i <= dd <= f):
                    x["fora_janela"] += 1
            except ValueError:
                x["fora_janela"] += 1
    return r


def varrer(slug):
    out = []
    eds = {e["temporada"]: e for e in ler_new(slug, "edicoes.csv")}
    pa = ler_new(slug, "partidas.csv")
    vist = collections.Counter(); dia = collections.Counter()
    for p in pa:
        m, v, d = p["mandante"], p["visitante"], p["data"]
        if m == v:
            out.append(f"clube contra ele mesmo: {p['temporada']} {d} {m} x {v} {p['gols_mandante']}-{p['gols_visitante']}")
        if d:
            vist[(d, m, v)] += 1
            dia[(d, m)] += 1; dia[(d, v)] += 1
        for n in (m, v):
            if re.fullmatch(r"\d+", n) or "�" in n or "Ã" in n:
                out.append(f"nome estranho: {p['temporada']} {n!r}")
        if d.startswith("0000"):
            out.append(f"ano 0000: {p['temporada']} {d} {m} x {v}")
    for k, n in vist.items():
        if n > 1:
            out.append(f"jogo repetido: {k} x{n}")
    n2 = collections.Counter()
    ex = collections.defaultdict(list)
    for (d, c), n in dia.items():
        if n > 1:
            n2[d[:4]] += 1
            ex[d[:4]].append(f"{d} {c}")
    for e in eds.values():
        if e.get("vice") and not e.get("campeao"):
            out.append(f"vice sem campeão (D-31): {e['temporada']} vice={e['vice']}")
    dois = sum(n2.values())
    return out, dois, ex


def main():
    for slug in SLUGS:
        o, n = resumo(slug, ler_old), resumo(slug, ler_new)
        print(f"\n######## {slug}: edições {len(o)} -> {len(n)}")
        co, cn = set(), set()
        for t in o: co |= o[t]["clubes"]
        for t in n: cn |= n[t]["clubes"]
        print("clubes sumidos:", sorted(co - cn))
        print("clubes novos:", sorted(cn - co))
        tot = collections.Counter()
        for t in sorted(set(o) | set(n)):
            a, b = o.get(t), n.get(t)
            if a is None or b is None:
                print(f"  {t}: edição {'nova' if a is None else 'sumiu'}")
                continue
            dif = []
            for k in ("campeao", "vice", "terceiro", "jogos", "gols", "clubes_cl", "datas_vazias", "fora_janela", "ano0000"):
                if a[k] != b[k]:
                    dif.append(f"{k} {a[k]!r}->{b[k]!r}")
                    tot[k] += 1
            sa, sb = a["clubes"] - b["clubes"], b["clubes"] - a["clubes"]
            if sa or sb:
                dif.append(f"clubes -{sorted(sa)} +{sorted(sb)}")
            if dif:
                print(f"  {t}: " + "; ".join(dif))
        print("  total de edições com mudança por campo:", dict(tot))
        tn = {k: sum(n[t][k] for t in n) for k in ("jogos", "gols", "datas_vazias", "fora_janela", "ano0000")}
        to = {k: sum(o[t][k] for t in o) for k in ("jogos", "gols", "datas_vazias", "fora_janela", "ano0000")}
        print("  totais antes:", to); print("  totais agora:", tn)
        v, dois, ex = varrer(slug)
        print(f"  VARREDURA: {len(v)} itens; clube com 2 jogos no mesmo dia: {dois}")
        for x in v[:40]:
            print("   ", x)
        if dois:
            for ano in sorted(ex)[:60]:
                print(f"    2 jogos/dia {ano}: {len(ex[ano])} ex.: {ex[ano][:4]}")


if __name__ == "__main__":
    main()
