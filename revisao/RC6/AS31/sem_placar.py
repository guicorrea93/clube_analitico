"""AS31: jogos sem placar no pacote de agora: por resultado_especial; e os 'awd' sem gols com a observação (derrota dos dois?)."""
import csv, io, subprocess, sys
from collections import Counter
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
for arg in sys.argv[1:]:
    s, c = arg.split("@")
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/partidas.csv"], cwd=RAIZ, capture_output=True)
    P = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    sp = [p for p in P if p["gols_mandante"] == "" or p["gols_visitante"] == ""]
    cnt = Counter(p["resultado_especial"] or "(vazio)" for p in sp)
    print(s, c, "jogos", len(P), "sem placar", len(sp), dict(cnt))
    for p in sp:
        if p["resultado_especial"] in ("", "awd"):
            print("    ", p["id"], p["mandante"], "x", p["visitante"], p["resultado_especial"] or "(vazio)", "|", p["observacao"][:160])
