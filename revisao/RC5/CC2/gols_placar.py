"""RC5/CC2: jogos com mais gols (autores) que o placar, por clube, atual x fd10782e; e jogos com gols novos.
Uso: python -I revisao/RC5/CC2/gols_placar.py"""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
def ler(slug, arq, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8", newline="")))
for slug in ["crc-1", "hon-1", "gua-1", "slv-1"]:
    for ref in ("fd10782e", None):
        P = {p["id"]: p for p in ler(slug, "partidas", ref)}
        G = ler(slug, "gols", ref)
        c = Counter((g["partida_id"], g["clube"]) for g in G)
        excesso = []
        for (pid, cl), n in c.items():
            p = P.get(pid)
            if not p: excesso.append((pid, cl, n, "partida inexistente")); continue
            if cl == p["mandante"]: lim = p["gols_mandante"]
            elif cl == p["visitante"]: lim = p["gols_visitante"]
            else: excesso.append((pid, cl, n, "clube não joga")); continue
            if lim and n > int(lim): excesso.append((pid, cl, n, f"placar {lim}"))
        jogos = {g["partida_id"] for g in G}
        print(f"{slug} {ref or 'atual'}: gols {len(G)} em {len(jogos)} jogos; excesso/erro: {len(excesso)} {excesso[:5]}")
