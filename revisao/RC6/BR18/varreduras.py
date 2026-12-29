"""BR18: varreduras simples no pacote (só leitura). uso: python -I varreduras.py <dir_base> <dir_novo> <slug>..."""
import csv, sys, collections, re
sys.stdout.reconfigure(encoding="utf-8")
base, novo, *slugs = sys.argv[1:]
REN = {"Dom Pedro": "Real Brasília"}

def ler(d, s, f):
    with open(f"{d}/{s}/{f}", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))

def dois_no_dia(rows, ren=False):
    c = collections.Counter()
    for r in rows:
        if not r["data"]:
            continue
        for k in ("mandante", "visitante"):
            n = REN.get(r[k], r[k]) if ren else r[k]
            c[(r["data"], n)] += 1
    return {k for k, v in c.items() if v > 1}

for s in slugs:
    p, pb = ler(novo, s, "partidas.csv"), ler(base, s, "partidas.csv")
    ed = ler(novo, s, "edicoes.csv")
    print(f"### {s}: {len(p)} jogos")
    print("  contra ele mesmo:", [r["id"] for r in p if r["mandante"] == r["visitante"]])
    rep = collections.Counter((r["data"], r["mandante"], r["visitante"]) for r in p if r["data"])
    print("  jogo repetido:", [k for k, v in rep.items() if v > 1])
    novos2 = dois_no_dia(p) - dois_no_dia(pb, True)
    print("  2 jogos no mesmo dia (novos):", sorted(novos2), "| total:", len(dois_no_dia(p)))
    print("  vice sem campeão:", [e["temporada"] for e in ed if e["vice"] and not e["campeao"]])
    fora = []
    for r in p:
        if r["data"]:
            e = next((x for x in ed if x["temporada"] == r["temporada"]), None)
            if e and not (int(e["ano_inicio"]) <= int(r["data"][:4]) <= int(e["ano_fim"])):
                fora.append((r["id"], r["data"]))
    print("  data fora de ano_inicio..ano_fim:", fora[:10], len(fora))
    nomes = {r["mandante"] for r in p} | {r["visitante"] for r in p} | {c["clube"] for c in ler(novo, s, "classificacao_final.csv")}
    print("  nome só dígitos / quebrado:", [n for n in nomes if re.fullmatch(r"\d+", n) or re.search(r"[ÃÂ�]", n)])
    print("  ano 0000:", [r["id"] for r in p if r["data"].startswith("0000")])
    textos = [r["observacao"] for r in p] + [e["observacao"] for e in ed] + [c["observacao"] for c in ler(novo, s, "classificacao_final.csv")]
    print("  parêntese aberto nas observações:", sum(1 for t in textos if t.count("(") > t.count(")")))
    print("  caractere quebrado nos textos:", sum(1 for t in textos if re.search(r"Ã[\x80-\xbf§£©ª³º]|�", t)))
