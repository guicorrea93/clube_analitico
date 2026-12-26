# Regressão: pacote da revisão de 23/12 (cbd8bd23) contra o pacote atual (HEAD), 4 estaduais do BR6.
# Uso: python revisao/RC6/BR6/regressao.py > revisao/RC6/BR6/regressao.txt
import csv, io, subprocess, sys, json, collections
from datetime import date, timedelta

BASE = "cbd8bd23"
RENOMES = {"bra-se-1": {"Santa Cruz (Estância)": "Santa Cruz-SE"}}
SLUGS = ["bra-rn-1", "bra-pb-1", "bra-ma-1", "bra-se-1"]
sys.stdout.reconfigure(encoding="utf-8")


def ler(slug, arq, rev=None):
    caminho = f"data/coleta/{slug}/pacote/{arq}.csv"
    if rev:
        txt = subprocess.run(["git", "show", f"{rev}:{caminho}"], capture_output=True).stdout.decode("utf-8")
    else:
        txt = open(caminho, encoding="utf-8").read()
    rows = list(csv.DictReader(io.StringIO(txt)))
    if rev:  # nome trocado de propósito (parte 8, BRSE1-001): compara pelo nome novo
        for r in rows:
            for k, v in r.items():
                if v and k in ("clube", "campeao", "vice", "co_campeao", "mandante", "visitante"):
                    r[k] = RENOMES.get(slug, {}).get(v, v)
    return rows


def chave(p):
    return (p["temporada"], p["data"], p["mandante"], p["visitante"])


def placar(p):
    return f'{p["gols_mandante"]}-{p["gols_visitante"]}{("/" + p["resultado_especial"]) if p["resultado_especial"] else ""}' \
           f'{(" p" + p["penaltis_mandante"] + "-" + p["penaltis_visitante"]) if p["penaltis_mandante"] else ""}'


for slug in SLUGS:
    print("=" * 100)
    print(slug)
    ea = {e["temporada"]: e for e in ler(slug, "edicoes", BASE)}
    eb = {e["temporada"]: e for e in ler(slug, "edicoes")}
    pa = ler(slug, "partidas", BASE)
    pb = ler(slug, "partidas")
    ca = ler(slug, "classificacao_final", BASE)
    cb = ler(slug, "classificacao_final")
    print(f"edições {len(ea)} -> {len(eb)}; jogos {len(pa)} -> {len(pb)}; linhas classif {len(ca)} -> {len(cb)}")
    for t in sorted(set(ea) | set(eb)):
        a, b = ea.get(t), eb.get(t)
        if not a or not b:
            print(f"  EDIÇÃO {t}: {'nova' if b else 'sumiu'}")
            continue
        for campo in ("campeao", "vice", "co_campeao", "ano_fim", "oficial", "num_clubes", "formato"):
            if a.get(campo) != b.get(campo):
                print(f"  {t} {campo}: {a.get(campo)!r} -> {b.get(campo)!r}")
        if a.get("observacao") != b.get("observacao"):
            print(f"  {t} observacao: {a.get('observacao')!r}\n        -> {b.get('observacao')!r}")
    # pódio e rebaixados por classificação final
    def por_t(rows):
        d = collections.defaultdict(list)
        for r in rows:
            d[r["temporada"]].append(r)
        return d
    cat, cbt = por_t(ca), por_t(cb)
    for t in sorted(set(cat) | set(cbt)):
        A = {r["clube"]: r for r in cat.get(t, [])}
        B = {r["clube"]: r for r in cbt.get(t, [])}
        top_a = [r["clube"] for r in sorted(cat.get(t, []), key=lambda r: int(r["posicao"] or 999))[:3]]
        top_b = [r["clube"] for r in sorted(cbt.get(t, []), key=lambda r: int(r["posicao"] or 999))[:3]]
        if top_a != top_b:
            print(f"  {t} top3: {top_a} -> {top_b}")
        reb_a = sorted(c for c, r in A.items() if "rebaix" in r["situacao"])
        reb_b = sorted(c for c, r in B.items() if "rebaix" in r["situacao"])
        if reb_a != reb_b:
            print(f"  {t} rebaixados: {reb_a} -> {reb_b}")
        if set(A) != set(B):
            print(f"  {t} clubes na classif: sairam {sorted(set(A)-set(B))} entraram {sorted(set(B)-set(A))}")
        aj_a = {c: r["ajuste_pontos"] for c, r in A.items() if r["ajuste_pontos"] not in ("", "0")}
        aj_b = {c: r["ajuste_pontos"] for c, r in B.items() if r["ajuste_pontos"] not in ("", "0")}
        if aj_a != aj_b:
            print(f"  {t} ajustes: {aj_a} -> {aj_b}")
        sit = [(c, A[c]["situacao"], B[c]["situacao"]) for c in set(A) & set(B) if A[c]["situacao"] != B[c]["situacao"] and ("vice" in A[c]["situacao"] + B[c]["situacao"] or "campe" in A[c]["situacao"] + B[c]["situacao"])]
        if sit:
            print(f"  {t} situacao: {sit}")
    # jogos por temporada
    ga, gb = por_t(pa), por_t(pb)
    print("  -- jogos por temporada (nº jogos, gols, sem data) que mudaram:")
    for t in sorted(set(ga) | set(gb)):
        A, B = ga.get(t, []), gb.get(t, [])
        def soma(rs):
            g = 0
            for r in rs:
                try:
                    g += int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0)
                except ValueError:
                    pass
            return g
        sa = (len(A), soma(A), sum(1 for r in A if not r["data"]))
        sb = (len(B), soma(B), sum(1 for r in B if not r["data"]))
        if sa != sb:
            print(f"   {t}: {sa} -> {sb}")
    # jogos que entraram/sairam (por confronto e placar, ignorando data)
    print("  -- jogos que sairam / entraram (confronto+placar, data ignorada):")
    def cj(p):
        return (p["temporada"], p["mandante"], p["visitante"], placar(p))
    ma = collections.Counter(cj(p) for p in pa)
    mb = collections.Counter(cj(p) for p in pb)
    sai = ma - mb
    ent = mb - ma
    ia = collections.defaultdict(list)
    for p in pa:
        ia[cj(p)].append(p)
    ib = collections.defaultdict(list)
    for p in pb:
        ib[cj(p)].append(p)
    for k in sorted(sai):
        for p in ia[k][:sai[k]]:
            print(f"   SAIU  {p['temporada']} {p['data'] or '-'} {p['fase']} | {p['mandante']} {placar(p)} {p['visitante']} | {p['observacao'][:90]}")
    for k in sorted(ent):
        for p in ib[k][:ent[k]]:
            print(f"   ENTROU {p['temporada']} {p['data'] or '-'} {p['fase']} | {p['mandante']} {placar(p)} {p['visitante']} | {p['observacao'][:90]}")
    # datas que mudaram (mesmo confronto+placar, multiconjunto)
    print("  -- datas mudadas (confronto+placar iguais):")
    nd = 0
    linhas = []
    for k in set(ia) & set(ib):
        da = sorted(p["data"] for p in ia[k])
        db = sorted(p["data"] for p in ib[k])
        if da != db:
            nd += 1
            linhas.append(f"   {k[0]} {k[1]} {k[3]} {k[2]}: {da} -> {db}")
    print(f"   total {nd}")
    for l in sorted(linhas):
        print(l)
    # fases mudadas
    print("  -- fases mudadas (confronto+placar iguais, por temporada):")
    fm = collections.Counter()
    for k in set(ia) & set(ib):
        fa = sorted(p["fase"] for p in ia[k])
        fb = sorted(p["fase"] for p in ib[k])
        if fa != fb:
            fm[(k[0], tuple(fa), tuple(fb))] += 1
    for (t, fa, fb), n in sorted(fm.items()):
        print(f"   {t}: {fa} -> {fb} x{n}")
    # clubes novos/sumidos
    cla = {r["clube"] for r in ler(slug, "clubes", BASE)}
    clb = {r["clube"] for r in ler(slug, "clubes")}
    print(f"  clubes: sairam {sorted(cla-clb)} entraram {sorted(clb-cla)}")
    # varreduras simples no pacote atual
    print("  -- varreduras no pacote atual:")
    dia = collections.defaultdict(list)
    rep = collections.Counter()
    for p in pb:
        if p["mandante"] == p["visitante"]:
            print(f"   CONTRA SI {p['temporada']} {p['data']} {p['mandante']}")
        if p["data"]:
            dia[(p["data"], p["mandante"])].append(p)
            dia[(p["data"], p["visitante"])].append(p)
            rep[(p["data"], frozenset((p["mandante"], p["visitante"])))] += 1
        if p["data"]:
            try:
                y = int(p["data"][:4])
                t0 = int(p["temporada"][:4])
                if y < t0 or y > t0 + 1:
                    print(f"   DATA FORA {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
            except ValueError:
                print(f"   DATA RUIM {p['temporada']} {p['data']}")
        for c in (p["mandante"], p["visitante"]):
            if c.strip().isdigit() or "�" in c or "Ã" in c:
                print(f"   NOME RUIM {p['temporada']} {c!r}")
    n2 = 0
    dois_b = set()
    for (d, c), ps in dia.items():
        if len(ps) > 1:
            dois_b.add((d, c))
    # comparar com base
    diaA = collections.defaultdict(list)
    for p in pa:
        if p["data"]:
            diaA[(p["data"], p["mandante"])].append(p)
            diaA[(p["data"], p["visitante"])].append(p)
    dois_a = {k for k, v in diaA.items() if len(v) > 1}
    print(f"   clube com 2 jogos no mesmo dia: base {len(dois_a)}, atual {len(dois_b)}; novos {len(dois_b - dois_a)}, resolvidos {len(dois_a - dois_b)}")
    for d, c in sorted(dois_b - dois_a):
        ps = dia[(d, c)]
        print(f"     NOVO {d} {c}: " + " ; ".join(f"{p['fase']} {p['mandante']} {placar(p)} {p['visitante']}" for p in ps))
    for k, n in rep.items():
        if n > 1:
            print(f"   REPETIDO {k[0]} {sorted(k[1])} x{n}")
    for t, e in eb.items():
        if e["vice"] and not e["campeao"]:
            print(f"   VICE SEM CAMPEÃO {t}")
        if e["vice"] and e["vice"] in (e["campeao"], e["co_campeao"]):
            print(f"   VICE = CAMPEÃO {t} {e['vice']}")
        if e["ano_inicio"] == "0000" or e["ano_fim"] == "0000":
            print(f"   ANO 0000 {t}")
    # competicao.json
    ja = json.loads(subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/competicao.json"], capture_output=True).stdout.decode("utf-8"))
    jb = json.load(open(f"data/coleta/{slug}/pacote/competicao.json", encoding="utf-8"))
    if ja.get("observacao") != jb.get("observacao"):
        print(f"  competicao.observacao: {ja.get('observacao')!r}\n     -> {jb.get('observacao')!r}")
    # artilheiros
    aa = {(r["temporada"], r["jogador"], r["gols"]) for r in ler(slug, "artilheiros", BASE)}
    ab = {(r["temporada"], r["jogador"], r["gols"]) for r in ler(slug, "artilheiros")}
    print(f"  artilheiros: sairam {sorted(aa-ab)}\n               entraram {sorted(ab-aa)}")
