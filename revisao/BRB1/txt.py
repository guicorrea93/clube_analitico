"""Revisão BRB1 (copiado de revisao/VIN1/txt.py em 24/12/2026; copiado de revisao/ATG1/txt.py em 16/12/2026; copiado de revisao/PUR1/txt.py em 16/12/2026; copiado de revisao/GUY1/txt.py em 16/12/2026): página da RSSSF da coleta (data/coleta/brb-1/rsssf/<arq>) ou do cache da revisão
(data/cache/revisao/BRB1/<arq>) -> texto simples, com o número da linha. Só leitura.
Uso (raiz): python -I revisao/BRB1/txt.py <arquivo> [linha_ini linha_fim]
Arquivos .json do cache (API da Wikipédia): imprime o wikitext."""
import html, json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
f = sys.argv[1]
p = 'data/coleta/brb-1/rsssf/' + f
if not os.path.exists(p):
    p = 'data/cache/revisao/BRB1/' + f
b = open(p, 'rb').read()
if f.endswith('.json'):
    w = json.loads(b.decode('utf-8'))['parse']['wikitext']
    print(w['*'] if isinstance(w, dict) else w)
    sys.exit()
try:
    t = b.decode('utf-8')
except UnicodeDecodeError:
    t = b.decode('latin-1')
t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', t, flags=re.S | re.I)
t = html.unescape(re.sub(r'<[^>]+>', '', t))
ls = t.split('\n')
a, z = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, len(ls))
for i in range(a - 1, min(z, len(ls))):
    print(f'{i + 1:5d} {ls[i]}')
