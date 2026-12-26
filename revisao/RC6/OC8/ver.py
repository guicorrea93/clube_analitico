# RC6 / OC8: mostra linhas de uma página da RSSSF (rsssf_oce.texto). Uso: python -I revisao/RC6/OC8/ver.py <slug> <stem> <ini> <fim>
import sys, glob
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
slug, stem, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
fs = [f"data/coleta/{slug}/rsssf/{stem}.html"] + glob.glob(f"data/coleta/*/rsssf/{stem}.html")
f = next(x for x in fs if Path(x).exists())
ls = rsssf_oce.texto(Path(f))
sys.stdout.reconfigure(encoding="utf-8")
for i in range(a, min(b, len(ls))):
    print(i, ls[i][:150])
