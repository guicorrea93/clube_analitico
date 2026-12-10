"""RC5 / CC1 - regressão: pacote de 03/12 (fd10782e) x pacote atual, ligas mex-1, usa-1, can-1, cuw-1.

Só leitura. Uso (da raiz do projeto): python revisao/RC5/CC1/regressao.py > revisao/RC5/CC1/regressao.txt
"""
import csv
import io
import re
import subprocess
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ANTES = "fd10782e"
LIGAS = sys.argv[1:] or ["mex-1", "usa-1", "can-1", "cuw-1"]


def ler(slug, arq, rev=None):
    caminho = f"data/coleta/{slug}/pacote/{arq}.csv"
    if rev:
        try:
            txt = subprocess.run(["git", "show", f"{rev}:{caminho}"], capture_output=True, check=True).stdout.decode("utf-8")
        except subprocess.CalledProcessError:
            return []
    else:
        try:
            txt = open(caminho, encoding="utf-8").read()
        except FileNotFoundError:
            return []
    return list(csv.DictReader(io.StringIO(txt)))


def num(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def resumo(slug, rev):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    pa = ler(slug, "partidas", rev)
    cl = ler(slug, "classificacao_final", rev)
    clubes = {c["clube"] for c in ler(slug, "clubes", rev)}
    r = defaultdict(lambda: dict(jogos=0, gols=0, sem_data=0, fora=0, ncl=0, pos={}, sit=Counter(), clubes_jogos=set()))
    for t, e in ed.items():
        r[t]["campeao"] = e.get("campeao", "")
        r[t]["vice"] = e.get("vice", "")
    for p in pa:
        t = p["temporada"]
        x = r[t]
        x["jogos"] += 1
        x["gols"] += num(p["gols_mandante"]) + num(p["gols_visitante"])
        x["clubes_jogos"].update([p["mandante"], p["visitante"]])
        if not p["data"]:
            x["sem_data"] += 1
        else:
            e = ed.get(t)
            if e and e.get("ano_inicio"):
                a = int(p["data"][:4])
                if a < int(e["ano_inicio"]) or a > int(e["ano_fim"] or e["ano_inicio"]):
                    x["fora"] += 1
    for c in cl:
        x = r[c["temporada"]]
        x["ncl"] += 1
        x["pos"][num(c["posicao"])] = c["clube"]
        if c["situacao"]:
            x["sit"][c["situacao"]] += 1
    return r, clubes, pa, cl, ed


def varreduras(slug, pa, cl, ed):
    out = []
    vistos = Counter()
    por_dia = Counter()
    for p in pa:
        if p["mandante"] == p["visitante"]:
            out.append(f"clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
        if p["data"]:
            k = (p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))
            vistos[k] += 1
            por_dia[(p["data"], p["mandante"])] += 1
            por_dia[(p["data"], p["visitante"])] += 1
        for campo in ("mandante", "visitante"):
            n = p[campo]
            if re.fullmatch(r"[\d\s.]+", n) or "�" in n or "Ã" in n:
                out.append(f"nome estranho: {p['temporada']} {n}")
        if p["data"].startswith("0000"):
            out.append(f"ano 0000: {p['temporada']} {p['mandante']} x {p['visitante']}")
    for k, n in vistos.items():
        if n > 1:
            out.append(f"jogo repetido: {k[0]} {k[1]} {' x '.join(sorted(k[2]))} ({n})")
    for (d, c), n in por_dia.items():
        if n > 1:
            out.append(f"2 jogos no mesmo dia: {d} {c} ({n})")
    for t, e in ed.items():
        if e.get("vice") and not e.get("campeao"):
            out.append(f"vice sem campeão (edicoes): {t} vice={e['vice']}")
    camp = defaultdict(int)
    vice = defaultdict(list)
    for c in cl:
        if c["situacao"] == "campeao":
            camp[c["temporada"]] += 1
        if c["situacao"] == "vice":
            vice[c["temporada"]].append(c["clube"])
    for t, v in vice.items():
        if not camp[t]:
            out.append(f"vice sem campeão (classificacao): {t} {v}")
    for c in cl:
        if re.fullmatch(r"[\d\s.]+", c["clube"]) or "�" in c["clube"]:
            out.append(f"nome estranho classif: {c['temporada']} {c['clube']}")
    return out


for slug in LIGAS:
    print(f"\n########## {slug}")
    a, ca, pa_a, cl_a, ed_a = resumo(slug, ANTES)
    d, cd, pa_d, cl_d, ed_d = resumo(slug, None)
    print(f"edições: {len(ed_a)} -> {len(ed_d)}; jogos: {len(pa_a)} -> {len(pa_d)}; linhas de classificação: {len(cl_a)} -> {len(cl_d)}")
    print(f"edições novas: {sorted(set(ed_d) - set(ed_a))}; sumidas: {sorted(set(ed_a) - set(ed_d))}")
    print(f"clubes novos no cadastro: {sorted(cd - ca)}")
    print(f"clubes sumidos do cadastro: {sorted(ca - cd)}")
    tot = Counter()
    for t in sorted(set(a) | set(d)):
        x, y = a.get(t), d.get(t)
        if x is None or y is None:
            print(f"  {t}: só {'antes' if y is None else 'depois'}")
            continue
        dif = []
        for k in ("campeao", "vice"):
            if x.get(k, "") != y.get(k, ""):
                dif.append(f"{k}: {x.get(k,'')!r} -> {y.get(k,'')!r}")
                tot[k] += 1
        if x["pos"].get(3) != y["pos"].get(3):
            dif.append(f"3º: {x['pos'].get(3)!r} -> {y['pos'].get(3)!r}")
            tot["3o"] += 1
        for k in ("jogos", "gols", "ncl", "sem_data", "fora"):
            if x[k] != y[k]:
                dif.append(f"{k}: {x[k]} -> {y[k]}")
                tot[k] += 1
        if x["sit"] != y["sit"]:
            dif.append(f"situações: {dict(x['sit'])} -> {dict(y['sit'])}")
        cj_novo = y["clubes_jogos"] - x["clubes_jogos"]
        cj_sum = x["clubes_jogos"] - y["clubes_jogos"]
        if cj_novo or cj_sum:
            dif.append(f"clubes nos jogos: +{sorted(cj_novo)} -{sorted(cj_sum)}")
        if dif:
            print(f"  {t}: " + "; ".join(dif))
    print(f"resumo de edições com mudança: {dict(tot)}")
    print("varreduras (atual):")
    v_d = varreduras(slug, pa_d, cl_d, ed_d)
    v_a = set(varreduras(slug, pa_a, cl_a, ed_a))
    cont = Counter(x.split(":")[0] for x in v_d)
    cont_a = Counter(x.split(":")[0] for x in v_a)
    print(f"  antes: {dict(cont_a)}")
    print(f"  agora: {dict(cont)}")
    for x in v_d:
        print(("    NOVO " if x not in v_a else "    ") + x)
