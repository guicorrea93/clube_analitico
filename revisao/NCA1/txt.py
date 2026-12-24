"""Revisão NCA1 (24/12/2026): imprime o wikitext de um JSON da API da Wikipédia (cache). Uso: python -I revisao/NCA1/txt.py <arquivo> [ini] [fim]"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open(sys.argv[1], encoding='utf-8'))
t = d['parse']['wikitext'] if isinstance(d['parse']['wikitext'], str) else d['parse']['wikitext']['*']
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(t)
print(t[a:b])
