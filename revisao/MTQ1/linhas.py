"""Revisão MTQ1/GLP1 (24/12/2026): mostra o texto da página da RSSSF da coleta (data/coleta/<slug>/rsssf/<pagina>.html, sem
as marcas HTML) em volta de um texto ou de um número de linha. Só leitura.
Uso (raiz): python -I revisao/MTQ1/linhas.py <slug> <pagina> <texto ou nº da linha> [linhas antes] [linhas depois]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
S, pag, alvo = sys.argv[1:4]
a = int(sys.argv[4]) if len(sys.argv) > 4 else 5
b = int(sys.argv[5]) if len(sys.argv) > 5 else 15
raw = open(f'data/coleta/{S}/rsssf/{pag}.html', encoding='latin-1').read()
L = html.unescape(re.sub(r'<[^>]+>', '', raw)).split('\n')
if alvo.isdigit():
    idx = [int(alvo) - 1]
else:
    idx = [i for i, l in enumerate(L) if alvo in l][:3]
for i in idx:
    for k in range(max(0, i - a), min(len(L), i + b)):
        print(f'{k + 1:5d}{">" if k == i else " "} {L[k]}')
    print('-----')
