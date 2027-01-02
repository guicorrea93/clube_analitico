"""Revisão MNG1 (02/01/2027): converte as páginas da RSSSF guardadas pela coleta em texto (uma .txt por página, na pasta
de saída) e imprime as linhas de tabela com marca de queda/acesso e as linhas NB, para conferir os rebaixados edição a edição.
Só leitura das páginas. Uso (raiz): python -I revisao/MNG1/tabelas_rsssf.py <pasta rsssf> <pasta de saída>"""
import html, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
pasta, saida = sys.argv[1], sys.argv[2]
os.makedirs(saida, exist_ok=True)
PAL = re.compile(r'relegat|promot|withdr|expel|exclu|annul|folded|disband|merged|reprieve|remain|\[R\]|\[P\]|requalif|dissolv|demot|playoff|play-off', re.I)
for a in sorted(f for f in os.listdir(pasta) if f.endswith('.html')):
    raw = open(os.path.join(pasta, a), 'rb').read()
    try:
        t = raw.decode('utf-8')
    except UnicodeDecodeError:
        t = raw.decode('cp1252', errors='replace')
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    open(os.path.join(saida, a[:-5] + '.txt'), 'w', encoding='utf-8').write(t)
    print('=====', a)
    vistos = set()
    for s in t.splitlines():
        if PAL.search(s) and s.strip() not in vistos:
            vistos.add(s.strip()); print('  ', s.strip()[:170])
