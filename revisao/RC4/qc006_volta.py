"""QC-006: datas trocadas pelo datas_corrigidas.csv que caem no mesmo dia do jogo de volta/ida (mesmo par, mando invertido).
Uso: python -I revisao/RC4/qc006_volta.py"""
import csv, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
for slug in ("bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"):
    pac = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    idx = defaultdict(list)
    for p in pac: idx[(p["temporada"], p["mandante"], p["visitante"])].append(p)
    n = 0
    for d in csv.DictReader(open(f"data/coleta/{slug}/datas_corrigidas.csv", encoding="utf-8")):
        if "QC-006" not in d["fonte"]: continue
        inv = [p for p in idx[(d["temporada"], d["visitante"], d["mandante"])] if p["data"] == d["data_certa"]]
        if inv:
            n += 1
            print(f"{slug} {d['temporada']}: {d['mandante']} x {d['visitante']} {d['placar']} foi de {d['data_pacote']} para {d['data_certa']}, "
                  f"a mesma data de {inv[0]['mandante']} {inv[0]['gols_mandante']}x{inv[0]['gols_visitante']} {inv[0]['visitante']} ({inv[0]['fase']})")
    print(f"== {slug}: {n} casos")
