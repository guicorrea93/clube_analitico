"""RC5/CC2: mata-mata com ida e volta (mesmo par) na MESMA data, ou jogo do mata-mata com data anterior à fase anterior
(sinal de data herdada), atual x fd10782e. Uso: python -I revisao/RC5/CC2/ida_volta_mesmo_dia.py"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
def ler(slug, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8", newline="")))
LIGA = ("Primeira fase", "Segunda fase", "Fase final", "Fase regular", "Apertura", "Clausura", "Hexagonal", "Grupo do rebaixamento")
for slug in ["crc-1", "hon-1", "gua-1", "slv-1"]:
    for ref in ("fd10782e", None):
        d = defaultdict(list)
        for p in ler(slug, ref):
            if p["data"] and not p["fase"].startswith(LIGA) and "abandon" not in p["observacao"]:
                d[(p["temporada"], p["fase"], p["data"], frozenset([p["mandante"], p["visitante"]]))].append(p)
        rep = [(k, v) for k, v in d.items() if len(v) > 1]
        print(f"{slug} {ref or 'atual'}: {len(rep)} pares do mata-mata com 2+ jogos na mesma data")
        if not ref:
            for k, v in sorted(rep, key=lambda x: x[0][:3]):
                print("   ", k[0], k[1], k[2], " | ".join(f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} ({j['fonte_id'].split()[0]})" for j in v))
