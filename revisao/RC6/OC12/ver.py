# RC6/OC12: mostra linhas de uma página RSSSF (texto pelo rsssf_oce.texto; numeração 1 = 1ª linha). Só leitura.
# python -I revisao/RC6/OC12/ver.py <arquivo> <linha> [antes] [depois]   ou   ver.py <arquivo> /regex/
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
ls = rsssf_oce.texto(Path(sys.argv[1]))
a = sys.argv[2]
if a.startswith("/"):
    for i, l in enumerate(ls, 1):
        if re.search(a.strip("/"), l): print(f"{i}: {l}")
else:
    n = int(a); b = int(sys.argv[3]) if len(sys.argv) > 3 else 3; d = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    for i in range(max(1, n - b), min(len(ls), n + d) + 1): print(f"{i}{'>' if i == n else ':'} {ls[i-1]}")
