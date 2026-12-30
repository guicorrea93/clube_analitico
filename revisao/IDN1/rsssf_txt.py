"""Revisão IDN1/CAM1 (30/12/2026): texto de uma página da RSSSF do cache da coleta, com as linhas que casam um padrão
(e contexto). Uso: python -I revisao/IDN1/rsssf_txt.py <arquivo> <regex> [contexto]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = html.unescape(re.sub(r'<[^>]+>', '', open(sys.argv[1], encoding='latin-1').read())).splitlines()
c = int(sys.argv[3]) if len(sys.argv) > 3 else 0
for i, l in enumerate(t):
    if re.search(sys.argv[2], l, re.I):
        print(f'{i}:', '\n'.join(t[max(0, i - c):i + c + 1])); print('--')
