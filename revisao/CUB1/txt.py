"""Revisão CUB1 (16/12/2026): mostra o texto de uma página da RSSSF baixada pela coleta (data/coleta/cub-1/rsssf/), com
número de linha; filtra por regex. Só leitura. Uso (raiz): python -I revisao/CUB1/txt.py cuba80 [regex] [ini] [fim]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
p = sys.argv[1]
rx = re.compile(sys.argv[2], re.I) if len(sys.argv) > 2 and sys.argv[2] else None
ini = int(sys.argv[3]) if len(sys.argv) > 3 else 1
fim = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
t = open(f'data/coleta/cub-1/rsssf/{p}.html', encoding='latin-1').read()
t = html.unescape(re.sub(r'<[^>]+>', '', t))
for i, l in enumerate(t.split('\n'), 1):
    if ini <= i <= fim and (rx is None or rx.search(l)):
        print(i, l)
