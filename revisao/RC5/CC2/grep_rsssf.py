"""RC5/CC2: grep em páginas RSSSF guardadas pela coleta (texto sem HTML). Uso: python -I revisao/RC5/CC2/grep_rsssf.py slug pagina regex [contexto]"""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
slug, pag, rx = sys.argv[1:4]; ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 0
b = open(f"data/coleta/{slug}/rsssf/{pag}.html", "rb").read()
try: t = b.decode("utf-8")
except UnicodeDecodeError: t = b.decode("latin-1")
t = html.unescape(re.sub(r"<[^>]+>", "", t)); L = t.splitlines()
for i, l in enumerate(L):
    if re.search(rx, l, re.I):
        for j in range(max(0, i - ctx), min(len(L), i + ctx + 1)): print(j, L[j])
        if ctx: print("--")
