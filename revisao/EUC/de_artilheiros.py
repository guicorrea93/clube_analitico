"""gdr-1: artilheiros (Liste der Torschützenkönige der DDR-Oberliga, Wikipédia alemã) x pacote."""
import csv, re, unicodedata
from collections import defaultdict
w = open("revisao/EUC/de_tore.txt", encoding="utf-8").read()
def norm(s): return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
src = defaultdict(list); temp = None
for bl in w.split("\n|-"):
    m = re.search(r"\[\[DDR-Fußball-Oberliga (\d{4}(?:/\d\d)?)\|", bl)
    if m: temp = m.group(1)
    j = re.search(r'data-sort-value="([^"]+)"\s*\|\s*\[\[', bl)
    g = re.findall(r"\|\s*(\d{1,2})\s*$", bl.strip(), re.M)
    if temp and j and g:
        src[temp].append((j.group(1).split(",")[0].strip(), int(g[-1])))
pk = defaultdict(list)
for r in csv.DictReader(open("data/coleta/gdr-1/pacote/artilheiros.csv", encoding="utf-8")):
    pk[r["temporada"]].append((r["jogador"], int(r["gols"])))
ok = 0
for t, lst in src.items():
    p = pk.get(t, [])
    if all(any(norm(sn) in norm(pn) and sg == pg for pn, pg in p) for sn, sg in lst) and len(lst) == len(p): ok += 1
    else: print("DIF", t, "de:", lst, "| pacote:", p)
print("temporadas de", len(src), "ok", ok, "| no pacote e não na de:", sorted(set(pk) - set(src)))
