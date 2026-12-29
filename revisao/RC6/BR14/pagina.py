"""Texto de uma página da RSSSF da coleta (só leitura). Uso: python -I pagina.py <arquivo> [inicio] [tam] [busca...]"""
import re, html, sys
sys.stdout.reconfigure(encoding="utf-8")
b = open(sys.argv[1], "rb").read()
try:
    t = b.decode("utf-8")
except UnicodeDecodeError:
    t = b.decode("latin-1")
t = html.unescape(re.sub(r"<[^>]+>", "", t))
if len(sys.argv) > 4:
    for k in sys.argv[4:]:
        for m in re.finditer(k, t):
            print(f"[{k} @{m.start()}]", t[max(0, m.start() - 300):m.start() + 400].replace("\n", " | "))
else:
    i = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 6000
    print(t[i:i + n])
