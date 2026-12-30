"""BR25: para cada um dos 72 terceiros que mudam contra o site, as fases da edição (ordem da 1ª data, nº de clubes e jogos)
e a campanha dos dois clubes (o 3º do site e o 3º novo) em cada fase, no f0a64d701. Saída: fases_dos_dois.txt."""
import csv, io, subprocess, re
from collections import defaultdict
NOVO = "f0a64d701"
def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
lista = open("revisao/RC6/BR25/terceiros.txt", encoding="utf-8").read().split("LISTA: ")[1].strip().split("; ")
cache = {}
out = open("revisao/RC6/BR25/fases_dos_dois.txt", "w", encoding="utf-8")
for item in lista:
    m = re.match(r"(\w\w) (\d{4}) (.+) -> (.+)$", item)
    uf, ano, velho, novo = m.groups()
    s = f"bra-{uf.lower()}-1"
    if s not in cache:
        cache[s] = show(NOVO, f"data/coleta/{s}/pacote/partidas.csv")
    ps = [p for p in cache[s] if p["temporada"] == ano]
    fases = {}
    for p in ps:
        k = (p["fase"], p["grupo"])
        f = fases.setdefault(k, {"d": p["data"] or "9999", "cl": set(), "j": 0})
        f["d"] = min(f["d"], p["data"] or "9999"); f["cl"].update((p["mandante"], p["visitante"])); f["j"] += 1
    out.write(f"== {item}\n")
    for k, f in sorted(fases.items(), key=lambda x: x[1]["d"]):
        linha = f"   {f['d']} {k[0]}{'/' + k[1] if k[1] else ''}: {len(f['cl'])} clubes, {f['j']} jogos"
        for c in (novo, velho):
            if c in f["cl"]:
                j = v = e = gp = gc = 0
                for p in ps:
                    if (p["fase"], p["grupo"]) != k or c not in (p["mandante"], p["visitante"]): continue
                    if not p["gols_mandante"]: continue
                    j += 1
                    a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
                    if p["visitante"] == c: a, b = b, a
                    gp += a; gc += b; v += a > b; e += a == b
                linha += f" | {c}: {j} J {v} V {e} E {gp}-{gc}"
        out.write(linha + "\n")
out.close()
