"""Baixa em lote (50 títulos por pedido) os artigos de temporada da Wikipédia em francês das 4 ligas AFA.
Saída: data/cache/revisao/AFA/fr_<slug>.json  {temporada: wikitexto}
Uso: python -I revisao/AFA/baixar_temporadas_fr.py"""
import csv, json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import pegar, CACHE, RAIZ

PADRAO = {
    "egy-1": "Championnat d'Égypte de football {a}-{b}",
    "mar-1": "Championnat du Maroc de football {a}-{b}",
    "alg-1": "Championnat d'Algérie de football {a}-{b}",
    "tun-1": "Championnat de Tunisie de football {a}-{b}",
}


def temporadas(slug):
    r = list(csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "edicoes.csv"), encoding="utf-8")))
    return [(e["temporada"], e["ano_inicio"], e["ano_fim"]) for e in r]


def lote(titulos):
    url = ("https://fr.wikipedia.org/w/api.php?action=query&prop=revisions&rvprop=content&rvslots=main"
           "&redirects=1&format=json&formatversion=2&titles=" + urllib.parse.quote("|".join(titulos)))
    d = json.loads(pegar(url) or b"{}")
    q = d.get("query", {})
    red = {r["from"]: r["to"] for r in q.get("redirects", [])}
    norm = {r["from"]: r["to"] for r in q.get("normalized", [])}
    txt = {}
    for p in q.get("pages", []):
        if "revisions" in p:
            txt[p["title"]] = p["revisions"][0]["slots"]["main"]["content"]
    out = {}
    for t in titulos:
        t2 = norm.get(t, t)
        t2 = red.get(t2, t2)
        out[t] = (t2, txt.get(t2, ""))
    return out


for slug, pad in PADRAO.items():
    res = {}
    tits = {}
    for temp, a, b in temporadas(slug):
        if a == b:
            tits[pad.format(a=a, b=b).replace(f" {a}-{b}", f" {a}")] = temp
        else:
            tits[pad.format(a=a, b=b)] = temp
    lst = list(tits)
    for i in range(0, len(lst), 50):
        for t, (t2, w) in lote(lst[i:i + 50]).items():
            res[tits[t]] = {"titulo": t2, "redir": t2 != t, "texto": w}
    json.dump(res, open(os.path.join(CACHE, f"fr_{slug}.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(slug, len(res), "com texto:", sum(1 for v in res.values() if v["texto"]),
          "redirecionadas:", sum(1 for v in res.values() if v["redir"]))
