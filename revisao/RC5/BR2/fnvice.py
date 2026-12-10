"""RC5 BR2: campeão/vice/artilheiro do Futebol Nacional (resumos BRB e BRC) x edicoes.csv atual e de 03/12. Só leitura.
Uso: python -I revisao/RC5/BR2/fnvice.py [slug ...]  (sem argumento: lista as divergências de vice de todas)"""
import json, sys, os, csv, io, subprocess, unicodedata, re
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, AQUI)
from q import ler
d = json.load(open(os.path.join(RAIZ, "revisao/BRB/fn_resumo.json"), encoding="utf-8"))
dc = json.load(open(os.path.join(RAIZ, "revisao/BRC/fn_resumo.json"), encoding="utf-8"))
UF = {"bra-ba-1": "BA", "bra-ce-1": "CE", "bra-pe-1": "PE", "bra-al-1": "AL", "bra-pa-1": "PA", "bra-mt-1": "MT", "bra-am-1": "AM"}
def fn(uf):
    out = {}
    linhas = d[uf]["linhas"] if uf in d else [x for x in dc if x["uf"] == uf]
    for l in linhas:
        out.setdefault(l["temporada"], []).append((l["campeao"], l["vice"], l.get("artilheiro")))
    return out
def ch(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", re.sub(r"-(al|pa|mt|am|ms|ba|ce|pe)\b|\(.*?\)", "", s))
for slug in sys.argv[1:] or UF:
    f = fn(UF[slug])
    old = {r["temporada"]: r for r in ler(slug, "edicoes.csv", "fd10782e")}
    for r in ler(slug, "edicoes.csv"):
        t = r["temporada"]; o = old.get(t, {})
        v = f.get(t, [])
        fv = [x[1] for x in v]
        mud = o.get("vice") != r["vice"]
        bate = any(ch(x) and (ch(x) in ch(r["vice"]) or ch(r["vice"]) in ch(x)) for x in fv if x)
        if mud or (fv and r["vice"] and not bate):
            print(slug, t, "vice", repr(o.get("vice")), "->", repr(r["vice"]), "| FN:", fv, "| mudou" if mud else "", "| obs:", r["observacao"][:200])
