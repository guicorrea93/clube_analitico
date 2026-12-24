"""Revisão do grupo de 24/12/2026: imprime o wikitext de uma página da Wikipédia do cache (JSON da API).
Uso (raiz): python -I revisao/ARU1/txt.py <arquivo.json> [trecho inicial] [n de caracteres]"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
t = json.load(open(sys.argv[1], encoding='utf-8'))
if 'error' in t:
    print('ERRO', t['error']); sys.exit()
w = t['parse']['wikitext']['*']
i = w.find(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else 0
print(w[max(i, 0):max(i, 0) + (int(sys.argv[3]) if len(sys.argv) > 3 else 20000)])
