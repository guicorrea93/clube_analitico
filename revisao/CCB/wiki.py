"""Baixa o wikitexto de páginas da Wikipédia pela API (cache em data/cache/revisao/CCB). Uso: python -I revisao/CCB/wiki.py es "Título" [en "Título"...]"""
import sys, json, urllib.parse, os
sys.path.insert(0, "revisao/CCB")
from baixar import pegar
def wiki(lang, titulo):
    url = f"https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(titulo)}&prop=wikitext&format=json&redirects=1"
    nome = f"wp_{lang}_" + urllib.parse.quote(titulo.replace(' ', '_'), safe='')[:120] + ".json"
    p = pegar(url, nome)
    if not p: return None
    d = json.load(open(p, encoding="utf-8"))
    if "error" in d:
        os.remove(p); return None
    return d["parse"]["wikitext"]["*"]
if __name__ == "__main__":
    a = sys.argv[1:]
    for i in range(0, len(a), 2):
        t = wiki(a[i], a[i+1]); print(a[i], a[i+1], None if t is None else len(t))
