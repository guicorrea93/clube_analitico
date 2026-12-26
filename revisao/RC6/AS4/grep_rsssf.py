"""Procura um padrão (regex) no texto de uma página da RSSSF em cache e mostra o contexto.
Uso: python -I revisao/RC6/AS4/grep_rsssf.py arquivo padrão [n]"""
import re, html, sys
sys.stdout.reconfigure(encoding='utf-8')
b = open(sys.argv[1], 'rb').read()
s = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('latin-1')
s = html.unescape(re.sub(r'<[^>]+>', '', s))
n = int(sys.argv[3]) if len(sys.argv) > 3 else 150
for k, m in enumerate(re.finditer(sys.argv[2], s)):
    if k >= 12:
        break
    print(m.start(), '|', s[max(0, m.start() - n): m.start() + n].replace('\n', ' / '))
