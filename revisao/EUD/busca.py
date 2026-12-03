import sys, os, json, urllib.parse; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import pegar
sys.stdout.reconfigure(encoding="utf-8")
lang = sys.argv[1]
for q in sys.argv[2:]:
    u = f"https://{lang}.wikipedia.org/w/api.php?action=query&list=search&format=json&srlimit=8&srsearch=" + urllib.parse.quote(q)
    j = json.loads(pegar(u))
    print(q, "->", [r["title"] for r in j["query"]["search"]])
