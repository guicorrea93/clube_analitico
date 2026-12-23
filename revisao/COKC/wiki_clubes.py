"""Revisão do grupo de copas da Oceania (23/12/2026): trechos de honras de copa nas páginas de clubes da Wikipédia en (cache).
Só leitura. Uso (raiz): python -I revisao/COKC/wiki_clubes.py"""
import json, sys, glob, re, os
sys.stdout.reconfigure(encoding='utf-8')
for p in sorted([q for P in ('COKC', 'SAMC', 'ASAC', 'TGAC', 'TUVC') for q in glob.glob(f'data/cache/revisao/{P}/en_*.json')]):
    d = json.load(open(p, encoding='utf-8'))
    if 'parse' not in d:
        continue
    t = d['parse']['wikitext']
    t = t if isinstance(t, str) else t.get('*', '')
    for m in re.finditer(r"(?i)(tonga cup|challenge cup|samoa cup|president'?s cup|cook islands cup|knock ?-?out cup|knockout)[^\n]{0,200}(\n\*\*[^\n]*){0,2}", t):
        print(os.path.basename(p)[:34], '|', m.group(0)[:260].replace('\n', ' / '))
