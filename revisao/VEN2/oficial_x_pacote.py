"""Revisão VEN2: tabelas oficiais da fase regular (ligafutve.org, 2023-2026) x pacote ven-2: (a) tabelas_publicadas
(Wikipédia) e (b) a soma dos jogos do pacote nessa fase (quando há jogos). Uso: python -I revisao/VEN2/oficial_x_pacote.py"""
import csv, sys, difflib, unicodedata
from collections import defaultdict, Counter
sys.path.insert(0, "revisao/VEN2")
sys.stdout.reconfigure(encoding="utf-8")
from ligafutve import tabela
C = "data/cache/revisao/VEN2/"
OF = {("2023", "Apertura"): ["lf_2023_1occ", "lf_2023_1or"], ("2023", "Clausura"): ["lf_2023_2occ", "lf_2023_2or"],
      ("2024", "Fase regular"): ["lf_2024_occ", "lf_2024_or"], ("2025", "Primeira fase"): ["lf_2025_occ", "lf_2025_or"],
      ("2026", "Primeira fase"): ["lf_2026_occ", "lf_2026_co"]}
N = {"Falcón": "Héroes de Falcón", "Marítimo": "CS Marítimo", "Dynamo": "Dynamo Puerto", "Miranda": "Deportivo Miranda",
     "La Cruz": "Atlético La Cruz", "AIFI": "Fundación AIFI", "Lara": "Deportivo Lara", "Zamora B": "Zamora FC (reservas)",
     "Puerto Cabello B": "Academia Puerto Cabello (reservas)", "Monagas B": "Monagas SC (reservas)", "Atl. Barinas": "Atlético Barinas",
     "El Vigía": "Atlético El Vigía", "Ávila": "Atlético Ávila", "Anzoátegui": "Anzoátegui FC", "Mineros": "Mineros de Guayana"}
s = lambda x: "".join(c for c in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(c) != "Mn")
T = defaultdict(list)
for r in csv.DictReader(open("data/coleta/ven-2/pacote/tabelas_publicadas.csv", encoding="utf-8")): T[(r["temporada"], r["fase"])].append(r)
J = defaultdict(list)
for r in csv.DictReader(open("data/coleta/ven-2/pacote/partidas.csv", encoding="utf-8")): J[(r["temporada"], r["fase"])].append(r)
for (t, fase), arqs in OF.items():
    of = [x for a in arqs for x in tabela(C + a + ".html")]
    clubes = {r["clube"] for r in T.get((t, fase), [])} | {x for j in J.get((t, fase), []) for x in (j["mandante"], j["visitante"])}
    clubes |= {r["clube"] for k, v in T.items() if k[0] == t for r in v}
    def nome(x):
        if x in N: return N[x]
        sub = [k for k in clubes if s(x) in s(k)]
        if len(sub) == 1: return sub[0]
        m = difflib.get_close_matches(s(x), [s(k) for k in clubes], n=1, cutoff=0.5)
        return next(k for k in clubes if s(k) == m[0]) if m else "?" + x
    tp = {}
    for r in T.get((t, fase), []) + (T.get((t, "Clausura"), []) if t == "2024" else []):
        tp.setdefault(r["clube"], []).append(tuple(int(r[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")))
    soma = defaultdict(lambda: [0] * 7)
    for j in J.get((t, fase), []):
        if j["gols_mandante"] == "": continue
        gm, gv = int(j["gols_mandante"]), int(j["gols_visitante"])
        for c, a, b in ((j["mandante"], gm, gv), (j["visitante"], gv, gm)):
            x = soma[c]; x[0] += 1; x[4] += a; x[5] += b
            if a > b: x[1] += 1; x[6] += 3
            elif a == b: x[2] += 1; x[6] += 1
            else: x[3] += 1
    print(f"== {t} {fase}: oficial {len(of)} clubes; tabelas do pacote {len(T.get((t, fase), []))} linhas; jogos do pacote {len(J.get((t, fase), []))}")
    ok_t = ok_j = 0
    for o in of:
        c = nome(o["clube"]); ov = (o["J"], o["V"], o["E"], o["D"], o["GP"], o["GC"], o["P"])
        pt = tp.get(c); pj = tuple(soma[c]) if c in soma else None
        bt = pt and ov in pt; bj = pj == ov
        ok_t += bool(bt); ok_j += bool(bj)
        if not bt or (pj and not bj):
            print(f"   {o['pos']}. {c:38s} oficial {ov} | tabela pacote {pt} | soma jogos pacote {pj}")
    print(f"   iguais: tabela {ok_t}/{len(of)}; soma dos jogos {ok_j}/{len(of)}")
