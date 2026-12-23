"""Revisão COKC (23/12/2026): baixa artigos do Cook Islands News (cache) e mostra título, data e o texto do artigo.
Uso (raiz): python -I revisao/COKC/cin.py <id> [<id>...]"""
import re, sys, html
sys.path.insert(0, 'revisao/COKC')
from baixar import baixar
sys.stdout.reconfigure(encoding='utf-8')
for i in sys.argv[1:]:
    p, st = baixar('COKC', f'cin_p{i}.html', f'https://cookislandsnews.com/?p={i}')
    if not p:
        print(i, st); continue
    t = open(p, encoding='utf-8', errors='replace').read()
    x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<script.*?</script>', '', t))))
    m = re.search(r"(\S[^|]{5,120}) (Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday) (\d+ \w+ \d{4}) \| Written by", x)
    k = m.start() if m else 0
    fim = x.find('PO Box 15', k)
    print('##', i, '|', x[k:k + 1400] if m else x[:300])
    print()
