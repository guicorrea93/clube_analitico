"""Imprime o wikitexto de um arquivo do cache, sem marcação. python -I revisao/OCE/limpa.py <arquivo> [de] [ate]"""
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
a = sys.argv[2] if len(sys.argv) > 2 else None
if a:
    i = t.lower().find(a.lower()); t = t[i:] if i >= 0 else t
b = sys.argv[3] if len(sys.argv) > 3 else None
if b:
    j = t.lower().find(b.lower(), 10); t = t[:j] if j > 0 else t
t = re.sub(r'<ref[^>]*/>', '', t); t = re.sub(r'<ref.*?</ref>', '', t, flags=re.S)
t = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t)
t = re.sub(r'\{\{(?:fb|Fb|drapeau|Drapeau|flagicon|Flagicon)[^}]*\}\}', '', t)
t = re.sub(r"'''?", '', t)
t = re.sub(r'\n\|-\n', '\n', t)
t = re.sub(r'(style|align|bgcolor|width)="[^"]*"\s*\|', '', t)
t = re.sub(r'\n{2,}', '\n', t)
sys.stdout.reconfigure(encoding='utf-8')
print(t)
