"""gdr-1: rodadas da RSSSF cuja linha de data não casa com o leitor (herdam a data da rodada anterior).
Uso (na raiz): python -I -X utf8 revisao/EUC/gdr_datas.py"""
import csv, re, html
from collections import defaultdict
from pathlib import Path

DATA = re.compile(r"^\s*(\d{1,2})/\s*(\d{1,2})/(\d{4})\s*$")
casos = []
for arq in sorted(Path("data/coleta/gdr-1/rsssf").glob("ddr[0-9][0-9]*.html")):
    t = html.unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))).replace("\r", "")
    ls = t.split("\n")
    dentro = False
    for i, l in enumerate(ls):
        s = l.strip()
        if re.search(r"(?i)OBERLIGA", s): dentro = True
        if re.search(r"(?i)FINAL TABLE", s) and dentro: break
        m = re.match(r"(?i)^ROUND\s+(\d+)\s*(.*)$", s)
        if dentro and m:
            nxt = ls[i + 1].strip() if i + 1 < len(ls) else ""
            if not DATA.match(nxt):
                casos.append((arq.name, m.group(1), repr(s), repr(nxt)))
for c in casos: print(*c, sep="\t")

# duplicados no pacote por temporada e rodada
p = list(csv.DictReader(open("data/coleta/gdr-1/pacote/partidas.csv", encoding="utf-8")))
d = defaultdict(set)
for r in p:
    if r["rodada"]: d[(r["temporada"], r["data"])].add(int(r["rodada"]))
print("\nDatas com 2+ rodadas no pacote:")
for (t, dt), rs in sorted(d.items()):
    if len(rs) > 1: print(t, dt, sorted(rs))
