"""Revisão BRB1 (24/12/2026): lista (data, título, URL) dos artigos numa página de busca do nationnews.com ou do barbadosfa.com
guardada em data/cache/revisao/BRB1/. Só leitura. Uso (raiz): python -I revisao/BRB1/titulos_busca.py <arquivo> [filtro_regex]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = open('data/cache/revisao/BRB1/' + sys.argv[1], encoding='utf-8', errors='ignore').read()
flt = re.compile(sys.argv[2], re.I) if len(sys.argv) > 2 else None
vistos = set()
for m in re.finditer(r'<a[^>]+href="(https://(?:www\.)?(?:nationnews|barbadosfa)\.com/[^"]+)"[^>]*>(.*?)</a>', t, re.S):
    u, tit = m.group(1), html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
    if not tit or u in vistos or not re.search(r'/20\d\d/|/news/', u):
        continue
    if flt and not flt.search(tit + ' ' + u):
        continue
    vistos.add(u)
    print(u, '|', tit[:120])
