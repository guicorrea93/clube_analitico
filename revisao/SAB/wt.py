"""Imprime o wikitext (ou o erro) de um JSON da API da Wikipédia guardado. Uso: python -I revisao/SAB/wt.py <arquivo> [regex de linhas]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
d = json.load(open(sys.argv[1], encoding="utf-8"))
if "error" in d:
    print("ERRO:", d["error"].get("info")); sys.exit()
print("TÍTULO:", d["parse"]["title"])
t = d["parse"]["wikitext"]["*"]
if len(sys.argv) > 2:
    for l in t.split("\n"):
        if re.search(sys.argv[2], l): print(l[:300])
else:
    print(t)
