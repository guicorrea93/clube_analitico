"""Recorta de um wikitext a seção cujo título casa com a regex, até o próximo título do mesmo nível ou maior.
Uso: python -I revisao/PERTI/fatia.py <arquivo> <regex do título> <saída>"""
import re, sys
txt = open(sys.argv[1], encoding="utf-8").read()
ls = txt.split("\n"); out = []; nivel = None
for l in ls:
    m = re.match(r"^(=+)\s*(.*?)\s*=+\s*$", l)
    if m:
        n = len(m.group(1))
        if nivel is None and re.search(sys.argv[2], m.group(2), re.I): nivel = n; out.append(l); continue
        if nivel is not None and n <= nivel: break
    if nivel is not None: out.append(l)
open(sys.argv[3], "w", encoding="utf-8").write("\n".join(out))
print(len(out), "linhas")
