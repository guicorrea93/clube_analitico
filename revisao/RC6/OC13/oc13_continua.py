# RC6/OC13: toda linha "remaining N'" ou "second half" nas páginas RSSSF em cache das coletas da Oceania (as que usam o
# leitor comum). Só leitura. python -I revisao/RC6/OC13/oc13_continua.py
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
SL = "asa-1 asa-2 asa-copa cok-1 cok-copa fij-1 fij-2 fij-copa kir-1 ncl-1 ncl-2 ncl-copa nzl-1 nzl-2 nzl-copa png-1 sam-1 sam-2 sam-copa sol-1 sol-copa tah-1 tah-2 tah-copa tga-1 tga-2 tga-copa tuv-1 tuv-copa van-1 van-2".split()
rx = re.compile(r"\bremaining \d+'|\bsecond half\b", re.I)
vistos = set(); out = []
for s in SL:
    for f in sorted(Path(f"data/coleta/{s}/rsssf").glob("*.htm*")) if Path(f"data/coleta/{s}/rsssf").exists() else []:
        if f.name in vistos: continue
        vistos.add(f.name)
        ls = rsssf_oce.texto(f)
        for i, l in enumerate(ls):
            if rx.search(l):
                out.append(f"== {s}/{f.name} l.{i+1}")
                for k in range(max(0, i-6), min(len(ls), i+2)): out.append(f"   {k+1}: {ls[k]}")
Path("revisao/RC6/OC13/oc13_continua_saida.txt").write_text("\n".join(out), encoding="utf-8")
print(sum(1 for x in out if x.startswith("==")), "linhas")
