"""RC5/CC2: jogos com data fora dos anos da edição (atual x fd10782e), por edição. Uso: python -I revisao/RC5/CC2/fora_janela.py slug [temporada]"""
import csv, io, os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]; temp = sys.argv[2] if len(sys.argv) > 2 else None
def ler(arq, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8", newline="")))
for ref in ("fd10782e", None):
    ed = {e["temporada"]: e for e in ler("edicoes", ref)}
    print("=====", ref or "atual")
    for p in ler("partidas", ref):
        if temp and p["temporada"] != temp: continue
        e = ed[p["temporada"]]
        if p["data"] and not (int(e["ano_inicio"]) <= int(p["data"][:4]) <= int(e["ano_fim"])):
            print(p["temporada"], p["fase"], p["rodada"], p["data"], p["mandante"], p["gols_mandante"], "x", p["gols_visitante"], p["visitante"], p["fonte_id"])
