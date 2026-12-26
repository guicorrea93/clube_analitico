# Mostra o texto de uma página da RSSSF do cache da coleta (só leitura).
# Uso: python -I revisao/RC6/BR6/pg.py <uf> <ano> [de] [ate] [regex]
import re, html, sys, os
sys.stdout.reconfigure(encoding="utf-8")
uf, ano = sys.argv[1], sys.argv[2]
raiz = os.path.join(os.getcwd(), "data", "coleta", f"bra-{uf}-1", "rsssfbrasil")
b = open(os.path.join(raiz, f"{uf}{ano}.htm"), "rb").read()
try:
    t = b.decode("utf-8")
except UnicodeDecodeError:
    t = b.decode("latin-1")
t = html.unescape(re.sub(r"<[^>]+>", "", t))
L = t.splitlines()
de = int(sys.argv[3]) if len(sys.argv) > 3 else 0
ate = int(sys.argv[4]) if len(sys.argv) > 4 else len(L)
rx = re.compile(sys.argv[5], re.I) if len(sys.argv) > 5 else None
for i, l in enumerate(L[de:ate], de):
    if rx is None or rx.search(l):
        print(i, l)
