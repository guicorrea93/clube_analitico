"""Mostra trechos de uma página da RSSSF (texto sem tags) em volta de palavras. Uso: python -I trecho.py arquivo palavra..."""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], encoding="latin-1").read()
t = html.unescape(re.sub(r"<[^>]+>", "", t))
for k in sys.argv[2:]:
    for m in re.finditer(k, t):
        print(f"--- {k}:", t[max(0, m.start() - 400):m.start() + 500])
