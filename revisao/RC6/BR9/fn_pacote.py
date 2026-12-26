"""RC6/BR9 (cópia do de BR4): cópia de revisao/BRA/fn_comparar.py que lê o PACOTE (atual, ou --ref=<commit>) no lugar do banco.
Compara os jogos do banco (só leitura) com os do Futebol Nacional (fn_jogos_<slug>.json), edição a edição.
Casa os nomes aprendendo com os jogos de mesma data e placar; depois casa cada jogo por data + clubes (ou clubes + placar
com a data diferente). Grava revisao/BRA/fn_comparar_<slug>.txt (resumo por edição) e fn_diferencas_<slug>.csv.
Uso: python -I revisao/BRA/fn_comparar.py <slug> [...]"""
import csv, json, re, sqlite3, sys, unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
SUF = ""
INVALIDAS = []


def k(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


def dt(s):
    if not s:
        return None
    try:
        if "/" in s:
            d, m, a = s.split("/")
            return date(int(a), int(m), int(d))
        a, m, d = s[:10].split("-")
        return date(int(a), int(m), int(d))
    except ValueError:
        INVALIDAS.append(s)
        return None


def placar(p):
    m = re.match(r"\s*(\d+)\s*-\s*(\d+)", p or "")
    return (int(m[1]), int(m[2])) if m else None


def main(slug, ref=None):
    import subprocess, io
    BRB = {"bra-sc-1": "SC", "bra-go-1": "GO"}
    if slug in BRB:
        fn = json.loads((RAIZ / "revisao/BRB/fn_jogos.json").read_text(encoding="utf-8"))[BRB[slug]]
    else:
        fn = json.loads((RAIZ / f"revisao/BRA/fn_jogos_{slug}.json").read_text(encoding="utf-8"))
    if ref:
        t = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8")
        rows = list(csv.DictReader(io.StringIO(t)))
    else:
        with open(RAIZ / f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
    ordem = []
    nossos = {}
    for p in rows:
        t = p["temporada"]
        if t not in nossos:
            nossos[t] = []; ordem.append(t)
        nossos[t].append(dict(data=dt(p["data"]), m=p["mandante"], v=p["visitante"], gm=int(p["gols_mandante"]) if p["gols_mandante"] else None,
                              gv=int(p["gols_visitante"]) if p["gols_visitante"] else None, esp=p["resultado_especial"], fase=p["fase"]))
    eds = [(t, t) for t in ordem]
    # 1) aprender nomes: mesma data e mesmo placar, único na edição
    vot = defaultdict(Counter)
    for t, info in fn.items():
        if t not in nossos:
            continue
        idx = defaultdict(list)
        for j in nossos[t]:
            idx[(j["data"], j["gm"], j["gv"])].append(j)
        cont = Counter((dt(j["data"]), placar(j["placar"])) for j in info["jogos"])
        for j in info["jogos"]:
            p = placar(j["placar"]); d = dt(j["data"])
            if not p or not d or cont[(d, p)] > 1:
                continue
            cand = idx.get((d, p[0], p[1]), [])
            if len(cand) == 1:
                vot[j["mandante"]][cand[0]["m"]] += 1
                vot[j["visitante"]][cand[0]["v"]] += 1
    alias = {f: v.most_common(1)[0][0] for f, v in vot.items()}
    linhas, difs = [], []
    tot = Counter()
    for eid, t in eds:
        info = fn.get(t)
        ns = nossos[t]
        if not info:
            linhas.append(f"{t}\tnossos={len(ns)}\tFN=sem edição")
            continue
        fj = info["jogos"]
        usados = set()
        ok = placar_dif = data_dif = so_fn = 0
        for j in fj:
            a, b = alias.get(j["mandante"], j["mandante"]), alias.get(j["visitante"], j["visitante"])
            d, p = dt(j["data"]), placar(j["placar"])
            best = None
            for i, x in enumerate(ns):
                if i in usados:
                    continue
                if {x["m"], x["v"]} == {a, b}:
                    dd = abs((x["data"] - d).days) if (x["data"] and d) else 999
                    inv = x["m"] != a
                    xp = (x["gv"], x["gm"]) if inv else (x["gm"], x["gv"])
                    score = (0 if dd == 0 else 1 if dd <= 3 else 2) * 2 + (0 if xp == p else 1)
                    if dd > 40 and xp != p:
                        continue
                    if best is None or score < best[0]:
                        best = (score, i, dd, xp)
            if best is None:
                so_fn += 1
                difs.append(dict(temporada=t, tipo="só no FN", data=j["data"], fn=f'{j["mandante"]} {j["placar"]} {j["visitante"]}', nosso="", fase_fn=j["fase"], nota=j.get("nota", "")[:80]))
                continue
            _, i, dd, xp = best
            usados.add(i)
            x = ns[i]
            if xp != p:
                placar_dif += 1
                difs.append(dict(temporada=t, tipo="placar", data=j["data"], fn=f'{j["mandante"]} {j["placar"]} {j["visitante"]}', nosso=f'{x["data"]} {x["m"]} {x["gm"]}-{x["gv"]} {x["v"]} {x["esp"]}', fase_fn=j["fase"], nota=j.get("nota", "")[:80]))
            elif dd:
                data_dif += 1
                difs.append(dict(temporada=t, tipo=f"data ({dd} d)", data=j["data"], fn=f'{j["mandante"]} {j["placar"]} {j["visitante"]}', nosso=f'{x["data"]} {x["m"]} {x["gm"]}-{x["gv"]} {x["v"]}', fase_fn=j["fase"], nota=""))
            else:
                ok += 1
        so_nosso = [ns[i] for i in range(len(ns)) if i not in usados]
        for x in so_nosso:
            difs.append(dict(temporada=t, tipo="só no banco", data=str(x["data"]), fn="", nosso=f'{x["m"]} {x["gm"]}-{x["gv"]} {x["v"]} [{x["fase"]}] {x["esp"]}', fase_fn="", nota=""))
        tot.update(nossos=len(ns), fn=len(fj), ok=ok, placar=placar_dif, data=data_dif, so_fn=so_fn, so_nosso=len(so_nosso))
        linhas.append(f"{t}\tnossos={len(ns)}\tFN={len(fj)}({info['jogos_registrados']})\tiguais={ok}\tplacar≠={placar_dif}\tdata≠={data_dif}\tsó_FN={so_fn}\tsó_banco={len(so_nosso)}")
    (AQUI / f"fn_comparar_{slug}{SUF}.txt").write_text("\n".join(linhas) + "\n\nTOTAL " + str(dict(tot)) + "\n\nALIASES\n" + "\n".join(f"{a} -> {b}" for a, b in sorted(alias.items())), encoding="utf-8")
    with open(AQUI / f"fn_diferencas_{slug}{SUF}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["temporada", "tipo", "data", "fn", "nosso", "fase_fn", "nota"])
        w.writeheader(); w.writerows(difs)
    print(slug, dict(tot), "datas inválidas:", INVALIDAS)


if __name__ == "__main__":
    args = sys.argv[1:]
    ref = None
    if args and args[0].startswith("--ref="):
        ref = args.pop(0)[6:]
        SUF = "_" + ref
    for s in args:
        main(s, ref)
