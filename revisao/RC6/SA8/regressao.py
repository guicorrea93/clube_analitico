# Regressão SA8 (Peru): pacote do commit atual x 06582ab0. Uso: python -I regressao.py <SCRATCH/RC6/SA8>
import csv, sys, os
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
R = sys.argv[1]
SLUGS = ["per-1", "per-2", "per-3", "per-copa-liga", "per-copa-bicentenario", "per-supercopa", "per-torneo-inca"]

def ler(t, s, f):
    p = os.path.join(R, t, s, f)
    if not os.path.exists(p):
        return []
    return list(csv.DictReader(open(p, encoding="utf-8")))

def chave(p):
    return (p["temporada"], p["fase"], p["mandante"], p["visitante"], p["data"])

for s in SLUGS:
    print("=" * 30, s)
    eb, ea = {e["temporada"]: e for e in ler("base", s, "edicoes.csv")}, {e["temporada"]: e for e in ler("atual", s, "edicoes.csv")}
    for t in sorted(set(eb) | set(ea)):
        b, a = eb.get(t), ea.get(t)
        if not b or not a:
            print("EDICAO", t, "só base" if b else "só atual")
            continue
        for k in ("campeao", "vice", "num_clubes", "pontos_vitoria", "formato"):
            if b[k] != a[k]:
                print(f"ED {t} {k}: {b[k]!r} -> {a[k]!r}")
    cb, ca = defaultdict(list), defaultdict(list)
    for r in ler("base", s, "classificacao_final.csv"): cb[r["temporada"]].append(r)
    for r in ler("atual", s, "classificacao_final.csv"): ca[r["temporada"]].append(r)
    for t in sorted(set(cb) | set(ca)):
        B = {r["clube"]: r for r in cb[t]}; A = {r["clube"]: r for r in ca[t]}
        if len(B) != len(A): print(f"CL {t} linhas {len(B)} -> {len(A)}")
        for c in sorted(set(B) | set(A)):
            b, a = B.get(c), A.get(c)
            if not b or not a:
                print(f"CL {t} {c}: {'some' if b else 'novo'} ({(b or a)['posicao']} {(b or a)['situacao']})"); continue
            dif = [k for k in ("posicao", "situacao", "pontos", "ajuste_pontos", "jogos") if b[k] != a[k]]
            if dif and ("situacao" in dif or "posicao" in dif and int(b["posicao"] or 0) <= 3 or int(a["posicao"] or 0) <= 3 and "posicao" in dif):
                print(f"CL {t} {c}: " + "; ".join(f"{k} {b[k]}->{a[k]}" for k in dif))
    # partidas
    pb, pa = ler("base", s, "partidas.csv"), ler("atual", s, "partidas.csv")
    ib, ia = {p["id"]: p for p in pb}, {p["id"]: p for p in pa}
    nb, na = Counter(p["temporada"] for p in pb), Counter(p["temporada"] for p in pa)
    for t in sorted(set(nb) | set(na)):
        if nb[t] != na[t]: print(f"JOGOS {t}: {nb[t]} -> {na[t]}")
    mud_jogo, perdeu_data, ganhou_data, mud_data, mud_placar, mud_esp = [], [], [], [], [], []
    for i in sorted(set(ib) & set(ia)):
        b, a = ib[i], ia[i]
        if {b["mandante"], b["visitante"]} != {a["mandante"], a["visitante"]} or b["temporada"] != a["temporada"]:
            mud_jogo.append(i)
        if b["data"] and not a["data"]: perdeu_data.append(i)
        elif a["data"] and not b["data"]: ganhou_data.append(i)
        elif a["data"] != b["data"]: mud_data.append(i)
        if (b["gols_mandante"], b["gols_visitante"]) != (a["gols_mandante"], a["gols_visitante"]) and {b["mandante"], b["visitante"]} == {a["mandante"], a["visitante"]}:
            if not (b["mandante"] == a["visitante"] and (b["gols_mandante"], b["gols_visitante"]) == (a["gols_visitante"], a["gols_mandante"])):
                mud_placar.append(i)
        if b["resultado_especial"] != a["resultado_especial"]: mud_esp.append(i)
    so_b = sorted(set(ib) - set(ia)); so_a = sorted(set(ia) - set(ib))
    print(f"ids só base {len(so_b)}; só atual {len(so_a)}; mudou de jogo {len(mud_jogo)}; perdeu data {len(perdeu_data)}; ganhou {len(ganhou_data)}; data trocada {len(mud_data)}; placar {len(mud_placar)}; especial {len(mud_esp)}")
    def fmt(p): return f"{p['id']} {p['data']} {p['fase']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} {p['resultado_especial']}"
    # jogos (por conteúdo) que sumiram
    kb = Counter((p["temporada"], frozenset((p["mandante"], p["visitante"])), p["gols_mandante"] + "-" + p["gols_visitante"]) for p in pb)
    ka = Counter((p["temporada"], frozenset((p["mandante"], p["visitante"])), p["gols_mandante"] + "-" + p["gols_visitante"]) for p in pa)
    kb2 = Counter((p["temporada"], frozenset((p["mandante"], p["visitante"]))) for p in pb)
    ka2 = Counter((p["temporada"], frozenset((p["mandante"], p["visitante"]))) for p in pa)
    sumiu = [k for k in kb2 if ka2[k] < kb2[k]]
    print(f"pares (temporada, clubes) com menos jogos no atual: {len(sumiu)}")
    for k in sumiu[:40]:
        print("   SUMIU?", k[0], " x ".join(sorted(k[1])), kb2[k], "->", ka2[k])
    for nome, lst in (("MUDOU_JOGO", mud_jogo), ("PERDEU_DATA", perdeu_data), ("DATA", mud_data), ("PLACAR", mud_placar), ("ESPECIAL", mud_esp)):
        for i in lst[:25]:
            print(f"   {nome}: {fmt(ib[i])}  =>  {fmt(ia[i])}")
        if len(lst) > 25: print(f"   ... +{len(lst)-25}")
    for i in so_b[:15]: print("   SO_BASE", fmt(ib[i]))
    for i in so_a[:15]: print("   SO_ATUAL", fmt(ia[i]))
    # 2 jogos no mesmo dia (novos)
    def dois(ps):
        c = Counter()
        for p in ps:
            if p["data"]:
                c[(p["data"], p["mandante"])] += 1; c[(p["data"], p["visitante"])] += 1
        return {k for k, v in c.items() if v > 1}
    nv = dois(pa) - dois(pb)
    print(f"clube 2 jogos no mesmo dia: base {len(dois(pb))}, atual {len(dois(pa))}, novos {len(nv)}", sorted(nv)[:20])
    # varreduras
    for p in pa:
        if p["mandante"] == p["visitante"]: print("   CONTRA ELE MESMO", fmt(p))
    rep = Counter((p["data"], p["mandante"], p["visitante"]) for p in pa if p["data"])
    for k, v in rep.items():
        if v > 1: print("   REPETIDO", k)
    # vice sem campeão
    for t, e in ea.items():
        if e["vice"] and not e["campeao"]: print("   VICE SEM CAMPEAO", t)
    # data fora da temporada
    for p in pa:
        if p["data"] and not (int(p["temporada"][:4]) - 1 <= int(p["data"][:4]) <= int(p["temporada"][-4:]) + 1):
            print("   DATA FORA", fmt(p))
    # gols
    gb, ga = ler("base", s, "gols.csv"), ler("atual", s, "gols.csv")
    print(f"gols base {len(gb)} atual {len(ga)}; com '_' no atual: {sum('_' in g['jogador'] for g in ga)}")
    ab, aa = ler("base", s, "artilheiros.csv"), ler("atual", s, "artilheiros.csv")
    sb = {(a["temporada"], a["jogador"], a["clube"], a["gols"]) for a in ab}; sa = {(a["temporada"], a["jogador"], a["clube"], a["gols"]) for a in aa}
    for x in sorted(sb - sa): print("   ART saiu", x)
    for x in sorted(sa - sb): print("   ART entrou", x)
    clb, cla = {c["clube"] for c in ler("base", s, "clubes.csv")}, {c["clube"] for c in ler("atual", s, "clubes.csv")}
    print("clubes saíram:", sorted(clb - cla)); print("clubes entraram:", sorted(cla - clb))
