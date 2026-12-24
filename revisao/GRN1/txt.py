"""Revisão GRN1 (24/12/2026): texto de uma página HTML baixada (sem tags), para ler. Só leitura.
Uso (raiz): python -I revisao/GRN1/txt.py <arquivo> [de] [até]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
t = re.sub(r'(?s)<(script|style)\b.*?</\1>', '', t)
t = re.sub(r'<(br|tr|p|li|h\d|div)\b[^>]*>', '\n', t, flags=re.I)
t = re.sub(r'</t[dh]>', ' | ', t, flags=re.I)
t = html.unescape(re.sub(r'<[^>]+>', '', t))
ls = [re.sub(r'[ \t]+', ' ', l).strip() for l in t.split('\n')]
ls = [l for l in ls if l and l != '|']
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(ls)
for i in range(a, min(b, len(ls))):
    print(i, ls[i])
