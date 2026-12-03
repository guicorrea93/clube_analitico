"""Mostra o texto de uma página baixada (RSSSF etc.). Uso: python -I revisao/BRC/txt.py <arquivo> [ini] [fim] [termo]"""
import sys, re, html
t = open(sys.argv[1], 'rb').read()
try:
    t = t.decode('utf-8')
except UnicodeDecodeError:
    t = t.decode('cp1252', errors='replace')
t = html.unescape(re.sub(r'<[^>]+>', '', t))
if len(sys.argv) > 4:
    i = t.find(sys.argv[4]); t = t[max(0, i - 200):]
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(t)
sys.stdout.reconfigure(encoding='utf-8')
print(t[a:b])
