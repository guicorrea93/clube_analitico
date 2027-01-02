"""BR32: mostra as linhas de uma página rsssfbrasil do cache (data/coleta/<slug>/rsssfbrasil/<pag>.htm) com um padrão, e o contexto.
Uso: python -I pg.py <slug> <pagina> <regex> [contexto]"""
import sys, re, html
sys.stdout.reconfigure(encoding="utf-8")
slug, pag, pad = sys.argv[1:4]; ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 2
raw = open(f"data/coleta/{slug}/rsssfbrasil/{pag}.htm", "rb").read()
try: t = raw.decode("utf-8")
except UnicodeDecodeError: t = raw.decode("cp1252", "replace")
t = html.unescape(re.sub(r"<[^>]+>", "", t)); L = t.splitlines()
for i, l in enumerate(L):
    if re.search(pad, l):
        print(f"--- {i}"); print("\n".join(L[max(0, i - ctx): i + ctx + 1]))
