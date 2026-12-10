# RC5 / OC: linhas "[Mon D?]" aceitas pelo leitor: os jogos de baixo (até a próxima data) têm essa data no pacote atual?
import sys, re, glob, csv
sys.path.insert(0, "coleta/comum-oceania")
from pathlib import Path
from rsssf_oce import texto, _linha_de_data, achar_data
from collections import Counter
for slug in ["fij-1","ncl-1","nzl-1","png-1","sam-1","tah-1","sol-1","van-1","cok-1"]:
    idx = {}
    for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8-sig")):
        for f in p["fonte_id"].split("|"):
            idx[f] = p
    c = Counter(); ex = []
    for f in sorted(glob.glob(f"data/coleta/{slug}/rsssf/*.html")):
        pg = Path(f).stem; L = texto(Path(f))
        for i, l in enumerate(L):
            if "?" in l and _linha_de_data(l):
                mes, dia, _ = achar_data(l.strip().strip("[]():").strip().rstrip("?"))
                for j in range(i+1, min(i+15, len(L))):
                    if _linha_de_data(L[j]): break
                    p = idx.get(f"rsssf:{pg}:{j}")
                    if not p: continue
                    ok = p["data"] and int(p["data"][5:7]) == mes and int(p["data"][8:10]) == dia
                    aprox = "aproximada" in p["observacao"]
                    c[(ok, aprox)] += 1
                    if not ok: ex.append(f"{pg}:{i} {l.strip()!r} -> {p['temporada']} {p['mandante']} x {p['visitante']} {p['data'] or '-'}")
    print(slug, dict(c)); [print("   ", e) for e in ex]
