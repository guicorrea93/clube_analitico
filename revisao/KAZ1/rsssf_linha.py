"""Revisão KAZ1/GEO1: procura numa página da RSSSF baixada pela coleta as linhas de jogo com dois nomes, com o
cabeçalho de rodada e a data que vêm antes. Uso: python -I revisao/KAZ1/rsssf_linha.py <arquivo> <padrão1> <padrão2>"""
import re, sys
sys.stdout.reconfigure(encoding='utf-8')
b = open(sys.argv[1], 'rb').read()
t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8') if b.count(b'\xc3') > 20 else b.decode('cp1252', 'replace')
p1, p2 = re.compile(sys.argv[2], re.I), re.compile(sys.argv[3], re.I)
rod = data = ''
for l in t.splitlines():
    m = re.match(r'\s*(Round \d+|Matchday \d+|\d+\. ?Round)', l)
    if m:
        rod = l.strip()
    m = re.search(r'\[([A-Z][a-z]{2} \d+[^\]]*)\]', l)
    if m:
        data = m.group(1)
    if p1.search(l) and p2.search(l) and re.search(r'\d+-\d+', l):
        print(f'{rod} | {data} | {l.strip()}')
