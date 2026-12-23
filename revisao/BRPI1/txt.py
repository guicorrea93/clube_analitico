"""Revisão BRPI1 (23/12/2026): texto simples de uma página do cache. Uso: python -I revisao/BRPI1/txt.py <arquivo> [codificação]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
b = open(sys.argv[1], 'rb').read()
enc = sys.argv[2] if len(sys.argv) > 2 else 'utf-8'
t = b.decode(enc, errors='replace')
t = re.sub(r'(?is)<(script|style).*?</\1>', ' ', t)
t = re.sub(r'(?i)<br\s*/?>|</(p|tr|div|li|h\d)>', '\n', t)
t = re.sub(r'(?i)</t[dh]>', ' | ', t)
t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
t = re.sub(r'[ \t\xa0]+', ' ', t)
t = re.sub(r'\n\s*\n+', '\n', t)
print(t)
