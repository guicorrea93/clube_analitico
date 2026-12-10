"""RC5/BR1: jogos que sumiram do pacote desde 03/12 (fd10782e) e que o Futebol Nacional tem.
Para cada edição e cada par de clubes (sem mando): se hoje há menos jogos do par que em 03/12 E menos que no FN, lista.
Os nomes do FN são casados como no fn_comparar (mesma data e placar, único). Só leitura.
Uso: python -I revisao/RC5/BR1/sumidos.py"""
import csv, io, json, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
BRB = {"bra-sc-1": "SC", "bra-go-1": "GO"}


def dt(s):
    if not s:
        return None
    if "/" in s:
        d, m, a = s.split("/")
        return f"{a}-{m}-{d}"
    return s[:10]


def placar(p):
    m = re.match(r"\s*(\d+)\s*-\s*(\d+)", p or "")
    return (int(m[1]), int(m[2])) if m else None


def pac(slug, ref=None):
    if ref:
        t = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8")
    else:
        t = (RAIZ / f"data/coleta/{slug}/pacote/partidas.csv").read_text(encoding="utf-8")
    por = defaultdict(list)
    for p in csv.DictReader(io.StringIO(t)):
        por[p["temporada"]].append(p)
    return por


def main(slug):
    if slug in BRB:
        fn = json.loads((RAIZ / "revisao/BRB/fn_jogos.json").read_text(encoding="utf-8"))[BRB[slug]]
    else:
        fn = json.loads((RAIZ / f"revisao/BRA/fn_jogos_{slug}.json").read_text(encoding="utf-8"))
    hoje, antes = pac(slug), pac(slug, "fd10782e")
    vot = defaultdict(Counter)
    for base in (hoje, antes):
        for t, info in fn.items():
            idx = defaultdict(list)
            for p in base.get(t, []):
                if p["gols_mandante"]:
                    idx[(p["data"], int(p["gols_mandante"]), int(p["gols_visitante"]))].append(p)
            cont = Counter((dt(j["data"]), placar(j["placar"])) for j in info["jogos"])
            for j in info["jogos"]:
                pl, d = placar(j["placar"]), dt(j["data"])
                if not pl or not d or cont[(d, pl)] > 1:
                    continue
                c = idx.get((d, pl[0], pl[1]), [])
                if len(c) == 1:
                    vot[j["mandante"]][c[0]["mandante"]] += 1
                    vot[j["visitante"]][c[0]["visitante"]] += 1
    alias = {f: v.most_common(1)[0][0] for f, v in vot.items()}
    out = []
    for t in hoje:
        if t not in fn:
            continue
        cf = Counter(frozenset([alias.get(j["mandante"], j["mandante"]), alias.get(j["visitante"], j["visitante"])]) for j in fn[t]["jogos"]
                     if "Cancelado" not in j.get("nota", ""))
        ch = Counter(frozenset([p["mandante"], p["visitante"]]) for p in hoje[t])
        ca = Counter(frozenset([p["mandante"], p["visitante"]]) for p in antes.get(t, []))
        for par, n in ca.items():
            if ch[par] < n and ch[par] < cf[par]:
                jf = [f'{j["data"]} {j["mandante"]} {j["placar"]} {j["visitante"]} [{j["fase"]}]' for j in fn[t]["jogos"]
                      if frozenset([alias.get(j["mandante"], j["mandante"]), alias.get(j["visitante"], j["visitante"])]) == par]
                jh = [f'{p["data"]} {p["mandante"]} {p["gols_mandante"]}-{p["gols_visitante"]} {p["visitante"]} [{p["fase"]}]' for p in hoje[t]
                      if frozenset([p["mandante"], p["visitante"]]) == par]
                out.append(f"{slug} {t} {' x '.join(sorted(par))}: 03/12 {n}, hoje {ch[par]}, FN {cf[par]}\n    FN: {jf}\n    hoje: {jh}")
    return out


if __name__ == "__main__":
    tudo = []
    for s in sys.argv[1:] or ["bra-rj-1", "bra-rs-1", "bra-pr-1", "bra-mg-1", "bra-sc-1", "bra-go-1"]:
        tudo += main(s)
    (AQUI / "sumidos_saida.txt").write_text("\n".join(tudo) + "\n", encoding="utf-8")
    print("\n".join(tudo))
    print(len(tudo), "pares")
