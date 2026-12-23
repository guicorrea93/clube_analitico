# RC6/OC2: notas de várias linhas quebradas (colchete sem par, nota truncada, texto de nota em gols_texto), 9 ligas, pacote atual x 773deb0b. Só leitura.
import csv, io, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
LIGAS = ["nzl-1", "tah-1", "ncl-1", "fij-1", "png-1", "sol-1", "van-1", "cok-1", "sam-1"]
def ler(slug, rev=None):
    c = f"data/coleta/{slug}/pacote/partidas.csv"
    t = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True).stdout.decode("utf-8-sig") if rev else open(c, encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(t)))
def suspeito(p):
    o, g = p["observacao"], p["gols_texto"]
    m = []
    if o.count("]") > o.count("[") or o.count("[") > o.count("]"):
        m.append("obs com colchete sem par")
    if re.search(r"[,;]\s*$|\b(because|fielded|due|after|to|of|and)\s*$", o):
        m.append("obs truncada")
    if re.search(r"originally|awarded|fielded|ineligible|postpon|abandon|\]", g):
        m.append("texto de nota em gols_texto")
    return m
tot = 0
for s in LIGAS:
    antes = {(p["temporada"], p["mandante"], p["visitante"], p["data"]) for p in ler(s, "773deb0b") if suspeito(p)}
    for p in ler(s):
        m = suspeito(p)
        if m:
            tot += 1
            k = (p["temporada"], p["mandante"], p["visitante"], p["data"])
            print(f"{s} {p['id']} {p['data'] or '(sem data)'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} {p['resultado_especial']} | {', '.join(m)} | {'já em 10/12' if k in antes else 'NOVO'} | gt={p['gols_texto'][:60]!r} obs={p['observacao'][:110]!r}")
print("total", tot)
