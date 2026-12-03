"""Folha de contato dos escudos dos clubes de nor-1, den-1, sui-1, aut-1 (ordenados por temporadas)."""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import RAIZ, ler_csv
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
idx = (RAIZ / "painel" / "index.html").read_text(encoding="utf-8")
m = re.search(r"const ESCUDOS = (\{.*?\});", idx)
ESC = json.loads(m.group(1))
saida = sys.argv[1]
partes = []
sem = {}
for slug in ["nor-1", "den-1", "sui-1", "aut-1"]:
    c = Counter(x["clube"] for x in ler_csv(slug, "classificacao_final.csv"))
    cid = {x["clube"]: (x["cidade"], x["pais"]) for x in ler_csv(slug, "clubes.csv")}
    cel = []
    sem[slug] = []
    for clube, n in c.most_common():
        e = ESC.get(clube)
        if not e:
            sem[slug].append(clube)
        img = f'<img src="file:///{(RAIZ / "painel" / e).as_posix()}">' if e else '<div class="x">sem</div>'
        cel.append(f'<div class="c">{img}<b>{clube}</b><small>{cid.get(clube, ("", ""))[0]} · {n}</small></div>')
    partes.append(f"<h2>{slug} ({len(c)} clubes; sem escudo: {len(sem[slug])})</h2><div class='g'>{''.join(cel)}</div>")
html = """<html><head><meta charset="utf-8"><style>body{font-family:Arial;font-size:11px;background:#fff}
.g{display:grid;grid-template-columns:repeat(12,1fr);gap:4px}.c{border:1px solid #ccc;padding:3px;text-align:center;height:92px}
img{width:48px;height:48px;object-fit:contain}.x{width:48px;height:48px;margin:auto;background:#fdd}b{display:block;font-size:10px}small{color:#666}</style></head><body>""" + "".join(partes) + "</body></html>"
open(saida, "w", encoding="utf-8").write(html)
for s, l in sem.items():
    print(s, "sem escudo:", l)
