"""RC6/BR4: mostra jogos do pacote (atual e 773deb0b) e do Futebol Nacional de uma edição, filtrando por texto.
Uso: python -I revisao/RC6/BR4/ver.py <slug> <temporada> [filtro1 filtro2 ...]  (filtro casa data, clube ou fase)"""
import csv, io, json, subprocess, sys, unicodedata, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
BRB = {"bra-sc-1": "SC", "bra-go-1": "GO"}
def k(s): return re.sub(r"[^a-z0-9/-]", "", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower())
slug, t, *flt = sys.argv[1:]
flt = [k(f) for f in flt]
def ok(txt): return all(f in k(txt) for f in flt)
for nome, ref in (("ATUAL", None), ("10/12", "773deb0b")):
    if ref:
        txt = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ, capture_output=True).stdout.decode()
    else:
        txt = (RAIZ / f"data/coleta/{slug}/pacote/partidas.csv").read_text(encoding="utf-8")
    for p in csv.DictReader(io.StringIO(txt)):
        if p["temporada"] != t: continue
        s = f'{p["data"]} [{p["fase"]}|{p["grupo"]}] {p["mandante"]} {p["gols_mandante"]}-{p["gols_visitante"]} {p["visitante"]} {p["resultado_especial"]} ({p["fonte"]} {p["fonte_id"]}) {p["observacao"][:60]}'
        if ok(s): print(nome, s)
fn = json.loads((RAIZ / "revisao/BRB/fn_jogos.json").read_text(encoding="utf-8"))[BRB[slug]] if slug in BRB else json.loads((RAIZ / f"revisao/BRA/fn_jogos_{slug}.json").read_text(encoding="utf-8"))
for j in fn.get(t, {}).get("jogos", []):
    d = j["data"] or ""; iso = "-".join(reversed(d.split("/"))) if "/" in d else d
    s = f'{iso} [{j["fase"]}] {j["mandante"]} {j["placar"]} {j["visitante"]} {j.get("nota","")[:60]}'
    if ok(s): print("FN   ", s)
