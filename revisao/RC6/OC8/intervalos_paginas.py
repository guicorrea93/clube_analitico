# RC6 / OC8: quantas linhas de data/título com intervalo há nas páginas da RSSSF em cache, por forma, e quantos jogos do
# pacote atual estão logo abaixo delas com data (1º dia) e sem nota. Só leitura. python -I revisao/RC6/OC8/intervalos_paginas.py
import csv, glob, re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
M = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
RX = re.compile(rf"[\[(]\s*({M}\s+\d{{1,2}}\s*(?:/|,|-|–|&|and)\s*(?:{M}\s+)?\d{{1,2}}(?:\s*(?:/|,|-)\s*\d{{1,2}})?\s*\??)\s*[\])]")
def forma(s):
    if re.search(rf"{M}\s+\d+\s*[-–/,&]\s*{M}", s): return "2 meses"
    if re.search(r"\d\s*/\s*\d+\s*/", s): return "3 dias D/D/D"
    if "/" in s: return "D/D"
    if "," in s: return "D,D"
    return "D-D"
L = []
for slug in sorted({p.replace("\\", "/").split("/")[2] for p in glob.glob("data/coleta/*/rsssf/*.html")}):
    if not slug.startswith(("nzl","fij","ncl","tah","tga","cok","png","sol","van","sam","asa","kir","tuv")): continue
    c = Counter()
    for f in glob.glob(f"data/coleta/{slug}/rsssf/*.html"):
        for l in rsssf_oce.texto(Path(f)):
            m = RX.search(l)
            if m and len(l.strip()) < 80: c[forma(m.group(1))] += 1
    if c: L.append(f"{slug}: linhas com intervalo nas páginas: {dict(c)}")
open("revisao/RC6/OC8/intervalos_paginas_saida.txt", "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))
