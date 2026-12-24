# RC6/OC6: leitura do pacote (atual ou de um commit). Só leitura.
import csv, io, subprocess
REV = "80eeaa61"
def ler(slug, arq="partidas", rev=None):
    c = f"data/coleta/{slug}/pacote/{arq}.csv"
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
        if r.returncode:
            return []
        t = r.stdout.decode("utf-8-sig")
    else:
        try:
            t = open(c, encoding="utf-8-sig").read()
        except FileNotFoundError:
            return []
    return list(csv.DictReader(io.StringIO(t)))
def acha(rows, temp, m, v):
    m, v = m.lower(), v.lower()
    return [p for p in rows if p["temporada"] == temp and ((m in p["mandante"].lower() and v in p["visitante"].lower()) or (v in p["mandante"].lower() and m in p["visitante"].lower()))]
def fmt(p):
    return f"{p['data'] or '(sem data)'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} esp={p['resultado_especial']!r} gt={p['gols_texto'][:70]!r} obs={p['observacao'][:140]!r}"
