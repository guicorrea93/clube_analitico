"""Revisão BRU1 (02/01/2027): página HTML da RSSSF (ou outra) em texto puro na saída. Uso: python -I revisao/BRU1/txt.py <arquivo> [enc]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
enc = sys.argv[2] if len(sys.argv) > 2 else 'latin-1'
t = open(sys.argv[1], encoding=enc, errors='replace').read()
print(html.unescape(re.sub(r'<[^>]+>', '', t)))
