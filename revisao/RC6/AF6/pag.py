"""RC6/AF6: mostra o texto de uma página RSSSF guardada (sem HTML), com número de linha.
Uso: python -I revisao/RC6/AF6/pag.py <arquivo.html> [ini] [fim] [regex]
"""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
arq = sys.argv[1]
ini = int(sys.argv[2]) if len(sys.argv) > 2 else 1
fim = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
pat = re.compile(sys.argv[4], re.I) if len(sys.argv) > 4 else None
raw = open(arq, "rb").read()
try:
    t = raw.decode("utf-8")
except UnicodeDecodeError:
    t = raw.decode("latin-1")
t = re.sub(r"<[^>]+>", "", t)
t = html.unescape(t)
for i, l in enumerate(t.split("\n"), 1):
    if ini <= i <= fim and (pat is None or pat.search(l)):
        print(f"{i:5d} {l}")
