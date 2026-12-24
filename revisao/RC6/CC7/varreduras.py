"""RC6 / CC7: varreduras simples no pacote atual (dom-1, guy-1, pur-1).

Uso: python -I revisao/RC6/CC7/varreduras.py dom-1 guy-1 pur-1
Clube contra ele mesmo, jogo repetido (mesmo dia, mesmos clubes), clube com 2 jogos no mesmo dia, vice sem campeão (D-31),
data fora da temporada, nome só com dígitos ou caractere quebrado, ano 0000, mesmo mando duas vezes na mesma fase/grupo
(liga), clube da classificação sem cadastro, clube de jogo sem cadastro.
"""
import csv, sys, collections, re

RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"


def ler(slug, arq):
    with open(f"{RAIZ}\\data\\coleta\\{slug}\\pacote\\{arq}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for slug in sys.argv[1:]:
        P = ler(slug, "partidas"); E = {e["temporada"]: e for e in ler(slug, "edicoes")}
        C = {c["clube"] for c in ler(slug, "clubes")}; CL = ler(slug, "classificacao_final")
        fases = {(f["temporada"], f["fase"]): f for f in ler(slug, "fases")}
        print(f"### {slug}: {len(P)} jogos, {len(E)} edições, {len(C)} clubes")
        out = collections.defaultdict(list)
        dia = collections.Counter(); par = collections.Counter(); mando = collections.Counter()
        for p in P:
            if p["mandante"] == p["visitante"]:
                out["clube contra ele mesmo"].append(p)
            if p["data"]:
                par[(p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"])))] += 1
                dia[(p["data"], p["mandante"])] += 1; dia[(p["data"], p["visitante"])] += 1
                if p["data"].startswith("0000"):
                    out["ano 0000"].append(p)
                e = E.get(p["temporada"])
                if e:
                    a = int(p["data"][:4])
                    if not (int(e["ano_inicio"]) <= a <= int(e["ano_fim"])):
                        out["data fora da temporada"].append(p)
            for k in ("mandante", "visitante"):
                if p[k] not in C:
                    out["clube sem cadastro"].append(p)
            f = fases.get((p["temporada"], p["fase"]))
            if f and f["tipo"] == "liga":
                mando[(p["temporada"], p["fase"], p["grupo"], p["mandante"], p["visitante"])] += 1
        for k, n in par.items():
            if n > 1:
                out["jogo repetido"].append(k)
        for k, n in dia.items():
            if n > 1:
                out["clube com 2 jogos no dia"].append(k)
        for k, n in mando.items():
            if n > 1:
                out["mesmo mando 2x na fase (liga)"].append((k, n))
        for c in C:
            if re.fullmatch(r"[\d\s]+", c) or re.search(r"[\ufffd\x80-\x9f]|&#|Ã.|<|>", c):
                out["nome estranho"].append(c)
        for c in CL:
            if c["clube"] not in C:
                out["classificação sem cadastro"].append((c["temporada"], c["clube"]))
        for t, e in E.items():
            if e["vice"] and not e["campeao"]:
                out["vice sem campeão"].append(t)
        for k in ("clube contra ele mesmo", "jogo repetido", "clube com 2 jogos no dia", "vice sem campeão", "data fora da temporada",
                  "nome estranho", "ano 0000", "clube sem cadastro", "classificação sem cadastro", "mesmo mando 2x na fase (liga)"):
            v = out.get(k, [])
            print(f"  {k}: {len(v)}")
            for x in v[:15]:
                if isinstance(x, dict):
                    print(f"     {x['temporada']} {x['data']} {x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']} ({x['fase']}/{x['grupo']}/{x['rodada']}) {x['observacao'][:80]}")
                else:
                    print(f"     {x}")


if __name__ == "__main__":
    main()
