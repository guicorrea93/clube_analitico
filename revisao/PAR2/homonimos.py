"""Revisão PAR2: nomes da par-2 que existem em pacotes de outros países (o painel junta clubes pelo nome)."""
import csv, glob, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
def n(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())
mine = {n(r["clube"]): r["clube"] for r in csv.DictReader(open("data/coleta/par-2/pacote/clubes.csv", encoding="utf-8"))}
for f in glob.glob("data/coleta/*/pacote/clubes.csv"):
    if "par-" in f.replace("\\", "/"): continue
    for r in csv.DictReader(open(f, encoding="utf-8")):
        if n(r.get("clube", "")) in mine and r.get("pais") != "PAR": print(f, "|", r["clube"], r.get("pais"), r.get("cidade"))
