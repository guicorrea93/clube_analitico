"""Mostra linhas (sem tags) de uma página baixada: ver.py <arquivo> <ini> <fim> | ver.py <arquivo> /regex/"""
import re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
if "<pre" in t.lower() or "<html" in t.lower():
    t = re.sub(r"<[^>]+>", "", t)
L = t.split("\n")
if sys.argv[2].startswith("/"):
    rx = re.compile(sys.argv[2].strip("/"))
    for i, l in enumerate(L):
        if rx.search(l):
            print(i + 1, l[:160])
else:
    a, b = int(sys.argv[2]), int(sys.argv[3])
    for i in range(a - 1, min(b, len(L))):
        print(i + 1, L[i])
