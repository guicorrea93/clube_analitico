"""PN4: uma linha por competição: telas abertas, telas sem problema, ids dos achados PN4 que tocam a competição. Uso: python -I -X utf8 revisao/PN4/resumo_por_competicao.py"""
import csv, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from carregar import carregar, comps
S = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad"
R = list(csv.DictReader(open(Path(__file__).parent / "telas_saida.csv", encoding="utf-8")))
A = list(csv.DictReader(open(S + "/achados_PN4.csv", encoding="utf-8")))
tel = defaultdict(lambda: [0, 0])
for r in R:
    tel[r["slug"]][0] += 1
    if not (r["js"] or r["ruins"] or r["erro"] or r["imgs_quebradas"]):
        tel[r["slug"]][1] += 1
# competições tocadas por cada achado: pelo campo competicao, ou pelos dados (achados gerais)
extra = defaultdict(set)
for C in comps():
    s = C["s"]; D = carregar(s); vit = {x[0] for x in D["VIT"]}
    if any(c not in vit for c in D["PART"]): extra[s].add("PN4-003")
    if any(r[1] is None for e in D["EDS"] for r in e["tab"]) or any((not e["mata"]) and e["pv"] is None for e in D["EDS"]): extra[s].add("PN4-005")
    if any(r[1] is None for e in D["EDS"] for r in e["tab"]): extra[s].add("PN4-018")
    if len({e["ano"] for e in D["EDS"]}) < len(D["EDS"]): extra[s].add("PN4-011")
    if s[:3] != "bra" and D["CUR"]["campeoes"].get("uf"): extra[s].add("PN4-015")
for l in open(Path(__file__).parent / "jogos_sem_placar.txt", encoding="utf-8"):
    p = l.split()
    if len(p) > 3 and p[0] != "slug" and p[0] != "TOTAL" and p[2].isdigit() and int(p[2]) > 0: extra[p[0]].add("PN4-014")
with open(Path(__file__).parent / "resumo_por_competicao.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["slug", "telas", "telas_sem_problema", "achados_alta", "achados_media", "achados_baixa", "ids"])
    for C in comps():
        s = C["s"]; ids = set(extra[s])
        for a in A:
            if a["situacao"] != "aberto": continue
            if s in a["competicao"].split(";"): ids.add(a["id"])
        g = {a["id"]: a["gravidade"] for a in A}
        w.writerow([s, tel[s][0], tel[s][1], sum(g[i] == "alta" for i in ids), sum(g[i] == "media" for i in ids), sum(g[i] == "baixa" for i in ids), " ".join(sorted(ids))])
print(open(Path(__file__).parent / "resumo_por_competicao.csv", encoding="utf-8").read())
