"""BR36: jogos de uma edição (dfaa0825b ou outro commit) com um clube. Uso: jogos_ed.py <slug> <temporada> <clube|-> [rev] [só_especiais]"""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
s, t, c = sys.argv[1], sys.argv[2], sys.argv[3]
rev = sys.argv[4] if len(sys.argv) > 4 else "dfaa0825b"
esp = len(sys.argv) > 5
r = subprocess.run(["git", "show", f"{rev}:data/coleta/{s}/pacote/partidas.csv"], capture_output=True)
for p in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))):
    if p["temporada"] != t or (c != "-" and c not in (p["mandante"], p["visitante"])): continue
    if esp and not p["resultado_especial"]: continue
    print(p["id"], p["fase"], p["grupo"], p["data"], p["mandante"], p["gols_mandante"] + "-" + p["gols_visitante"], p["visitante"],
          f"[{p['resultado_especial']}]", "|", p["gols_texto"][:80], "|", p["observacao"][:400])
