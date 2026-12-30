"""Imprime o trecho da página (cópia da coleta) depois do último título de classificação final.
Uso: python -I revisao/RC6/BR24/trecho.py <slug> <arquivo.htm> [n_chars] [titulo-regex]"""
import sys, re, html
sys.stdout.reconfigure(encoding="utf-8")
slug, arq = sys.argv[1], sys.argv[2]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 900
tit = sys.argv[4] if len(sys.argv) > 4 else r"(final\s+standings|classifica[cç][aã]o\s+(final|geral)|overall\s+table|final\s+table)"
raw = open(f"data/coleta/{slug}/rsssfbrasil/{arq}", "rb").read()
try: t = raw.decode("utf-8")
except UnicodeDecodeError: t = raw.decode("cp1252", "replace")
t = html.unescape(re.sub(r"<[^>]+>", "", t))
ms = list(re.finditer(tit, t, re.I))
print([m.group(0) for m in ms])
m = ms[-1]; print(t[m.start(): m.start() + n])
