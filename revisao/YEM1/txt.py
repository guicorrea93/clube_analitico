"""Revisão YEM1 (02/01/2027): mostra o texto de uma página HTML (sem tags). Uso: python -I revisao/YEM1/txt.py <arquivo> [ini] [fim]"""
import re, html, sys
sys.stdout.reconfigure(encoding='utf-8')
b = open(sys.argv[1], 'rb').read()
try:
    t = b.decode('utf-8')
except UnicodeDecodeError:
    t = b.decode('cp1252', errors='replace')
t = re.sub(r'(?is)<(script|style).*?</\1>', '', t)
t = re.sub(r'<br\s*/?>', '\n', t)
t = re.sub(r'</(p|tr|div|h\d|li)>', '\n', t)
t = html.unescape(re.sub(r'<[^>]+>', '', t))
t = re.sub(r'\n\s*\n+', '\n', t)
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
z = int(sys.argv[3]) if len(sys.argv) > 3 else len(t)
print(t[a:z])
