"""Revisão NCA1 (24/12/2026): texto de uma página HTML do cache, com filtro opcional. Uso: python -I revisao/NCA1/html_txt.py <arq> [regex]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
t = re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', t)
t = html.unescape(re.sub(r'<[^>]+>', '\n', t))
ls = [l.strip() for l in t.split('\n') if l.strip()]
if len(sys.argv) > 2:
    ls = [l for l in ls if re.search(sys.argv[2], l, re.I)]
print('\n'.join(ls))
