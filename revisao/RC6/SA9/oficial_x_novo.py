"""SA9: tabelas oficiais da Liga FUTVE (cache data/cache/revisao/VEN2/lf_*.html) x pacote ven-2 do commit (extraído em
<dir>/novo/ven-2): tabelas_publicadas e soma dos jogos da fase regular, 2023-2026; e o mata-mata 2025/2026 contra a fase final
oficial. Uso: python -I revisao/RC6/SA9/oficial_x_novo.py <dir_scratch_SA9>"""
import csv, sys, difflib, unicodedata, os
from collections import defaultdict
sys.path.insert(0, "revisao/VEN2")
sys.stdout.reconfigure(encoding="utf-8")
from ligafutve import tabela
D = sys.argv[1] + "/novo/ven-2/"
C = "data/cache/revisao/VEN2/"
OF = {("2023", "Apertura"): ["lf_2023_1occ", "lf_2023_1or"], ("2023", "Clausura"): ["lf_2023_2occ", "lf_2023_2or"],
      ("2024", "Primeira fase"): ["lf_2024_occ", "lf_2024_or"], ("2025", "Primeira fase"): ["lf_2025_occ", "lf_2025_or"],
      ("2026", "Primeira fase"): ["lf_2026_occ", "lf_2026_co"]}
N = {"Falcón": "Héroes de Falcón", "Marítimo": "CS Marítimo", "Dynamo": "Dynamo Puerto", "Miranda": "Deportivo Italia",
     "La Cruz": "Atlético La Cruz", "AIFI": "Fundación AIFI", "Lara": "Deportivo Lara", "Zamora B": "Zamora FC (reservas)",
     "Puerto Cabello B": "Academia Puerto Cabello (reservas)", "Monagas B": "Monagas SC (reservas)", "Atl. Barinas": "Atlético Barinas",
     "El Vigía": "Atlético El Vigía", "Ávila": "Atlético Ávila", "Anzoátegui": "Anzoátegui FC", "Mineros": "Mineros de Guayana"}
s = lambda x: "".join(c for c in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(c) != "Mn")
T = defaultdict(list)
for r in csv.DictReader(open(D + "tabelas_publicadas.csv", encoding="utf-8")): T[(r["temporada"], r["fase"])].append(r)
J = defaultdict(list)
for r in csv.DictReader(open(D + "partidas.csv", encoding="utf-8")): J[(r["temporada"], r["fase"])].append(r)
CL = defaultdict(list)
for r in csv.DictReader(open(D + "classificacao_final.csv", encoding="utf-8")): CL[r["temporada"]].append(r)
for (t, fase), arqs in OF.items():
    of = [x for a in arqs for x in tabela(C + a + ".html")]
    clubes = {r["clube"] for k, v in T.items() if k[0] == t for r in v} | {x for k, v in J.items() if k[0] == t for j in v for x in (j["mandante"], j["visitante"])}
    def nome(x):
        if x in N: return N[x]
        sub = [k for k in clubes if s(x) in s(k)]
        if len(sub) == 1: return sub[0]
        m = difflib.get_close_matches(s(x), [s(k) for k in clubes], n=1, cutoff=0.5)
        return next(k for k in clubes if s(k) == m[0]) if m else "?" + x
    tp = {r["clube"]: tuple(int(r[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")) for r in T.get((t, fase), [])}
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
        ok_t += pt == ov; ok_j += pj == ov
        if pt != ov or (pj and pj != ov):
            print(f"   {o['pos']:2}. {c:36} oficial {ov} | tabela {pt} | soma jogos {pj}")
    print(f"   iguais: tabela {ok_t}/{len(of)}; soma dos jogos {ok_j}/{len(of)}")
for t in ("2024", "2025", "2026"):
    print(f"== {t} mata-mata do pacote")
    for f in ("Fase preliminar", "Quartas de final", "Semifinal", "Final"):
        for j in J.get((t, f), []):
            print(f"   {f:16} {j['data']:10} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} pen {j['penaltis_mandante']}-{j['penaltis_visitante']} | {j['fonte']} | {j['observacao'][:80]}")
    print(f"== {t} classificação: " + "; ".join(f"{r['posicao']} {r['clube']} {r['jogos']}j {r['pontos']}p {r['situacao']}" for r in CL[t]))
