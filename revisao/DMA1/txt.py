"""Revisão DMA1: mostra o texto de uma página da RSSSF da coleta (data/coleta/dma-1/rsssf/<nome>.html), com o número da linha.
Uso (raiz): python -I revisao/DMA1/txt.py <nome> [linha_ini linha_fim]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = open(f'data/coleta/dma-1/rsssf/{sys.argv[1]}.html', encoding='latin-1').read()
ls = t.split('\n')
a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, len(ls))
for i, l in enumerate(ls, 1):
    if a <= i <= b:
        print(i, html.unescape(re.sub(r'<[^>]+>', '', l)))
