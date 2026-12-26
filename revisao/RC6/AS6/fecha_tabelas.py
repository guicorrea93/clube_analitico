"""AS6 (RC6): os jogos de 1951 a 1993 do pacote chn-1 (commit f4b32e486) fecham as tabelas publicadas (RSSSF)?

Para cada (temporada, fase, grupo) com jogos, refaz J V E D GP GC de cada clube e compara com tabelas_publicadas.csv
do mesmo grupo. Também procura os mesmos pares em outro grupo da edição (resultado levado) e jogos repetidos.
Uso: python -I revisao/RC6/AS6/fecha_tabelas.py > revisao/RC6/AS6/fecha_tabelas.txt
"""
import csv
import io
import subprocess
import sys
from collections import Counter, defaultdict

C = "f4b32e486"
P = "data/coleta/chn-1/pacote/"


def ler(arq):
    txt = subprocess.run(["git", "show", f"{C}:{P}{arq}"], capture_output=True, check=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(txt)))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    pa = [r for r in ler("partidas.csv") if r["temporada"] < "1994"]
    tp = [r for r in ler("tabelas_publicadas.csv") if r["temporada"] < "1994"]
    tab = defaultdict(dict)
    for r in tp:
        tab[(r["temporada"], r["fase"], r["grupo"])][r["clube"]] = r
    calc = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0, 0, 0]))
    pares = defaultdict(list)
    for r in pa:
        k = (r["temporada"], r["fase"], r["grupo"])
        gm, gv = int(r["gols_mandante"]), int(r["gols_visitante"])
        for c, a, b in ((r["mandante"], gm, gv), (r["visitante"], gv, gm)):
            x = calc[k][c]
            x[0] += 1
            x[1 if a > b else 2 if a == b else 3] += 1
            x[4] += a
            x[5] += b
        pares[(r["temporada"], frozenset((r["mandante"], r["visitante"])))].append((r["id"], r["grupo"], gm, gv, r["mandante"], r["fonte"]))
    tot = Counter()
    for k in sorted(calc):
        t = tab.get(k)
        if not t:
            print("SEM TABELA PUBLICADA para", k, "jogos:", sum(v[0] for v in calc[k].values()) // 2)
            continue
        dif = []
        for c, v in calc[k].items():
            p = t.get(c)
            if not p:
                dif.append(f"{c} fora da tabela {v}")
                continue
            pv = [int(p[x]) if p[x] else None for x in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
            if pv != v:
                dif.append(f"{c}: jogos {v} x tabela {pv}")
        falta = [c for c in t if c not in calc[k]]
        if falta:
            dif.append(f"na tabela sem jogos: {falta}")
        tot["grupos"] += 1
        if dif:
            tot["diverge"] += 1
            print("DIVERGE", k, "|", "; ".join(dif))
        else:
            tot["fecha"] += 1
            print("fecha", k, len(calc[k]), "clubes")
    print("\n== pares repetidos na mesma edição ==")
    for (t, par), v in sorted(pares.items(), key=lambda x: x[0][0]):
        if len(v) > 1:
            print(t, sorted(par), v)
    print("\n== tabelas publicadas sem jogos (grupo) ==")
    for k in sorted(tab):
        if k not in calc:
            print(k, len(tab[k]), "linhas")
    print(tot)


if __name__ == "__main__":
    main()
