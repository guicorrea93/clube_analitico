"""RC6/T10: provas para os ids abertos do agente 1 que o 5a862453 tocou (escudos, grupos, notas, bandeiras). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T10/ids_painel.py"""
import json, subprocess, re, collections, sqlite3
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def raw(s, rev="5a862453"): return subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
def P(s, rev="5a862453"):
    t = raw(s, rev); return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "5a862453", "painel/dados/"], capture_output=True, text=True).stdout.split()]
# escudos por competição (ESC ou mapa de escudos)
def esc(D):
    for k in ("ESC", "esc", "ESCUDOS"):
        if k in D: return D[k]
    return None
D = P("bra-mg-1"); print("bra-mg-1 chaves:", list(D)[:30])
E = esc(D)
if E is not None:
    for c in ("Fluminense-BH", "Grêmio Calafate", "Calafate"):
        print("  bra-mg-1", c, "->", E.get(c))
    clubes = {r[0] for e in D["EDS"] for r in e["tab"]}
    print("  bra-mg-1 sem escudo:", len(clubes - set(k for k, v in E.items() if v)), "de", len(clubes))
for s in ("bra-pr-1", "nzl-1", "mas-1", "tha-1", "aus-1", "uzb-1", "bra-rn-1", "bra-pb-1", "bra-ma-1", "bra-se-1", "bra-df-1", "bra-ms-1", "bra-rr-1", "bra-ro-1", "bra-pi-1", "bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"):
    D = P(s); E = esc(D) or {}
    clubes = {r[0] for e in D["EDS"] for r in e["tab"]}
    print(f"{s}: clubes {len(clubes)}, com escudo {len([c for c in clubes if E.get(c)])}")
# Grupo Grupo
gg = collections.Counter()
for s in slugs:
    t = raw(s)
    n = len(re.findall(r"Grupo Grupo|GRUPO GRUPO", t, re.I))
    if n: gg[s] = n
print("'Grupo Grupo' nos 178:", dict(gg) or "nenhum")
# bandeiras sg/bn usadas?
for s in ("mas-1",):
    t = raw(s); print(s, "bandeiras citadas:", sorted(set(re.findall(r"bandeiras/[a-z]+\.png", t))))
