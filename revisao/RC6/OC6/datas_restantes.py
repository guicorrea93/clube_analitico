# RC6/OC6: linhas de data entre colchetes com intervalo ("[May 13-17]"), "early/mid/late", "or", "?" nas páginas RSSSF das
# 1ªs e 2ªs divisões da Oceania, e o que o jogo de baixo tem no pacote atual (pela fonte_id). Só leitura.
import sys, re, glob, csv, collections
sys.path.insert(0, "coleta/comum-oceania"); sys.stdout.reconfigure(encoding="utf-8")
import rsssf_oce as R
from pathlib import Path
PAT = re.compile(r"^\[\s*(?:(early|mid|late|end|beginning)\b.*|[A-Za-z]{3,9}\.?\s+\d{1,2}\s*[-–]\s*\d{1,2}|[A-Za-z]{3,9}\.?\s+\d{1,2}\s*[-–]\s*[A-Za-z]{3,9}\.?\s+\d{1,2})\s*\]$", re.I)
LIGAS = ["nzl-1", "tah-1", "ncl-1", "fij-1", "png-1", "sol-1", "van-1", "cok-1", "sam-1", "fij-2", "ncl-2", "tah-2", "asa-2", "sam-2", "tga-2", "van-2"]
res = collections.Counter()
for s in LIGAS:
    por = collections.defaultdict(list)
    for p in csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8-sig")):
        for f in p["fonte_id"].split("|"):
            m = re.match(r"rsssf:([^:]+):(\d+)$", f)
            if m: por[(m.group(1), int(m.group(2)))].append(p)
    pags = {pg for pg, _ in por}
    for pg in sorted(pags):
        f = (glob.glob(f"data/coleta/{s}/rsssf/{pg}.htm*") + glob.glob(f"data/coleta/*/rsssf/{pg}.htm*"))[:1]
        if not f: continue
        L = R.texto(Path(f[0]))
        for i, l in enumerate(L):
            x = l.strip()
            if not PAT.match(x): continue
            for k in range(i + 1, min(i + 10, len(L))):
                y = L[k].strip()
                if not y or (y.startswith("[") and (R._linha_de_data(y) or R._data_com_texto(y) or PAT.match(y))) or R._RODADA.match(y): break
                for p in por.get((pg, k), []):
                    res[(s, "com data" if p["data"] else "sem data")] += 1
                    print(f"{s} {pg}:{i} {x!r} -> {p['temporada']} {p['data'] or '(sem data)'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | obs={p['observacao'][:60]!r}")
print(dict(res))
