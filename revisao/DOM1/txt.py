"""Revisão DOM1: HTML da Wikipédia (cache) -> texto simples. Uso: python -I revisao/DOM1/txt.py <arquivo no cache> [ini fim]"""
import re, html, sys
sys.stdout.reconfigure(encoding='utf-8')
def txt(f):
    t = open('data/cache/revisao/DOM1/' + f, encoding='utf-8').read()
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', t, flags=re.S)
    t = re.sub(r"data-mw='[^']*'", '', t); t = re.sub(r'data-mw="[^"]*"', '', t)
    t = re.sub(r'<br ?/?>', '\n', t); t = re.sub(r'</(tr|p|li|h\d|div)>', '\n', t); t = re.sub(r'</t[dh]>', ' | ', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t)); t = re.sub(r'[ \t]+', ' ', t); t = re.sub(r'\n\s*\n+', '\n', t)
    return t
if __name__ == '__main__':
    t = txt(sys.argv[1])
    if len(sys.argv) > 3:
        a, b = sys.argv[2], sys.argv[3]
        i = t.find(a); j = t.find(b, i + 1)
        print(t[i:j if j > 0 else i + 6000])
    else:
        print(t)
