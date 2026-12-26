"""Mostra trechos de uma página RSSSF do cache da coleta. Uso: python -I pag.py <arquivo> <regex> [antes] [depois]"""
import re, sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
b = open(sys.argv[1], "rb").read()
try:
    t = b.decode("utf-8")
except UnicodeDecodeError:
    t = b.decode("latin-1")
t = re.sub(r"<[^>]+>", "", t)
a = int(sys.argv[3]) if len(sys.argv) > 3 else 300
d = int(sys.argv[4]) if len(sys.argv) > 4 else 300
for m in re.finditer(sys.argv[2], t):
    print(t[max(0, m.start() - a):m.end() + d]); print("=" * 40)
