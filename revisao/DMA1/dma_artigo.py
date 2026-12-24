"""Revisão DMA1 (24/12/2026): texto de um artigo de imprensa do cache (data/cache/revisao/DMA1/<arq>): título, data publicada
(meta article:published_time ou <time>) e os parágrafos <p>. Só leitura.
Uso (raiz): python -I revisao/DMA1/dma_artigo.py <arq> [<arq> ...] [--grep palavra]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
args = sys.argv[1:]
g = None
if '--grep' in args:
    i = args.index('--grep'); g = args[i + 1]; args = args[:i] + args[i + 2:]
for a in args:
    t = open('data/cache/revisao/DMA1/' + a, 'rb').read().decode('utf-8', 'replace')
    tit = re.search(r'<title>(.*?)</title>', t, re.S)
    d = re.search(r'article:published_time"\s+content="([^"]+)"', t) or re.search(r'<time[^>]*datetime="([^"]+)"', t) \
        or re.search(r'"datePublished"\s*:\s*"([^"]+)"', t)
    print('=====', a, '|', html.unescape(tit.group(1).strip()) if tit else '', '|', d.group(1) if d else 'sem data')
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', t, flags=re.S | re.I)
    for p in re.findall(r'<p[^>]*>(.*?)</p>', t, re.S):
        s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', p))).strip()
        if len(s) > 30 and (not g or re.search(g, s, re.I)):
            print('  ', s)
