# mostra linhas de uma página RSSSF em cache (texto sem tags). uso: python -I ver.py arquivo [regex] [contexto] | [ini fim]
import sys, re, html
sys.stdout.reconfigure(encoding="utf-8")
p = sys.argv[1]
b = open(p, "rb").read()
try:
    t = b.decode("utf-8")
except UnicodeDecodeError:
    t = b.decode("latin-1")
t = html.unescape(re.sub(r"<[^>]+>", "", t))
L = t.splitlines()
if len(sys.argv) > 2 and sys.argv[2].isdigit():
    a, z = int(sys.argv[2]), int(sys.argv[3])
    for i in range(a - 1, min(z, len(L))):
        print(i + 1, L[i])
else:
    rx = re.compile(sys.argv[2], re.I) if len(sys.argv) > 2 else None
    c = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    for i, l in enumerate(L):
        if rx and rx.search(l):
            for j in range(max(0, i - c), min(len(L), i + c + 1)):
                print(j + 1, L[j])
            print("--")
