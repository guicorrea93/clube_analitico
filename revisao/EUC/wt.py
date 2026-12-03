"""Imprime o wikitext (API parse) de uma página em cache, ou trechos com uma palavra. Uso: python -I -X utf8 revisao/EUC/wt.py URL [regex] [contexto]"""
import json, re, sys
sys.path.insert(0, "revisao/EUC")
from baixar import get
url = sys.argv[1]
t = get(url)
try:
    j = json.loads(t)
    w = j["parse"]["wikitext"] if isinstance(j["parse"]["wikitext"], str) else j["parse"]["wikitext"]["*"]
except Exception:
    w = t
if len(sys.argv) > 2:
    ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    for m in re.finditer(sys.argv[2], w):
        print("...", w[max(0, m.start() - ctx): m.end() + ctx].replace("\n", " "), "...\n")
else:
    print(w)
