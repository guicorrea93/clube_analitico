"""Texto simples de uma página HTML do cache (tabelas viram linhas com ' | '). Uso: python -I revisao/URU3/texto.py <arquivo>"""
import re, sys, html
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], encoding=sys.argv[2] if len(sys.argv) > 2 else "utf-8", errors="replace").read()
t = re.sub(r"(?s)<(script|style).*?</\1>", "", t)
t = re.sub(r"(?i)</t[dh]>", " | ", t)
t = re.sub(r"(?i)<br\s*/?>|</tr>|</p>|</li>|</h\d>", "\n", t)
t = re.sub(r"<[^>]+>", "", t)
t = html.unescape(t)
t = re.sub(r"[ \t]+", " ", t)
print(re.sub(r"\n\s*\n+", "\n", t))
