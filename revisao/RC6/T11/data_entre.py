"""RC6/T11: D-255 no e01a5777. (1) jogos com a dica nova por competição no painel (EDS.dn + fim de EDS.xj) x banco
(db/futebol.db, só leitura: data nula, placar, observação com 'data entre'), nas 178; (2) amostra de 30 jogos de várias
ligas: dica x observação do pacote (partidas.csv no main) e o intervalo; (3) PE 2000 e 2001 (D-245): jogos que ganharam o
dia de outra fonte não podem ter a dica; (4) jogos sem placar seguem com a dica antiga (sp igual ao 6691e064).
Uso: python -I -X utf8 revisao/RC6/T11/data_entre.py"""
import json, subprocess, sqlite3, collections, csv, io, random, re
def P(rev, s):
    t = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
sl = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "e01a5777", "painel/dados/"], capture_output=True, text=True).stdout.split()]
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
cols = [r[1] for r in c.execute("pragma table_info(competicao)")]
ccol = "slug" if "slug" in cols else cols[1]
banco = collections.Counter(dict(c.execute(f"""SELECT co.{ccol}, count(*) FROM partida p JOIN edicao e ON e.edicao_id = p.edicao_id
    JOIN competicao co ON co.competicao_id = e.competicao_id WHERE p.data IS NULL AND p.gols_mandante IS NOT NULL
    AND p.observacao LIKE '%data entre %' GROUP BY 1""").fetchall()))
pain = collections.Counter(); amostra = []; sp_dif = 0; dn_txt = collections.Counter()
for s in sl:
    D = P("e01a5777", s); A = P("6691e064", s)
    for e, a in zip(D["EDS"], A["EDS"]):
        if e.get("sp") != a.get("sp"): sp_dif += 1
        for n, t in (e.get("dn") or {}).items():
            pain[s] += 1; j = e["jogos"][int(n)]; tab = e["tab"]
            amostra.append((s, e["ano"], tab[j[1]][0], tab[j[2]][0], j[3], j[4], t)); dn_txt[re.sub(r"\d", "9", t)] += 1
        for x in e.get("xj") or []:
            if len(x) > 8 and x[8]: pain[s] += 1; amostra.append((s, e["ano"], x[1], x[2], x[3], x[4], x[8]))
print("painel:", sum(pain.values()), "em", len(pain), "competições; banco (178):", sum(banco[s] for s in sl), "; banco todo:", sum(banco.values()))
dif = {s: (pain[s], banco[s]) for s in set(pain) | {s for s in banco if s in sl} if pain[s] != banco[s]}
print("competições com contagem diferente:", dif)
print("fora das 178 no banco:", {s: n for s, n in banco.items() if s not in sl})
print("formatos da dica:", dn_txt.most_common(8))
print("EDS com sp diferente de 6691e064:", sp_dif)
random.seed(255); am = random.sample(amostra, 30)
cache = {}
for s, ano, m, v, a, b, t in sorted(am):
    if s not in cache:
        r = subprocess.run(["git", "show", f"origin/main:data/coleta/{s}/pacote/partidas.csv"], capture_output=True)
        cache[s] = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
    obs = [x["observacao"] for x in cache[s] if x.get("mandante") == m and x.get("visitante") == v and str(x.get("gols_mandante")) == str(a) and str(x.get("gols_visitante")) == str(b) and not x.get("data") and "data entre" in (x.get("observacao") or "")]
    print(f"AMOSTRA\t{s}\t{ano}\t{m} {a} x {b} {v}\tDICA: {t}\tPACOTE: {obs[:2] if obs else '(não achei no pacote do main)'}")
# PE 2000 e 2001 (D-245)
for ano in (2000, 2001):
    D = P("e01a5777", "bra-pe-1")
    for e in D["EDS"]:
        if e["ano"] == ano:
            print("PE", ano, "jogos", len(e["jogos"]), "com dica", len(e.get("dn") or {}), [ (e["tab"][e["jogos"][int(n)][1]][0], e["tab"][e["jogos"][int(n)][2]][0], t) for n, t in (e.get("dn") or {}).items()][:6])
