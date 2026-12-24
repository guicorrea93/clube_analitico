# RC6 / OC4 - regressão: pacote da 1ª revisão de 23/12 (80eeaa61) x pacote atual (disco).
# Uso (da raiz do projeto): python revisao/RC6/OC4/regressao.py > revisao/RC6/OC4/regressao.txt
import csv, io, subprocess, sys, re
sys.stdout.reconfigure(encoding="utf-8")
from collections import defaultdict, Counter

BASE = "80eeaa61"
SLUGS = ["nzl-2", "asa-1", "tga-1", "tuv-1", "kir-1", "nzl-1"]


def ler_git(slug, arq):
    try:
        txt = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"],
                             capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(txt)))


def ler_disco(slug, arq):
    try:
        with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def resumo(ed, pa, cl, slug):
    r = {}
    anos = {e["temporada"]: (e["ano_inicio"], e["ano_fim"]) for e in ed}
    for e in ed:
        t = e["temporada"]
        r[t] = dict(campeao=e["campeao"], vice=e["vice"], co=e.get("co_campeao",""), formato=e["formato"],
                    pv=e["pontos_vitoria"], jogos=0, gols=0, sem_data=0, fora=0, ncl=0, terceiro="",
                    esp=Counter())
    for p in pa:
        t = p["temporada"]
        if t not in r:
            r[t] = dict(campeao="?", vice="?", co="", formato="", pv="", jogos=0, gols=0, sem_data=0, fora=0,
                        ncl=0, terceiro="", esp=Counter())
        x = r[t]
        x["jogos"] += 1
        try:
            x["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if p["resultado_especial"]:
            x["esp"][p["resultado_especial"]] += 1
        d = p["data"]
        if not d:
            x["sem_data"] += 1
        else:
            a0, a1 = anos.get(t, ("", ""))
            try:
                y = int(d[:4])
                if a0 and not (int(a0) - 1 <= y <= int(a1 or a0) + 1):
                    x["fora"] += 1
            except ValueError:
                x["fora"] += 1
    for c in cl:
        t = c["temporada"]
        if t in r:
            r[t]["ncl"] += 1
            if c["posicao"] == "3":
                r[t]["terceiro"] = c["clube"]
    return r


def clubes_set(pa, cl):
    s = set()
    for p in pa:
        s.add(p["mandante"]); s.add(p["visitante"])
    for c in cl:
        s.add(c["clube"])
    s.discard("")
    return s


def varreduras(slug, pa, cl, ed):
    out = []
    eds = {e["temporada"]: e for e in ed}
    vis = Counter()
    dia = defaultdict(list)
    for p in pa:
        m, v = p["mandante"], p["visitante"]
        if m == v:
            out.append(f"  clube x ele mesmo: {p['temporada']} {p['data']} {m}")
        if p["data"]:
            k = (p["temporada"], p["data"], tuple(sorted((m, v))))
            vis[k] += 1
            dia[(p["data"], m)].append(p)
            dia[(p["data"], v)].append(p)
        for nm in (m, v):
            if re.fullmatch(r"\d+", nm or "") or "�" in (nm or "") or "Ã" in (nm or ""):
                out.append(f"  nome estranho: {p['temporada']} {nm}")
        if p["data"].startswith("0000"):
            out.append(f"  ano 0000: {p['temporada']} {m} x {v}")
    for k, n in vis.items():
        if n > 1:
            out.append(f"  jogo repetido: {k} x{n}")
    for (d, c), js in dia.items():
        if len(js) > 1:
            ids = {j['id'] for j in js}
            if len(ids) > 1:
                out.append(f"  2 jogos no dia: {d} {c} -> " + "; ".join(
                    f"{j['fase']}|{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}" for j in js))
    for t, e in eds.items():
        if e["vice"] and not e["campeao"]:
            out.append(f"  vice sem campeão: {t}")
    return out


for slug in SLUGS:
    print(f"\n######## {slug}")
    eo, po, co = (ler_git(slug, a) for a in ("edicoes.csv", "partidas.csv", "classificacao_final.csv"))
    en, pn, cn = (ler_disco(slug, a) for a in ("edicoes.csv", "partidas.csv", "classificacao_final.csv"))
    ro, rn = resumo(eo, po, co, slug), resumo(en, pn, cn, slug)
    print(f"edições {len(eo)} -> {len(en)}; jogos {len(po)} -> {len(pn)}; linhas classif {len(co)} -> {len(cn)}")
    so, sn = set(ro), set(rn)
    if so - sn:
        print("  edições sumidas:", sorted(so - sn))
    if sn - so:
        print("  edições novas:", sorted(sn - so))
    for t in sorted(so & sn):
        a, b = ro[t], rn[t]
        dif = []
        for k in ("campeao", "vice", "co", "terceiro", "jogos", "gols", "ncl", "sem_data", "fora", "pv", "formato"):
            if a[k] != b[k]:
                dif.append(f"{k}: {a[k]!r} -> {b[k]!r}")
        if a["esp"] != b["esp"]:
            dif.append(f"especial: {dict(a['esp'])} -> {dict(b['esp'])}")
        if dif:
            print(f"  {t}: " + "; ".join(dif))
    # edições renomeadas: mostrar o resumo das novas
    for t in sorted(sn - so):
        b = rn[t]
        print(f"  NOVA {t}: campeao={b['campeao']!r} vice={b['vice']!r} co={b['co']!r} jogos={b['jogos']} gols={b['gols']} ncl={b['ncl']}")
    for t in sorted(so - sn):
        a = ro[t]
        print(f"  SUMIU {t}: campeao={a['campeao']!r} vice={a['vice']!r} co={a['co']!r} jogos={a['jogos']} gols={a['gols']} ncl={a['ncl']}")
    co_, cn_ = clubes_set(po, co), clubes_set(pn, cn)
    print("  clubes sumidos:", sorted(co_ - cn_))
    print("  clubes novos:", sorted(cn_ - co_))
    lo = {r["clube"] for r in ler_git(slug, "clubes.csv")}
    ln = {r["clube"] for r in ler_disco(slug, "clubes.csv")}
    print("  clubes.csv sumidos:", sorted(lo - ln))
    print("  clubes.csv novos:", sorted(ln - lo))
    print(" varreduras (atual):")
    for l in varreduras(slug, pn, cn, en):
        print(l)
