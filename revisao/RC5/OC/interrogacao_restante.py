# RC5 / OC: linhas de data com "?" nas páginas RSSSF das 9 ligas que _linha_de_data ainda NÃO aceita. Só leitura.
import sys, re, glob
sys.path.insert(0, "coleta/comum-oceania")
from pathlib import Path
from rsssf_oce import texto, _linha_de_data, MESES
mes = re.compile(r"\b(" + "|".join(MESES) + r")[a-z]*\b", re.I)
for slug in ["fij-1","ncl-1","nzl-1","png-1","sam-1","tah-1","sol-1","van-1","cok-1"]:
    for f in sorted(glob.glob(f"data/coleta/{slug}/rsssf/*.html")):
        L = texto(Path(f))
        for i, l in enumerate(L):
            s = l.strip()
            if "?" in s and s.startswith("[") and len(s) < 45 and mes.search(s) and not _linha_de_data(l):
                prox = next((L[j].strip() for j in range(i+1, min(i+4, len(L))) if L[j].strip()), "")
                print(f"{slug} {Path(f).stem}:{i} {s!r} -> próxima: {prox[:50]!r}")
