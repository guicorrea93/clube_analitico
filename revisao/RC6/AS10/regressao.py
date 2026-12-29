# AS10 (29/12): regressão chn-1, base f4b32e486 x commit 153726db0. Uso: python -I regressao.py <dir_base> <dir_novo>
import csv, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
B, N = sys.argv[1], sys.argv[2]
def ler(d, f):
    with open(f"{d}/{f}", encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h))
def ed(rows): return {r["temporada"]: r for r in rows}
eb, en = ed(ler(B, "edicoes.csv")), ed(ler(N, "edicoes.csv"))
print("== edicoes: campos mudados")
for t in sorted(set(eb) | set(en)):
    a, b = eb.get(t), en.get(t)
    if a is None or b is None: print(t, "SO EM", "novo" if a is None else "base"); continue
    for k in a:
        if a[k] != b.get(k): print(t, k, "|", a[k][:150], "=>", b.get(k, "")[:150])
cb, cn = ler(B, "classificacao_final.csv"), ler(N, "classificacao_final.csv")
def chave(r): return (r["temporada"], r["posicao"], r["clube"])
print("== classificacao: por edição (linhas, clubes, situação)")
def porTemp(rows):
    d = collections.defaultdict(list)
    for r in rows: d[r["temporada"]].append(r)
    return d
pb, pn = porTemp(cb), porTemp(cn)
for t in sorted(set(pb) | set(pn)):
    a, b = pb.get(t, []), pn.get(t, [])
    sa = {(r["posicao"], r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"], r["gols_contra"], r["pontos"], r["situacao"]) for r in a}
    sb = {(r["posicao"], r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"], r["gols_contra"], r["pontos"], r["situacao"]) for r in b}
    if sa != sb:
        print(t, f"linhas {len(a)}->{len(b)}")
        for x in sorted(sa - sb): print("   -", x)
        for x in sorted(sb - sa): print("   +", x)
    oa = {(r["posicao"], r["clube"]): r["observacao"] for r in a}; ob = {(r["posicao"], r["clube"]): r["observacao"] for r in b}
    for k in ob:
        if k in oa and oa[k] != ob[k]: print(t, "obs", k, "|", oa[k][:100], "=>", ob[k][:200])
pa, pnn = ler(B, "partidas.csv"), ler(N, "partidas.csv")
print("== partidas: total", len(pa), "->", len(pnn))
ia, inn = {r["id"]: r for r in pa}, {r["id"]: r for r in pnn}
cmp = ["temporada","fase","grupo","rodada","data","hora","mandante","visitante","gols_mandante","gols_visitante","penaltis_mandante","penaltis_visitante","resultado_especial","estadio","cidade","publico"]
print("-- ids só na base:", sorted(set(ia) - set(inn)))
print("-- ids só no novo:", sorted(set(inn) - set(ia)))
mud = collections.Counter(); par = []
for i in sorted(set(ia) & set(inn)):
    a, b = ia[i], inn[i]
    ks = [k for k in cmp if a[k] != b[k]]
    for k in ks: mud[k] += 1
    if ks: par.append((i, ks, [(a[k], b[k]) for k in ks]))
    if a["observacao"] != b["observacao"]: mud["observacao"] += 1
print("-- campos mudados (contagem):", dict(mud))
for i, ks, v in par:
    if set(ks) - {"grupo", "fase"} or True: print("  ", i, v)
print("== jogos por temporada (base->novo) e gols")
def agreg(rows):
    d = collections.defaultdict(lambda: [0, 0, 0])
    for r in rows:
        x = d[r["temporada"]]; x[0] += 1
        try: x[1] += int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0)
        except: pass
        x[2] += (r["data"] == "")
    return d
ga, gn = agreg(pa), agreg(pnn)
for t in sorted(set(ga) | set(gn)):
    if ga.get(t) != gn.get(t): print(t, ga.get(t), "->", gn.get(t))
print("== clubes")
ca, cc = {r["id"] if "id" in r else r[list(r)[0]]: r for r in ler(B, "clubes.csv")}, {r["id"] if "id" in r else r[list(r)[0]]: r for r in ler(N, "clubes.csv")}
print(" só base:", sorted(set(ca) - set(cc))); print(" só novo:", sorted(set(cc) - set(ca)))
for k in set(ca) & set(cc):
    if ca[k] != cc[k]: print(" mud", k, {x: (ca[k][x], cc[k].get(x)) for x in ca[k] if ca[k][x] != cc[k].get(x)})
