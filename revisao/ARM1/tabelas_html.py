"""Revisão ARM1/AZE1/MDA1: extrai as tabelas (wikitable) de uma página HTML em listas de células (texto).
Uso: python -I revisao/ARM1/tabelas_html.py <arquivo.html> [indice_da_tabela]"""
import html, re, sys
from html.parser import HTMLParser


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tabs, self.pilha, self.cel, self.lin = [], [], None, None
        self.skip = 0

    def handle_starttag(self, t, a):
        a = dict(a)
        if t == 'table':
            self.pilha.append([])
        elif t == 'tr' and self.pilha:
            self.lin = []
        elif t in ('td', 'th') and self.pilha:
            self.cel = []
            self.span = int(re.sub(r'\D', '', a.get('colspan', '1')) or 1)
            self.rspan = int(re.sub(r'\D', '', a.get('rowspan', '1')) or 1)
            self.estilo = (a.get('style') or '') + ' ' + (a.get('class') or '')
        elif t in ('sup', 'style') :
            self.skip += 1
        elif t == 'br' and self.cel is not None:
            self.cel.append(' ')

    def handle_endtag(self, t):
        if t in ('sup', 'style') and self.skip:
            self.skip -= 1
        elif t in ('td', 'th') and self.cel is not None and self.lin is not None:
            txt = re.sub(r'\s+', ' ', ''.join(self.cel)).strip()
            self.lin.append((txt, self.span, self.rspan, self.estilo))
            self.cel = None
        elif t == 'tr' and self.lin is not None and self.pilha:
            self.pilha[-1].append(self.lin)
            self.lin = None
        elif t == 'table' and self.pilha:
            self.tabs.append(self.pilha.pop())

    def handle_data(self, d):
        if self.cel is not None and not self.skip:
            self.cel.append(d)


def tabelas(cam, estilo=False):
    p = P()
    p.feed(open(cam, encoding='utf-8', errors='replace').read())
    out = []
    for t in p.tabs:
        # expande rowspan/colspan
        grade, pend = [], {}
        for lin in t:
            row, c, k = [], 0, 0
            while k < len(lin) or c in pend:
                if c in pend:
                    txt, n = pend[c]
                    row.append(txt)
                    if n > 1:
                        pend[c] = (txt, n - 1)
                    else:
                        del pend[c]
                    c += 1
                    continue
                txt, sp, rs, es = lin[k]
                k += 1
                for _ in range(sp):
                    row.append((txt, es) if estilo else txt)
                    if rs > 1:
                        pend[c] = ((txt, es) if estilo else txt, rs - 1)
                    c += 1
            grade.append(row)
        out.append(grade)
    return out


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    ts = tabelas(sys.argv[1])
    sel = [int(sys.argv[2])] if len(sys.argv) > 2 else range(len(ts))
    for i in sel:
        print(f'### tabela {i} ({len(ts[i])} linhas)')
        for r in ts[i][:80]:
            print(' | '.join(r))
