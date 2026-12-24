"""Revisão GRN1 (24/12/2026, revisor cc): texto de uma página da RSSSF da coleta (data/coleta/<slug>/rsssf/<nome>.html),
com o número da linha (contagem própria; a do fonte_id do pacote fica ~2 acima). Só leitura.
Uso (raiz): python -I revisao/GRN1/cc_txt.py <slug> <nome> [linha_ini linha_fim]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = open(f'data/coleta/{sys.argv[1]}/rsssf/{sys.argv[2]}.html', encoding='latin-1').read()
ls = t.split('\n')
a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, len(ls))
for i, l in enumerate(ls, 1):
    if a <= i <= b:
        print(i, html.unescape(re.sub(r'<[^>]+>', '', l)))
