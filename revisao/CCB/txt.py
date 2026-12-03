"""Texto de uma página da RSSSF guardada pela coleta. Uso: python -I revisao/CCB/txt.py caminho [busca] [antes] [depois]"""
import re, sys, html
sys.stdout.reconfigure(encoding="utf-8")
b = open(sys.argv[1], "rb").read()
try: t = b.decode("utf-8")
except UnicodeDecodeError: t = b.decode("latin-1")
t = html.unescape(re.sub(r"<[^>]+>", "", t))
if len(sys.argv) > 2:
    a = int(sys.argv[3]) if len(sys.argv) > 3 else 500; d = int(sys.argv[4]) if len(sys.argv) > 4 else 2500
    for m in re.finditer(re.escape(sys.argv[2]), t):
        print("-----", m.start()); print(t[max(0, m.start()-a):m.start()+d])
else:
    print(t)
