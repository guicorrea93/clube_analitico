"""Pontos (2 ou 3 por vitória), J, V, saldo por clube e fase numa edição do pacote f0a64d701.
Uso: python revisao/RC6/BR24/pontos_fase.py <slug> <temporada> <pts_vitoria> [fase]"""
import csv, io, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
slug, t, pv = sys.argv[1], sys.argv[2], int(sys.argv[3]); ff = sys.argv[4] if len(sys.argv) > 4 else None
r = subprocess.run(["git", "show", f"f0a64d701:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
st = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
for p in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))):
    if p["temporada"] != t: continue
    f = p["fase"] + ("/" + p["grupo"] if p["grupo"] else "")
    if ff and not f.startswith(ff): continue
    try: a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
    except ValueError: a = b = None
    for c, x, y in ((p["mandante"], a, b), (p["visitante"], b, a)):
        s = st[(f, c)]; s[0] += 1
        if x is None:
            print("  sem placar:", p["id"], p["mandante"], p["visitante"], p["resultado_especial"], p["observacao"][:60]); continue
        s[1] += pv if x > y else 1 if x == y else 0; s[2] += x > y; s[3] += x - y; s[4] += x
for (f, c), s in sorted(st.items(), key=lambda kv: (kv[0][0], -kv[1][1] / kv[1][0])):
    print(f"{f:40} {c:28} {s[0]}J {s[1]}p ppj {s[1]/s[0]:.3f} V{s[2]} sg{s[3]:+} gp{s[4]}")
