"""Revisão GUI1: despeja o texto das páginas da RSSSF da coleta (data/coleta/gui-1/rsssf/) com o número de linha do
leitor (coleta/gui-1/ler_rsssf.linhas, o mesmo do fonte_id "rsssf:<pag>:<linha>"), para ler as notas. Só leitura.
Uso (raiz): python -I revisao/GUI1/despejar.py <pasta_saida>"""
import os, sys
sys.path.insert(0, 'coleta/comum-africa'); sys.path.insert(0, 'coleta/gui-1')
sys.stdout.reconfigure(encoding='utf-8')
from ler_rsssf import linhas
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for f in sorted(os.listdir('data/coleta/gui-1/rsssf')):
    p = f[:-5]
    ls = linhas(p)
    open(os.path.join(out, p + '.txt'), 'w', encoding='utf-8').write('\n'.join(f'{i}: {l}' for i, l in enumerate(ls)))
    print(p, len(ls))
