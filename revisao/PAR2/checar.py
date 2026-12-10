"""Revisão PAR2 (par-2, 10/12/2026): conferências internas do pacote data/coleta/par-2/pacote/ (só leitura).
1) classificação x soma dos jogos (sem as fases "Desempate"), por edição;
2) classificação x tabelas publicadas guardadas (tabelas_publicadas.csv);
3) clubes x par-1 e par-copa (mesmo nome = mesmo cadastro; nomes parecidos com cadastro diferente);
4) acesso e queda x par-1 (campeão/promovido da par-2 no ano seguinte da par-1; rebaixado da par-1 na par-2 seguinte).
Uso (na raiz): python -I revisao/PAR2/checar.py > SCRATCH/PAR2/checar.txt"""
import csv, re, sys, unicodedata
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
D = "data/coleta/"
L = lambda s, f: list(csv.DictReader(open(f"{D}{s}/pacote/{f}", encoding="utf-8")))
ed = {r["temporada"]: r for r in L("par-2", "edicoes.csv")}
js = defaultdict(list)
for r in L("par-2", "partidas.csv"): js[r["temporada"]].append(r)
cf = defaultdict(list)
for r in L("par-2", "classificacao_final.csv"): cf[r["temporada"]].append(r)
tp = defaultdict(lambda: defaultdict(list))
for r in L("par-2", "tabelas_publicadas.csv"): tp[r["temporada"]][(r["fase"], r["grupo"], r["fonte"].split(",")[0])].append(r)

def campanha(jogos, com_desempate=False):
    t = defaultdict(lambda: [0] * 7)   # J V E D GP GC Pts
    for j in jogos:
        if j["fase"].startswith("Desempate") and not com_desempate: continue
        esp = j["resultado_especial"]
        if esp in ("abd", "n/p"): continue
        m, v = j["mandante"], j["visitante"]
        if j["gols_mandante"] == "":
            if esp in ("awd", "wo"):
                ob = j["observacao"]
                w = m if (f"pontos para o {m}" in ob or f"vitória do {m}" in ob) else v if (f"pontos para o {v}" in ob or f"vitória do {v}" in ob) else None
                if not w: print("?? W.O. sem vencedor", j["id"], ob); continue
                gm = gv = 0; res = 1 if w == m else -1
            else: continue
        else:
            gm, gv = int(j["gols_mandante"]), int(j["gols_visitante"]); res = (gm > gv) - (gm < gv)
        for a, ga, gb, r in ((m, gm, gv, res), (v, gv, gm, -res)):
            x = t[a]; x[0] += 1; x[1 + (0 if r > 0 else 1 if r == 0 else 2)] += 1; x[4] += ga; x[5] += gb
    return t

print("=== 1. classificação x soma dos jogos (sem Desempate) ===")
for t, e in ed.items():
    if not js[t] or not cf[t]: continue
    pv = int(e["pontos_vitoria"])
    sem = campanha(js[t]); com = campanha(js[t], True)
    for r in cf[t]:
        c = r["clube"]; x = sem.get(c); y = com.get(c)
        cl = [int(r[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")] if r["jogos"] else None
        if cl is None or x is None: continue
        if cl != x[:6]:
            tag = "= com Desempate" if y and cl == y[:6] else ""
            print(f"{t}\t{r['posicao']}\t{c}\tclass {cl} pts {r['pontos']} aj {r['ajuste_pontos']}\tjogos(sem desempate) {x[:6]} pts {x[1]*pv+x[2]}\t{tag}")

print("\n=== 2. classificação x tabelas publicadas (V/E/D/GP/GC/Pts e posição) ===")
for t in sorted(tp):
    pos = {r["clube"]: r for r in cf[t]}
    for k, linhas in tp[t].items():
        for r in linhas:
            c = r["clube"]; q = pos.get(c)
            if not q: print(f"{t}\t{k}\t{c}: na tabela publicada e fora da classificação"); continue
            a = [r[x] for x in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")]
            b = [q[x] for x in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")]
            dif = [n for n, x, y in zip("J V E D GP GC Pts".split(), a, b) if x != y]
            if dif or r["posicao"] != q["posicao"]:
                print(f"{t}\t{k[0]}|{k[2]}\t{c}\tpub pos {r['posicao']} {a}\tclass pos {q['posicao']} {b}\t{dif}")

print("\n=== 3. clubes x par-1 e par-copa ===")
def norm(s): return re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).strip()
c2 = {r["clube"]: r for r in L("par-2", "clubes.csv")}
outros = {}
for s in ("par-1", "par-copa"):
    for r in L(s, "clubes.csv"): outros.setdefault(r["clube"], (s, r))
for c, r in c2.items():
    if c in outros:
        s, o = outros[c]
        if (o["regiao"], o["cidade"]) != (r["regiao"], r["cidade"]): print(f"cadastro diferente: {c}: par-2 {r['regiao']}/{r['cidade']} x {s} {o['regiao']}/{o['cidade']}")
    else:
        parecidos = [o for o in outros if norm(c).split()[0] in norm(o).split() and len(norm(c)) > 3]
        print(f"só na par-2: {c} ({r['cidade']}) parecidos em par-1/par-copa: {parecidos[:6]}")
    if not r["cidade"]: print(f"sem cidade: {c}")

print("\n=== 4. acesso e queda x par-1 ===")
e1 = L("par-1", "edicoes.csv"); c1 = L("par-1", "classificacao_final.csv")
por_ano1 = defaultdict(set)
for r in c1: por_ano1[int(r["temporada"][:4])].add(r["clube"])
j1 = L("par-1", "partidas.csv")
for r in j1: por_ano1[int(r["temporada"][:4])] |= {r["mandante"], r["visitante"]}
reb1 = defaultdict(set)
for r in c1:
    if r["situacao"] == "rebaixado": reb1[int(r["temporada"][:4])].add(r["clube"])
anos2 = sorted(int(t) for t in ed)
part2 = {int(t): {r["clube"] for r in cf[t]} | {x for j in js[t] if not j["fase"].startswith("Desempate") for x in (j["mandante"], j["visitante"])} for t in ed}
for t, e in ed.items():
    a = int(t); camp = e["campeao"]
    if a + 1 in por_ano1 and camp and camp not in por_ano1[a + 1] and "reservas" not in camp:
        print(f"{t}: campeão da par-2 {camp} não está na par-1 de {a+1}")
    if por_ano1.get(a):
        dup = part2.get(a, set()) & por_ano1[a]
        if dup: print(f"{t}: clube nas duas divisões no mesmo ano: {sorted(dup)}")
for a in sorted(reb1):
    if a + 1 in part2 and part2[a + 1]:
        falta = [c for c in reb1[a] if c not in part2[a + 1]]
        if falta: print(f"{a}: rebaixado(s) da par-1 {falta} fora da par-2 de {a+1} (participantes: {len(part2[a+1])})")
# subiram da par-2 (par-1 do ano seguinte tem clube que não estava na par-1 do ano) x par-2
for a in range(1998, 2026):
    if a in por_ano1 and a + 1 in por_ano1 and a in part2 and part2[a]:
        novos = por_ano1[a + 1] - por_ano1[a]
        fora = [c for c in novos if c not in part2[a]]
        if fora: print(f"{a}->{a+1}: novos na par-1 que não estão na par-2 de {a}: {sorted(fora)}")
        ok = [c for c in novos if c in part2[a]]
        print(f"{a}->{a+1}: subiram (novos na par-1 e na par-2 de {a}): {sorted(ok)}; campeão par-2 {ed[str(a)]['campeao']}")
