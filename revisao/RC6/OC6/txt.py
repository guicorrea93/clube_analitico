# RC6/OC6: mostra linhas do texto de uma página RSSSF da coleta (rsssf_oce.texto). Uso: txt.py <arquivo> <ini> <fim>
import sys
sys.path.insert(0, "coleta/comum-oceania"); sys.stdout.reconfigure(encoding="utf-8")
import rsssf_oce as R
from pathlib import Path
L = R.texto(Path(sys.argv[1]))
for i in range(int(sys.argv[2]), min(int(sys.argv[3]), len(L))):
    print(i, L[i])
