"""Parte B: pacote de 16/12 (1ª revisão) x pacote atual, por edição; varreduras simples; D-228.
Uso: python regressao.py <slug>  (só leitura; saída em regressao_<slug>.txt)"""
import sys, re
from collections import defaultdict, Counter
from pk import pac, OLD
S = sys.argv[1]
out = open(f"regressao_{S}.txt", "w", encoding="utf-8")
def p(*a): print(*a, file=out)
def resumo(c):
    E = {r["temporada"]: r for r in pac(S, "edicoes", c)}
    P = pac(S, "partidas", c); C = pac(S, "classificacao_final", c)
    d = {}
    for t, e in E.items():
        js = [r for r in P if r["temporada"] == t]
        cs = sorted([r for r in C if r["temporada"] == t], key=lambda r: int(r["posicao"] or 999))
        gols = sum(int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0) for r in js)
        a0, a1 = int(e["ano_inicio"]), int(e["ano_fim"])
        fora = [r for r in js if r["data"] and not (f"{a0}-01-01" <= r["data"] <= f"{a1+1}-06-30")]
        d[t] = dict(campeao=e["campeao"], vice=e["vice"], terceiro=cs[2]["clube"] if len(cs) > 2 else "",
                    jogos=len(js), gols=gols, ncl=len(cs), sem_data=sum(1 for r in js if not r["data"]),
                    fora=len(fora), rebaixados=tuple(sorted(r["clube"] for r in cs if r["situacao"] == "rebaixado")),
                    ordem=tuple(r["clube"] for r in cs), clubes=frozenset(x for r in js for x in (r["mandante"], r["visitante"])))
    return d, P, C
a, Pa, Ca = resumo(None)
b, Pb, Cb = resumo(OLD[S])
p(f"== {S}: edições antes {len(b)}, agora {len(a)}; jogos antes {len(Pb)}, agora {len(Pa)}")
p("edições só antes:", sorted(set(b) - set(a)), "| só agora:", sorted(set(a) - set(b)))
for t in sorted(set(a) & set(b)):
    x, y = b[t], a[t]
    dif = []
    for k in ("campeao", "vice", "terceiro", "jogos", "gols", "ncl", "sem_data", "fora", "rebaixados"):
        if x[k] != y[k]: dif.append(f"{k}: {x[k]} -> {y[k]}")
    if x["ordem"] != y["ordem"] and x["terceiro"] == y["terceiro"]: dif.append("ordem da classificação mudou")
    if x["clubes"] != y["clubes"]:
        dif.append(f"clubes nos jogos: sumiram {sorted(x['clubes'] - y['clubes'])} novos {sorted(y['clubes'] - x['clubes'])}")
    if dif: p(f"[{t}] " + " | ".join(dif))
# jogos: casar por temporada+data+mandante+visitante; contar mudanças de data, placar, rodada, mando
def chave(r): return (r["temporada"], r["fonte_id"].split()[0]) if r["fonte_id"] else (r["temporada"], r["id"])
ib = {chave(r): r for r in Pb}; ia = {chave(r): r for r in Pa}
mud = Counter(); ex = defaultdict(list)
for k in set(ib) & set(ia):
    x, y = ib[k], ia[k]
    for c in ("data", "rodada", "mandante", "gols_mandante", "gols_visitante", "resultado_especial", "fase", "grupo"):
        if x[c] != y[c]:
            mud[c] += 1
            if len(ex[c]) < 400: ex[c].append(f"{x['temporada']} {x['mandante']} x {x['visitante']}: {c} {x[c]!r} -> {y[c]!r} | obs: {y['observacao'][:90]}")
p("\njogos casados por fonte_id:", len(set(ib) & set(ia)), "| só antes:", len(set(ib) - set(ia)), "| só agora:", len(set(ia) - set(ib)))
for k in sorted(set(ib) - set(ia), key=str): p("  SÓ ANTES", k, ib[k]["mandante"], ib[k]["visitante"])
for k in sorted(set(ia) - set(ib), key=str): p("  SÓ AGORA", k, ia[k]["mandante"], ia[k]["visitante"])
p("mudanças por campo:", dict(mud))
for c, l in ex.items():
    if c == "data": continue
    p(f"\n-- {c} ({mud[c]})"); [p("  " + s) for s in l]
# datas: classificar a mudança
cl = Counter(); exd = defaultdict(list)
for k in set(ib) & set(ia):
    x, y = ib[k], ia[k]
    if x["data"] == y["data"]: continue
    o = y["observacao"]
    if "data entre" in o: tipo = "D-228 sem data" if not y["data"] else "D-228 com dia de outra fonte"
    elif not y["data"]: tipo = "ficou sem data (outro motivo)"
    elif not x["data"]: tipo = "ganhou data"
    else: tipo = "data trocada"
    cl[tipo] += 1
    exd[tipo].append(f"{x['temporada']} {x['mandante']} x {x['visitante']} r{y['rodada']}: {x['data']!r} -> {y['data']!r} [{y['fonte_id']}] | {o[:120]}")
p("\n-- datas mudadas:", dict(cl))
for t, l in exd.items():
    p(f"\n  [{t}] {len(l)}")
    for s in sorted(l)[:400]: p("   " + s)
# D-228 no pacote atual
d228 = [r for r in Pa if "data entre" in r["observacao"]]
p(f"\n-- D-228 no pacote atual: {len(d228)} jogos com 'data entre'; com data {sum(1 for r in d228 if r['data'])}; sem data {sum(1 for r in d228 if not r['data'])}")
for r in d228:
    if r["data"]: p(f"   COM DATA {r['temporada']} {r['data']} {r['mandante']} x {r['visitante']} [{r['fonte_id']}] | {r['observacao'][:150]}")
# varreduras simples
p("\n-- varreduras no pacote atual")
for r in Pa:
    if r["mandante"] == r["visitante"]: p("  contra ele mesmo:", r["id"])
dd = Counter((r["temporada"], r["data"], frozenset((r["mandante"], r["visitante"]))) for r in Pa if r["data"])
for k, n in dd.items():
    if n > 1: p("  jogo repetido:", k[0], k[1], sorted(k[2]))
dc = Counter((r["data"], x) for r in Pa if r["data"] for x in (r["mandante"], r["visitante"]))
for k, n in dc.items():
    if n > 1: p("  2 jogos no mesmo dia:", k)
for t, e in {r["temporada"]: r for r in pac(S, "edicoes")}.items():
    if e["vice"] and not e["campeao"]: p("  vice sem campeão:", t)
    if "0000" in t: p("  ano 0000:", t)
for r in pac(S, "clubes"):
    if re.fullmatch(r"[\d\s]+", r["clube"]) or "�" in r["clube"] or "Ã" in r["clube"]: p("  nome estranho:", r["clube"])
for r in Pa:
    for x in (r["mandante"], r["visitante"]):
        if re.fullmatch(r"[\d\s]+", x) or "�" in x or "Ã" in x: p("  nome estranho no jogo:", r["id"], x)
cb = {r["clube"] for r in pac(S, "clubes", OLD[S])}; ca = {r["clube"] for r in pac(S, "clubes")}
p("\nclubes sumidos:", sorted(cb - ca), "| novos:", sorted(ca - cb))
out.close()
