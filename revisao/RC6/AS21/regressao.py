# -*- coding: utf-8 -*-
"""RC6/AS21 (cópia do AS12): compara o pacote de dois commits (base x alvo) de uma liga.
Uso: python revisao/RC6/AS21/regressao.py <slug> <base> <alvo>
Só leitura (git show)."""
import csv, io, subprocess, sys
from collections import Counter, defaultdict

slug, base, alvo = sys.argv[1:4]


def ler(commit, arq):
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"],
                       capture_output=True)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


B = {a: ler(base, a) for a in ["edicoes", "partidas", "classificacao_final", "gols", "artilheiros", "clubes", "cartoes", "fases"]}
A = {a: ler(alvo, a) for a in B}

print(f"### {slug}: {base} -> {alvo}")
for a in B:
    print(f"  {a}: {len(B[a])} -> {len(A[a])}")

# edições
eb = {e["temporada"]: e for e in B["edicoes"]}
ea = {e["temporada"]: e for e in A["edicoes"]}
print("\n## edições: campeão/vice/num_clubes/pontos/formato mudados")
for t in sorted(set(eb) | set(ea)):
    x, y = eb.get(t), ea.get(t)
    if not x or not y:
        print("  edição só num lado:", t, bool(x), bool(y)); continue
    for c in ["campeao", "vice", "num_clubes", "pontos_vitoria", "formato", "fontes"]:
        if x[c] != y[c]:
            print(f"  {t} {c}: {x[c]!r} -> {y[c]!r}")

# classificação
def cl(rows):
    d = defaultdict(list)
    for r in rows:
        d[r["temporada"]].append(r)
    return d
cb, ca = cl(B["classificacao_final"]), cl(A["classificacao_final"])
print("\n## classificação mudada")
for t in sorted(set(cb) | set(ca)):
    kb = [(r["posicao"], r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"], r["gols_contra"], r["pontos"], r["ajuste_pontos"], r["situacao"]) for r in cb.get(t, [])]
    ka = [(r["posicao"], r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"], r["gols_contra"], r["pontos"], r["ajuste_pontos"], r["situacao"]) for r in ca.get(t, [])]
    if kb != ka:
        print(f"  {t}:")
        for r in set(kb) - set(ka): print("    -", r)
        for r in set(ka) - set(kb): print("    +", r)
    ob = [r["observacao"] for r in cb.get(t, [])]
    oa = [r["observacao"] for r in ca.get(t, [])]
    if ob != oa and kb == ka:
        print(f"  {t}: só observação mudou")

# partidas
pb = {p["id"]: p for p in B["partidas"]}
pa = {p["id"]: p for p in A["partidas"]}
so_b = sorted(set(pb) - set(pa)); so_a = sorted(set(pa) - set(pb))
print(f"\n## partidas: ids sumidos {len(so_b)}, ids novos {len(so_a)}")
for i in so_b[:30]:
    p = pb[i]; print("   sumiu", i, p["data"], p["mandante"], p["gols_mandante"], "x", p["gols_visitante"], p["visitante"])
for i in so_a[:30]:
    p = pa[i]; print("   novo ", i, p["data"], p["mandante"], p["gols_mandante"], "x", p["gols_visitante"], p["visitante"], "|", p["fonte"])
mud = Counter(); exemplos = defaultdict(list)
campos = [c for c in (B["partidas"][0].keys() if B["partidas"] else []) if c != "id"]
for i in set(pb) & set(pa):
    for c in campos:
        if pb[i].get(c, "") != pa[i].get(c, ""):
            mud[c] += 1
            exemplos[c].append(i)
print("  campos mudados nos ids comuns:")
for c, n in mud.most_common():
    ex = sorted(exemplos[c])[:3]
    print(f"   {c}: {n}   ex: " + "; ".join(f"{i}: {pb[i].get(c,'')[:60]!r} -> {pa[i].get(c,'')[:60]!r}" for i in ex))
# mudança de identidade do jogo (clubes trocados) num mesmo id
troca = [i for i in set(pb) & set(pa) if {pb[i]["mandante"], pb[i]["visitante"]} != {pa[i]["mandante"], pa[i]["visitante"]}]
print("  ids que mudaram de jogo (clubes diferentes):", len(troca), sorted(troca)[:10])
inv = [i for i in set(pb) & set(pa) if pb[i]["mandante"] == pa[i]["visitante"] and pb[i]["visitante"] == pa[i]["mandante"]]
print("  mandos invertidos:", len(inv))
for i in sorted(inv):
    print("   ", i, pb[i]["data"], pb[i]["mandante"], pb[i]["gols_mandante"], "x", pb[i]["gols_visitante"], pb[i]["visitante"], "->", pa[i]["data"], pa[i]["mandante"], pa[i]["gols_mandante"], "x", pa[i]["gols_visitante"], pa[i]["visitante"])
plac = [i for i in set(pb) & set(pa) if i not in inv and (pb[i]["gols_mandante"], pb[i]["gols_visitante"]) != (pa[i]["gols_mandante"], pa[i]["gols_visitante"])]
print("  placares mudados (sem inversão):", len(plac))
for i in sorted(plac):
    print("   ", i, pb[i]["mandante"], pb[i]["gols_mandante"], "x", pb[i]["gols_visitante"], pb[i]["visitante"], "->", pa[i]["gols_mandante"], "x", pa[i]["gols_visitante"])
dt_sumiu = [i for i in set(pb) & set(pa) if pb[i]["data"] and not pa[i]["data"]]
dt_mud = [i for i in set(pb) & set(pa) if pb[i]["data"] and pa[i]["data"] and pb[i]["data"] != pa[i]["data"]]
dt_nova = [i for i in set(pb) & set(pa) if not pb[i]["data"] and pa[i]["data"]]
print(f"  datas: perderam {len(dt_sumiu)}, mudaram {len(dt_mud)}, ganharam {len(dt_nova)}")
for i in sorted(dt_mud)[:40]:
    print("    mudou", i, pb[i]["data"], "->", pa[i]["data"], pa[i]["mandante"], "x", pa[i]["visitante"])
por_t = Counter(pa[i]["temporada"] for i in dt_sumiu)
print("    perderam por temporada:", dict(por_t))

# por edição: jogos, gols, autores, datas vazias
print("\n## por edição: jogos | gols | gols com autor | datas vazias | hora | estadio | publico (base -> alvo)")
def resumo(P, G):
    r = defaultdict(lambda: Counter())
    for p in P:
        t = p["temporada"]; r[t]["jogos"] += 1
        try: r[t]["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError: pass
        r[t]["semdata"] += (p["data"] == "")
        r[t]["hora"] += (p["hora"] != "")
        r[t]["estadio"] += (p["estadio"] != "")
        r[t]["publico"] += (p["publico"] != "")
    tid = {p["id"]: p["temporada"] for p in P}
    for g in G:
        t = tid.get(g["partida_id"])
        if t: r[t]["autor"] += (g["jogador"] != "")
    return r
rb, ra = resumo(B["partidas"], B["gols"]), resumo(A["partidas"], A["gols"])
for t in sorted(set(rb) | set(ra) | set(eb)):
    x, y = rb.get(t, Counter()), ra.get(t, Counter())
    if x != y:
        print(f"  {t}: " + " | ".join(f"{k} {x[k]}->{y[k]}" for k in ["jogos", "gols", "autor", "semdata", "hora", "estadio", "publico"] if x[k] != y[k]))

# artilheiros
ab = {(a["temporada"], a["jogador"]): a for a in B["artilheiros"]}
aa = {(a["temporada"], a["jogador"]): a for a in A["artilheiros"]}
print("\n## artilheiros")
for k in sorted(set(ab) - set(aa)): print("  -", k, ab[k]["gols"])
for k in sorted(set(aa) - set(ab)): print("  +", k, aa[k]["clube"], aa[k]["gols"], "|", aa[k]["fonte"])
for k in sorted(set(aa) & set(ab)):
    if ab[k] != aa[k]: print("  ~", k, ab[k], "->", aa[k])

# clubes
kb = {c["clube"]: c for c in B["clubes"]}; ka = {c["clube"]: c for c in A["clubes"]}
print("\n## clubes: sumidos", sorted(set(kb) - set(ka)), "novos", sorted(set(ka) - set(kb)))
for c in sorted(set(kb) & set(ka)):
    if kb[c] != ka[c]:
        for f in kb[c]:
            if kb[c][f] != ka[c][f]: print("  ~", c, f, kb[c][f][:120], "->", ka[c][f][:120])
fb = [tuple(r.values()) for r in B["fases"]]; fa = [tuple(r.values()) for r in A["fases"]]
if fb != fa:
    print("\n## fases mudadas")
    for r in set(fb) - set(fa): print("  -", r)
    for r in set(fa) - set(fb): print("  +", r)
print(f"\n## cartões {len(B['cartoes'])} -> {len(A['cartoes'])}")
