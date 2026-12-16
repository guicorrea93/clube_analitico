"""Revisão DOM1: extrai as tabelas (class wikitable) de uma página da Wikipédia em cache, como listas de linhas.
Uso: python -I revisao/DOM1/tabelas_wiki.py <arquivo> [filtro]  (mostra as tabelas cujo texto contém o filtro)"""
import re, html, sys
from html.parser import HTMLParser
sys.stdout.reconfigure(encoding='utf-8')

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.tabs = []; s.pilha = []; s.cel = None; s.skip = 0
    def handle_starttag(s, tag, a):
        a = dict(a)
        if tag == 'table':
            s.pilha.append({'classe': a.get('class') or '', 'linhas': []})
        elif tag == 'tr' and s.pilha:
            s.pilha[-1]['linhas'].append([])
        elif tag in ('td', 'th') and s.pilha and s.pilha[-1]['linhas'] is not None:
            s.cel = []
            if not s.pilha[-1]['linhas']: s.pilha[-1]['linhas'].append([])
        elif tag in ('style', 'script', 'sup'):
            s.skip += 1
        elif tag == 'br' and s.cel is not None:
            s.cel.append(' ')
    def handle_endtag(s, tag):
        if tag == 'table' and s.pilha:
            s.tabs.append(s.pilha.pop())
        elif tag in ('td', 'th') and s.cel is not None and s.pilha:
            s.pilha[-1]['linhas'][-1].append(re.sub(r'\s+', ' ', ''.join(s.cel)).strip()); s.cel = None
        elif tag in ('style', 'script', 'sup'):
            s.skip = max(0, s.skip - 1)
    def handle_data(s, d):
        if s.cel is not None and not s.skip:
            s.cel.append(d)

def tabelas(arq):
    p = P(); p.feed(open('data/cache/revisao/DOM1/' + arq, encoding='utf-8').read())
    return [t for t in p.tabs if 'wikitable' in t['classe']]

if __name__ == '__main__':
    filtro = sys.argv[2] if len(sys.argv) > 2 else ''
    for k, t in enumerate(tabelas(sys.argv[1])):
        txt = str(t['linhas'])
        if filtro in txt:
            print(f'--- tabela {k}')
            for l in t['linhas']:
                print(' | '.join(l))
