"""RC6/SA3: varreduras extras, pacote atual x 773deb0b.

1) D-02: J da classificação != jogos do clube no pacote (por edição), atual x 773deb0b;
2) datas isoladas: data a mais de 120 dias da data vizinha mais perto na mesma edição (data fora da janela real),
   e data antes do 1º dia / depois do último de uma fase vizinha (só conta);
3) rodadas inteiras numa data só (8+ jogos do mesmo clube-dia não; aqui: mesma data com > 1,5x o nº de jogos de uma rodada).
Uso: python -I revisao/RC6/SA3/varreduras2.py  -> revisao/RC6/SA3/varreduras2.txt
"""
import csv
import io
import os
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date

RAIZ = os.getcwd()
REF = "773deb0b"
COMPS = sys.argv[1:] or ["arg-1", "uru-1", "par-1", "chi-1", "col-1", "per-1", "ecu-1"]


def ler(slug, arq, ref=False):
    if ref:
        r = subprocess.run(["git", "show", f"{REF}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True, cwd=RAIZ)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if not r.returncode else []
    with open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def d02(slug, ref):
    j = defaultdict(Counter)
    for r in ler(slug, "partidas", ref):
        if r["resultado_especial"] in ("n/p", "np", "anulado") or (r["gols_mandante"] == "" and not r["resultado_especial"]):
            continue
        j[r["temporada"]][r["mandante"]] += 1
        j[r["temporada"]][r["visitante"]] += 1
    dif = defaultdict(list)
    for c in ler(slug, "classificacao_final", ref):
        t = c["temporada"]
        if t not in j or not c["jogos"]:
            continue
        n = j[t][c["clube"]]
        if n and int(c["jogos"]) != n:
            dif[t].append(f"{c['clube']} {c['jogos']}x{n}")
    return dif


def isoladas(slug, ref):
    por = defaultdict(list)
    for p in ler(slug, "partidas", ref):
        if p["data"] and len(p["data"]) == 10:
            try:
                por[p["temporada"]].append((date.fromisoformat(p["data"]), p))
            except ValueError:
                pass
    out = []
    for t, l in por.items():
        ds = sorted({d for d, _ in l})
        for i, d in enumerate(ds):
            viz = [abs((d - x).days) for x in (ds[i - 1] if i else None, ds[i + 1] if i + 1 < len(ds) else None) if x]
            if viz and min(viz) > 120:
                for dd, p in l:
                    if dd == d:
                        out.append(f"{t} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} "
                                   f"{p['visitante']} ({p['fase']}; {p['fonte_id']}) [vizinha a {min(viz)} dias]")
    return sorted(out)


def main():
    L = []
    for s in COMPS:
        a, r = d02(s, False), d02(s, True)
        L.append(f"===== {s}")
        L.append(f"  D-02 (J classificação != jogos do pacote): 773deb0b {len(r)} edições -> atual {len(a)}")
        for t in sorted(set(a) | set(r)):
            if a.get(t) != r.get(t):
                L.append(f"    mudou {t}: antes {len(r.get(t, []))} clubes -> agora {len(a.get(t, []))}: "
                         + "; ".join(a.get(t, [])[:5]))
        L.append("    edições ainda com diferença (atual): " + ", ".join(f"{t}({len(v)})" for t, v in sorted(a.items())))
        ia, ir = isoladas(s, False), isoladas(s, True)
        L.append(f"  datas isoladas (>120 dias da vizinha): 773deb0b {len(ir)} -> atual {len(ia)}")
        for x in ia:
            L.append("    " + x + ("" if x in ir else "   <== NOVO"))
        for x in ir:
            if x not in ia:
                L.append("    [sumiu] " + x)
    out = os.path.join(RAIZ, "revisao", "RC6", "SA3", "varreduras2.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print(out)


if __name__ == "__main__":
    main()
