"""Revisão VAN2 (23/12/2026): texto puro de uma página da RSSSF já baixada (rsssf_oce.texto), com o número da linha.
Uso (raiz): python -I revisao/VAN2/txt.py <arquivo.html> [ini] [fim]"""
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path('coleta/comum-oceania').resolve()))
import rsssf_oce
ls = rsssf_oce.texto(Path(sys.argv[1]))
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(ls)
for i in range(a, min(b, len(ls))):
    print(i, ls[i])
