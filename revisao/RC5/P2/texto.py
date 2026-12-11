"""Texto de um DOM salvo (sem script/style; só seções sem 'hidden')."""
import sys, re, html
from html.parser import HTMLParser
sys.stdout.reconfigure(encoding='utf-8')
VOID = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'wbr', 'area', 'col', 'embed', 'param', 'track'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.pilha = []; s.out = []
    def handle_starttag(s, t, a):
        if t in VOID: return
        a = dict(a)
        esc = t in ('script', 'style', 'template') or 'hidden' in a or 'vazia' in (a.get('class') or '').split()
        s.pilha.append(esc)
        if t in ('div', 'p', 'tr', 'li', 'section', 'h1', 'h2', 'h3', 'td', 'th', 'small', 'span', 'b'): s.out.append('\n' if t in ('div','p','tr','li','section','h1','h2','h3') else ' ')
    def handle_endtag(s, t):
        if t in VOID: return
        if s.pilha: s.pilha.pop()
    def handle_data(s, d):
        if not any(s.pilha): s.out.append(d)
p = P(); p.feed(open(sys.argv[1], encoding='utf-8', errors='replace').read())
t = re.sub(r'[ \t]+', ' ', ''.join(p.out)); t = re.sub(r'\n\s*\n+', '\n', t)
open(sys.argv[1][:-5] + '.txt', 'w', encoding='utf-8').write(t)
print(sys.argv[1][:-5] + '.txt', len(t))
