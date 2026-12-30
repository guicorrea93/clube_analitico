"""Revisão IDN1/CAM1 (30/12/2026): imprime o wikitext de um JSON da API da Wikipédia do cache. Uso: python -I revisao/IDN1/txt.py <arquivo> [inicio] [fim]"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
t = json.load(open(sys.argv[1], encoding='utf-8'))['parse']['wikitext']
t = t if isinstance(t, str) else t['*']
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(t)
print(t[a:b])
