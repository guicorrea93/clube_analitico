"""Parte B: pacote da 1ª revisão (16/12) x pacote atual, por edição."""
import sys, collections
from pac import ler, BASE
slug = sys.argv[1]
old, new = BASE[slug], None
def idx(rows, key="temporada"):
    d = collections.defaultdict(list)
    for r in rows: d[r[key]].append(r)
    return d
E0, E1 = {r["temporada"]: r for r in ler(slug,"edicoes",old)}, {r["temporada"]: r for r in ler(slug,"edicoes",new)}
P0, P1 = idx(ler(slug,"partidas",old)), idx(ler(slug,"partidas",new))
C0, C1 = idx(ler(slug,"classificacao_final",old)), idx(ler(slug,"classificacao_final",new))
T0, T1 = idx(ler(slug,"tabelas_publicadas",old)), idx(ler(slug,"tabelas_publicadas",new))
A0, A1 = idx(ler(slug,"artilheiros",old)), idx(ler(slug,"artilheiros",new))
F0, F1 = idx(ler(slug,"fases",old)), idx(ler(slug,"fases",new))
def gols(ps): return sum(int(p["gols_mandante"] or 0)+int(p["gols_visitante"] or 0) for p in ps)
def chave(p): return (p["data"], p["mandante"], p["visitante"])
def par(p): return (p["fase"], frozenset(((p["mandante"], p["gols_mandante"]), (p["visitante"], p["gols_visitante"]))), p["resultado_especial"])
tot = collections.Counter()
for t in sorted(set(E0)|set(E1), key=lambda x: E1.get(x, E0.get(x))["ano_inicio"]):
    e0, e1 = E0.get(t, {}), E1.get(t, {})
    out = []
    for k in ("campeao","vice","formato","num_clubes"):
        if e0.get(k) != e1.get(k): out.append(f"{k}: {e0.get(k)!r} -> {e1.get(k)!r}")
    p0, p1 = P0.get(t, []), P1.get(t, [])
    if len(p0)!=len(p1) or gols(p0)!=gols(p1): out.append(f"jogos {len(p0)}->{len(p1)}, gols {gols(p0)}->{gols(p1)}")
    sd0 = sum(1 for p in p0 if not p["data"]); sd1 = sum(1 for p in p1 if not p["data"])
    if sd0 != sd1: out.append(f"sem data {sd0}->{sd1}"); tot["semdata"] += sd1-sd0
    # datas mudadas (casando por fase+par+placar)
    m0 = collections.defaultdict(list)
    for p in p0: m0[par(p)].append(p)
    md = collections.Counter(); placar = 0; mando = 0; rod = 0; grp = 0; ins = []
    for p in p1:
        l = m0.get(par(p))
        if not l:
            ins.append(p); continue
        q = l.pop(0)
        if q["data"] != p["data"]:
            md["sumiu" if q["data"] and not p["data"] else "nova" if p["data"] and not q["data"] else "trocou"] += 1
        if q["mandante"] != p["mandante"]: mando += 1
        if q["rodada"] != p["rodada"]: rod += 1
        if q["grupo"] != p["grupo"]: grp += 1
    rest = [q for l in m0.values() for q in l]
    # 2ª passada: mesmo par de clubes na mesma fase (placar, especial ou mando mudou)
    det = []
    for p in list(ins):
        for q in rest:
            if q["fase"] == p["fase"] and {q["mandante"], q["visitante"]} == {p["mandante"], p["visitante"]} and (q["data"] == p["data"] or not q["data"] or not p["data"]) and q["rodada"] == p["rodada"]:
                ins.remove(p); rest.remove(q)
                det.append(f"   ~ {q['data']} {q['mandante']} {q['gols_mandante']}-{q['gols_visitante']}{('/'+q['resultado_especial']) if q['resultado_especial'] else ''} {q['visitante']}  ->  {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']}{('/'+p['resultado_especial']) if p['resultado_especial'] else ''} {p['visitante']}")
                if q["data"] != p["data"]: md["sumiu" if not p["data"] else "nova"] += 1
                break
    if det:
        tot["alterados"] += len(det)
        out.append(f"jogos alterados (placar/especial/mando com placar) {len(det)}"); out.extend(d for d in det if "wo AS" not in d and "/wo" not in d)
    if md: out.append("datas " + dict(md).__repr__()); tot.update({"d_"+k: v for k, v in md.items()})
    if rod: out.append(f"rodada mudou {rod}"); tot["rodada"] += rod
    if grp: out.append(f"grupo mudou {grp}"); tot["grupo"] += grp
    if mando: out.append(f"mando invertido {mando}"); tot["mando"] += mando
    if ins or rest:
        out.append(f"jogos só no novo {len(ins)}, só no antigo {len(rest)}")
        for p in ins[:6]: out.append(f"   + {p['fase']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} [{p['fonte']}]")
        for p in rest[:6]: out.append(f"   - {p['fase']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}")
    c0, c1 = C0.get(t, []), C1.get(t, [])
    s0 = [(r["posicao"], r["clube"], r["pontos"], r["situacao"]) for r in c0]
    s1 = [(r["posicao"], r["clube"], r["pontos"], r["situacao"]) for r in c1]
    if s0 != s1:
        ord0 = [r["clube"] for r in c0]; ord1 = [r["clube"] for r in c1]
        if ord0 != ord1: out.append(f"classif ordem mudou ({len(ord0)}->{len(ord1)} clubes)")
        if set(ord0) != set(ord1): out.append(f"   clubes: -{sorted(set(ord0)-set(ord1))} +{sorted(set(ord1)-set(ord0))}")
        r0 = {r["clube"] for r in c0 if r["situacao"] == "rebaixado"}; r1 = {r["clube"] for r in c1 if r["situacao"] == "rebaixado"}
        if r0 != r1: out.append(f"   rebaixados: -{sorted(r0-r1)} +{sorted(r1-r0)}")
        n0 = {(r["clube"], r["pontos"], r["jogos"]) for r in c0}; n1 = {(r["clube"], r["pontos"], r["jogos"]) for r in c1}
        if n0 != n1: out.append(f"   números mudaram: {sorted(n1-n0)[:8]}")
        if ord0 != ord1 and set(ord0) == set(ord1):
            out.append("   " + " | ".join(f"{i+1}:{a}" + (f"->{b}" if a != b else "") for i, (a, b) in enumerate(zip(ord0, ord1)) if a != b))
    t0 = sorted((r["fase"], r["grupo"], r["clube"], r["posicao"], r["pontos"]) for r in T0.get(t, []))
    t1 = sorted((r["fase"], r["grupo"], r["clube"], r["posicao"], r["pontos"]) for r in T1.get(t, []))
    if t0 != t1: out.append(f"tabelas_publicadas mudou ({len(t0)}->{len(t1)} linhas): -{sorted(set(t0)-set(t1))[:4]} +{sorted(set(t1)-set(t0))[:4]}")
    a0 = sorted((r["jogador"], r["gols"]) for r in A0.get(t, [])); a1 = sorted((r["jogador"], r["gols"]) for r in A1.get(t, []))
    if a0 != a1: out.append(f"artilheiros {a0} -> {a1}")
    f0 = [(r["ordem"], r["fase"], r["tipo"], r["num_grupos"]) for r in F0.get(t, [])]; f1 = [(r["ordem"], r["fase"], r["tipo"], r["num_grupos"]) for r in F1.get(t, [])]
    if f0 != f1: out.append(f"fases {f0} -> {f1}")
    if (e0.get("observacao") or "") != (e1.get("observacao") or ""): out.append(f"obs edição: {e1.get('observacao','')[:160]!r}")
    if out:
        print(f"== {t}"); [print("  " + o) for o in out]
print("TOTAIS", dict(tot))
