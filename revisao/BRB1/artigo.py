"""Revisão BRB1 (24/12/2026): texto de um artigo de jornal guardado em data/cache/revisao/BRB1/ (título, data e os parágrafos
<p>). Só leitura. Uso (raiz): python -I revisao/BRB1/artigo.py <arquivo> [max_chars]"""
import html, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = open('data/cache/revisao/BRB1/' + sys.argv[1], encoding='utf-8', errors='ignore').read()
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 2500
tit = re.search(r'<meta property="og:title" content="([^"]*)"', t)
dt = re.search(r'"datePublished":"([^"]+)"', t) or re.search(r'article:published_time" content="([^"]+)"', t)
print('TÍTULO:', html.unescape(tit.group(1)) if tit else '?', '| DATA:', dt.group(1) if dt else '?')
t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', t, flags=re.S)
ps = [html.unescape(re.sub(r'<[^>]+>', '', p)).strip() for p in re.findall(r'<p[^>]*>(.*?)</p>', t, re.S)]
txt = '\n'.join(p for p in ps if len(p) > 40)
print(txt[:mx])
