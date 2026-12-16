"""Revisão LBY1: mostra o texto de uma página da RSSSF guardada pela coleta (data/coleta/lby-1/rsssf/<pag>.html), com
o número da linha. Só leitura. Uso (raiz): python -I revisao/LBY1/ver_rsssf.py lib2014 [linha_ini] [linha_fim] [regex]"""
import sys, re, html
sys.stdout.reconfigure(encoding='utf-8')
pag = sys.argv[1]
raw = open(f'data/coleta/lby-1/rsssf/{pag}.html', 'rb').read()
try:
    t = raw.decode('utf-8')
except UnicodeDecodeError:
    t = raw.decode('latin-1')
t = html.unescape(re.sub(r'<[^>]+>', '', t))
ls = t.split('\n')
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(ls)
rx = re.compile(sys.argv[4]) if len(sys.argv) > 4 else None
for i, l in enumerate(ls[a:b], a):
    if rx is None or rx.search(l):
        print(i, l)
