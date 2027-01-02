"""BR36 (do BR33/pag.py): texto da página da RSSSF guardada no commit 518a58421 (data/coleta/bra-<uf>-1/rsssfbrasil/<uf><ano>*.htm).
Uso: python pag.py <uf> <ano> [de [até]] | [grep <regex>]"""
import sys, re, html, subprocess
sys.stdout.reconfigure(encoding="utf-8")
uf, ano = sys.argv[1], sys.argv[2]
REV = "dfaa0825b"
nomes = subprocess.run(["git", "ls-tree", "--name-only", f"{REV}:data/coleta/bra-{uf}-1/rsssfbrasil/"], capture_output=True,
                       text=True).stdout.split()
arq = sorted(n for n in nomes if n.startswith(f"{uf}{ano}"))
b = subprocess.run(["git", "show", f"{REV}:data/coleta/bra-{uf}-1/rsssfbrasil/{arq[0]}"], capture_output=True).stdout
try: t = b.decode("utf-8")
except UnicodeDecodeError: t = b.decode("cp1252")
t = re.sub(r"(?is)<(script|style).*?</\1>", "", t)
t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("﻿", "")
ls = t.split("\n")
if len(sys.argv) > 4 and sys.argv[3] == "grep":
    for i, l in enumerate(ls):
        if re.search(sys.argv[4], l, re.I): print(f"{i}: {l}")
else:
    de = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    ate = int(sys.argv[4]) if len(sys.argv) > 4 else len(ls)
    print(arq[0], len(ls), "linhas")
    for i in range(de, min(ate, len(ls))): print(f"{i}: {ls[i]}")
