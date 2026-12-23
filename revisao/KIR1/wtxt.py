"""Revisão KIR1: imprime o wikitexto de um JSON da API da Wikipédia (cache). Uso: python -I revisao/KIR1/wtxt.py <arquivo.json>"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open(sys.argv[1], encoding='utf-8'))
print(d['parse']['title']); print(d['parse']['wikitext']['*'])
