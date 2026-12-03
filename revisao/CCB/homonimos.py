"""Nomes das 5 ligas que colidem (sem acento/espaço) com clubes de outros pacotes ou entre si. python -I revisao/CCB/homonimos.py"""
import csv, glob, sys, unicodedata, re, os
sys.stdout.reconfigure(encoding="utf-8")
def k(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())
M = ["hon-1", "crc-1", "gua-1", "slv-1", "pan-1"]
meus, outros = {}, {}
for f in glob.glob("data/coleta/*/pacote/clubes.csv"):
    s = os.path.basename(os.path.dirname(os.path.dirname(f)))
    for r in csv.DictReader(open(f, encoding="utf-8")):
        (meus if s in M else outros).setdefault(k(r["clube"]), set()).add((s, r["clube"], r.get("pais", ""), r.get("cidade", "")))
for kk, v in meus.items():
    if len({x[1] for x in v}) > 1 or len({x[0] for x in v}) > 1: print("ENTRE AS 5:", sorted(v))
    if kk in outros: print("COLIDE:", sorted(v), "x", sorted(outros[kk])[:4])
