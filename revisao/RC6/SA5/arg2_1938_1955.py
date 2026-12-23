"""RC6/SA5 (ARG2-012): nos anos dos 5 placares trocados (1938, 1955), a soma dos jogos do pacote atual e a do pacote de
8c2778dd x tabelas_publicadas (por clube: J, V, E, D, GP, GC). Só leitura."""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
ANOS = sys.argv[1:] or ["1938", "1955"]


def ler(arq, ref=None):
    if ref:
        t = subprocess.run(["git", "show", f"{ref}:data/coleta/arg-2/pacote/{arq}.csv"], capture_output=True).stdout.decode()
        return list(csv.DictReader(io.StringIO(t)))
    return list(csv.DictReader(open(f"data/coleta/arg-2/pacote/{arq}.csv", encoding="utf-8")))


def soma(part, ano):
    t = defaultdict(lambda: [0] * 6)
    for p in part:
        if p["temporada"] != ano or not p["gols_mandante"].isdigit() or p["resultado_especial"] in ("abd", "duplicado"):
            continue
        gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        for c, a, b in ((p["mandante"], gm, gv), (p["visitante"], gv, gm)):
            x = t[c]; x[0] += 1; x[4] += a; x[5] += b
            x[1 if a > b else 2 if a == b else 3] += 1
    return t


pub = ler("tabelas_publicadas")
for ano in ANOS:
    for nome, ref in (("8c2778dd", "8c2778dd"), ("atual", None)):
        s = soma(ler("partidas", ref), ano)
        dif = []
        for r in pub:
            if r["temporada"] == ano:
                y = [int(r[k] or 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
                if s[r["clube"]] != y:
                    dif.append(f"{r['clube']} jogos {s[r['clube']]} tabela {y}")
        print(f"{ano} {nome}: {len(dif)} clubes diferentes da tabela publicada" + ("".join("\n   " + d for d in dif)))
