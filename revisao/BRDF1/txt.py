"""Texto de uma página (RSSSF da coleta ou do cache): python -I revisao/BRDF1/txt.py <arquivo> [de] [até]"""
import re, html, sys
sys.stdout.reconfigure(encoding='utf-8')
b = open(sys.argv[1], 'rb').read()
try:
    t = b.decode('utf-8')
except UnicodeDecodeError:
    t = b.decode('latin-1')
t = html.unescape(re.sub(r'<[^>]+>', '', t))
i = int(sys.argv[2]) if len(sys.argv) > 2 else 0
j = int(sys.argv[3]) if len(sys.argv) > 3 else len(t)
print(t[i:j])
