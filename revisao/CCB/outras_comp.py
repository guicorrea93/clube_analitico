"""Jogos do pacote cuja seção na página da RSSSF (título mais próximo acima) parece de outra competição. python -I revisao/CCB/outras_comp.py slug"""
import csv, re, sys, os
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "coleta/comum-concacaf")
slug = sys.argv[1]
from rsssf_concacaf import texto
from pathlib import Path
RX = re.compile(r"super ?(cup|copa)|uncaf|concacaf|copa |cup\b|campe[oó]n de campeones|recopa|friendl|amistos|interliga|second division|segunda divisi|promotion|ascenso|third level|tercera", re.I)
cache = {}
for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
    m = re.search(r"rsssf:([^: ]+):(\d+)", p["fonte_id"])
    if not m: continue
    pag, ln = m.group(1), int(m.group(2))
    if pag not in cache:
        f = Path(f"data/coleta/{slug}/rsssf/{pag}.html")
        cache[pag] = texto(f) if f.exists() else []
    L = cache[pag]
    tit = None
    for i in range(ln - 1, max(0, ln - 60), -1):
        s = L[i].strip() if i < len(L) else ""
        if s and not re.search(r"\d+\s*-\s*\d+", s) and not s.startswith("[") and len(s) < 70 and not re.match(r"^(round|fecha|jornada|first|second|1st|2nd|leg)", s, re.I):
            tit = s; break
    if tit and RX.search(tit):
        print(p["temporada"], "|", p["fase"], "|", p["mandante"], p["gols_mandante"], "x", p["gols_visitante"], p["visitante"], "|", pag, ln, "| seção:", tit)
