"""RC5 BR2: varreduras simples no pacote (atual ou de 03/12). Só leitura.
Uso: python -I revisao/RC5/BR2/varredura.py [ref|atual]  -> revisao/RC5/BR2/varredura_<ref>.txt
Conta e lista: clube contra ele mesmo; jogo repetido (mesmo dia e clubes); clube com 2 jogos no mesmo dia; quase
repetido (mesmo par e placar a até 3 dias, ou a 1 ano +-3 dias); vice sem campeão; data fora da temporada (larga:
ano_inicio-1 out-dez .. ano_fim+1 jan-jun); nome só de dígitos ou com caractere quebrado; ano 0000."""
import sys, os, collections, re, datetime
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from q import ler
REF = sys.argv[1] if len(sys.argv) > 1 else "atual"
SL = ["bra-ba-1", "bra-ce-1", "bra-al-1", "bra-am-1", "bra-pe-1", "bra-mt-1", "bra-pa-1"]
QUEBRADO = re.compile(r"[�ÃÂ]|Ã|Â|\?\?")


def dt(s):
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


out = []
for slug in SL:
    P = ler(slug, "partidas.csv", REF)
    E = {r["temporada"]: r for r in ler(slug, "edicoes.csv", REF)}
    C = ler(slug, "clubes.csv", REF)
    cnt = collections.Counter(); det = collections.defaultdict(list)
    por_dia = collections.defaultdict(list)
    por_par = collections.defaultdict(list)
    for p in P:
        m, v, d = p["mandante"], p["visitante"], p["data"]
        if m == v:
            cnt["clube x ele mesmo"] += 1; det["clube x ele mesmo"].append(f"{p['temporada']} {d} {m}")
        if d.startswith("0000") or "-00" in d:
            cnt["ano/data 0000"] += 1; det["ano/data 0000"].append(f"{p['temporada']} {d} {m} x {v}")
        if d:
            por_dia[(p["temporada"], d, m)].append(p); por_dia[(p["temporada"], d, v)].append(p)
            e = E.get(p["temporada"])
            if e and e["ano_inicio"]:
                ai, af = int(e["ano_inicio"]), int(e["ano_fim"] or e["ano_inicio"])
                y, mm = int(d[:4]), int(d[5:7])
                if not (ai <= y <= af or (y == ai - 1 and mm >= 10) or (y == af + 1 and mm <= 6)):
                    cnt["data fora da temporada"] += 1; det["data fora da temporada"].append(f"{p['temporada']} {d} {m} x {v}")
        por_par[(p["temporada"], frozenset((m, v)))].append(p)
    for k, ps in por_dia.items():
        if len(ps) > 1:
            ids = sorted({x["id"] for x in ps})
            if len(ids) < 2:
                continue
            mesmos = collections.Counter((x["mandante"], x["visitante"]) for x in ps)
            rep = [x for x, n in mesmos.items() if n > 1]
            tipo = "jogo repetido (mesmo dia e clubes)" if any(frozenset(x) for x in rep) or len({frozenset((x['mandante'], x['visitante'])) for x in ps}) < len(ids) else "clube com 2 jogos no mesmo dia"
            cnt[tipo] += 1
            det[tipo].append(f"{k[0]} {k[1]} {k[2]}: " + " / ".join(f"{x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']} [{x['fase']}]" for x in ps))
    for (t, par), ps in por_par.items():
        ps = [x for x in ps if x["data"] and dt(x["data"])]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                a, b = ps[i], ps[j]
                ga = (a["mandante"], a["gols_mandante"], a["gols_visitante"]); gb = (b["mandante"], b["gols_mandante"], b["gols_visitante"])
                if ga != gb or a["gols_mandante"] == "":
                    continue
                dd = abs((dt(a["data"]) - dt(b["data"])).days)
                if 0 < dd <= 3 or 362 <= dd <= 368:
                    cnt["quase repetido (mesmo par e placar)"] += 1
                    det["quase repetido (mesmo par e placar)"].append(f"{t}: {a['data']} e {b['data']} {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']} [{a['fase']} | {b['fase']}] fontes {a['fonte']}/{b['fonte']}")
    for t, e in E.items():
        if e["vice"] and not e["campeao"]:
            cnt["vice sem campeão"] += 1; det["vice sem campeão"].append(t)
    nomes = {c["clube"] for c in C} | {p["mandante"] for p in P} | {p["visitante"] for p in P}
    for n in nomes:
        if re.fullmatch(r"\d+", n) or QUEBRADO.search(n):
            cnt["nome só dígitos/quebrado"] += 1; det["nome só dígitos/quebrado"].append(n)
    out.append(f"# {slug} ({REF}): " + "; ".join(f"{k} {v}" for k, v in sorted(cnt.items())))
    for k in sorted(det):
        for x in det[k][:60]:
            out.append(f"{slug}\t{k}\t{x}")
with open(os.path.join(AQUI, f"varredura_{REF}.txt"), "w", encoding="utf-8") as h:
    h.write("\n".join(out) + "\n")
print("\n".join(l for l in out if l.startswith("#")))
