"""Revisão CIV1: mostra linhas das páginas da RSSSF já baixadas pela coleta (data/coleta/civ-1/rsssf/), como o leitor da
coleta as numera (coleta/civ-1/ler_rsssf.linhas, só leitura). Uso: python -I revisao/CIV1/linha.py ivo2018:255 [ctx]
(vários ids separados por vírgula)."""
import sys
sys.path.insert(0, 'coleta/comum-africa')
sys.path.insert(0, 'coleta/civ-1')
from ler_rsssf import linhas
sys.stdout.reconfigure(encoding='utf-8')
ctx = int(sys.argv[2]) if len(sys.argv) > 2 else 3
for alvo in sys.argv[1].split(','):
    pag, lin = alvo.replace('rsssf:', '').split(':')
    ls = linhas(pag)
    lin = int(lin)
    print(f'--- {pag}:{lin}')
    for k in range(max(0, lin - ctx), min(len(ls), lin + ctx + 1)):
        print(f"{'>' if k == lin else ' '}{k}: {ls[k]}")
