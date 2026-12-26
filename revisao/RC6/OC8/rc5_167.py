# RC6 / OC8 (cópia de OC7), RC5-167 e D-228: "data aproximada (RSSSF: de X a Y)" e "data entre" em todas as competições da Oceania.
# em todas as competições da Oceania. Só leitura. python -I revisao/RC6/OC7/rc5_167.py
import csv, glob, re
from collections import Counter
OCE = ("nzl", "fij", "ncl", "tah", "tga", "cok", "png", "sol", "van", "sam", "asa", "kir", "tuv")
L = []
tot = 0
for f in sorted(glob.glob("data/coleta/*/pacote/partidas.csv")):
    slug = f.replace("\\", "/").split("/")[2]
    if not slug.startswith(OCE):
        continue
    ps = list(csv.DictReader(open(f, encoding="utf-8-sig")))
    ap = [p for p in ps if re.search(r"data aproximada \(RSSSF: de \d+ a \d+", p["observacao"])]
    com = [p for p in ap if p["data"]]
    ent = [p for p in ps if "data entre" in p["observacao"]]
    ea = [p for p in ps if re.search(r'RSSSF: "(early|mid|late|end of|beginning of|start of)', p["observacao"], re.I)]
    if ap or ent or ea:
        tot += len(com)
        L.append(f"{slug}: 'data aproximada (RSSSF: de X a Y)' (intervalo) {len(ap)} (com data {len(com)}) por edição {dict(sorted(Counter(p['temporada'] for p in com).items()))}; "
                 f"'data entre' {len(ent)}; 'early/end of...' {len(ea)} (com data {sum(1 for p in ea if p['data'])})")
        for p in com[:3]:
            L.append(f"    ex.: {p['temporada']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: {p['observacao'][:100]!r}")
L.append(f"TOTAL com data e intervalo 'data aproximada (RSSSF: de X a Y)': {tot}")
open("revisao/RC6/OC8/rc5_167_saida.txt", "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))
