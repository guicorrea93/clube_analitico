"""RC6/CC10: mostra os jogos de uma temporada que mudaram entre 78959d9d e o pacote atual.
Uso: python revisao/RC6/CC10/jogos_temp.py <slug> <temporada> [filtro_clube]"""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
slug, temp = sys.argv[1], sys.argv[2]
filt = sys.argv[3] if len(sys.argv) > 3 else None
def ler(ref):
    if ref is None:
        return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    o = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(o)))
C = ["data", "fase", "grupo", "rodada", "mandante", "visitante", "gols_mandante", "gols_visitante", "resultado_especial", "fonte_id", "observacao"]
a = [tuple(j[c] for c in C) for j in ler("78959d9d") if j["temporada"] == temp]
b = [tuple(j[c] for c in C) for j in ler(None) if j["temporada"] == temp]
sa, sb = set(a), set(b)
for x in a:
    if x not in sb and (not filt or filt in x[4] + x[5]):
        print("-", x)
for x in b:
    if x not in sa and (not filt or filt in x[4] + x[5]):
        print("+", x)
