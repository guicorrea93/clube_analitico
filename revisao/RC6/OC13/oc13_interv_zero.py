# RC6/OC13: os intervalos com "?" sem jogo casado pela nota (oc13_interv_pag): que jogos do pacote vêm das linhas logo abaixo?
import csv, io, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
SL = "asa-1 asa-2 asa-copa cok-1 cok-copa fij-1 fij-2 fij-copa kir-1 ncl-1 ncl-2 ncl-copa nzl-1 nzl-2 nzl-copa png-1 sam-1 sam-2 sam-copa sol-1 sol-copa tah-1 tah-2 tah-copa tga-1 tga-2 tga-copa tuv-1 tuv-copa van-1 van-2".split()
CASOS = [("png04",630),("png05",348),("png06",337),("samoa02",45),("solom08",361),("solom08",379),("tahiti08",1028),
         ("vanuatu06",50),("vanuatu06",64),("vanuatu06",71),("vanuatu06",168),("vanuatu07",127),("vanuatu08",136),("vanuatu08",363)]
rows = []
for s in SL:
    t = subprocess.run(["git","show",f"origin/main:data/coleta/{s}/pacote/partidas.csv"],capture_output=True).stdout.decode("utf-8-sig")
    for p in csv.DictReader(io.StringIO(t)):
        for m in re.finditer(r"rsssf:([A-Za-z0-9_-]+):(\d+)", p["fonte_id"]): rows.append((m[1], int(m[2]), s, p))
ARQ = {f.stem: f for f in Path("data/coleta").glob("*/rsssf/*.htm*")}
for pg, L in CASOS:
    ls = rsssf_oce.texto(ARQ[pg])
    print(f"== {pg} l.{L}: {ls[L-1].strip()!r}; abaixo: {[x.strip()[:40] for x in ls[L:L+3]]}")
    for a, n, s, p in rows:
        if a == pg and L - 3 <= n <= L + 8:
            print(f"   {s} {p['id']} l.{n} data={p['data'] or '-'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | {p['observacao'][:110]}")
