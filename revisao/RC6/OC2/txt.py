# Converte página RSSSF do cache em texto (só leitura). Uso: python -I txt.py <arquivo>
import sys, re, html
sys.stdout.reconfigure(encoding="utf-8")
b = open(sys.argv[1], "rb").read()
try:
    t = b.decode("utf-8")
except UnicodeDecodeError:
    t = b.decode("cp1252", errors="replace")
t = re.sub(r"<[^>]+>", "", t)
print(html.unescape(t))
