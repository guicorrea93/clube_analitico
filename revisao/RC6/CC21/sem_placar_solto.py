"""RC6 / CC21, item 3 (conferência solta): qualquer linha com " bt ", " lt ", " drw " dentro do trecho usado de cada página,
sem jogo no pacote com aquele fonte_id (pega o que o padrão estrito de sem_placar.py não pega).
Uso: python -I revisao/RC6/CC21/sem_placar_solto.py"""
import sys, re, collections
from pathlib import Path
sys.path.insert(0, "revisao/RC6/CC21")
sys.path.insert(0, "coleta/comum-concacaf")
from comum import SLUGS, ler
from rsssf_concacaf import texto
SOLTO = re.compile(r"\S\s+(bt|lt|drw)\s+\S", re.I)
for s in SLUGS:
    por_fid = {}
    for j in ler(s, "partidas"):
        for m in re.finditer(r"rsssf:([\w\-]+):(\d+)", j["fonte_id"]):
            por_fid[m.group(0)] = j
    usadas = collections.defaultdict(list)
    for fid in por_fid:
        _, pag, ln = fid.split(":")
        usadas[pag].append(int(ln))
    for pag, lns in usadas.items():
        cam = Path(f"data/coleta/{s}/rsssf/{pag}.html")
        if not cam.exists():
            continue
        ls = texto(cam)
        for i in range(min(lns), min(len(ls), max(lns) + 1)):
            if SOLTO.search(ls[i]) and f"rsssf:{pag}:{i}" not in por_fid and not ls[i].lstrip().startswith("["):
                print(s, f"{pag}:{i}", ls[i].strip()[:120])
