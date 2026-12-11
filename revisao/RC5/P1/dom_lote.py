# dump-dom e procura textos ruins na sub-aba visivel
import sys, re, os
from tela import rodar, texto
L = [l.split() for l in open(sys.argv[1], encoding="utf-8") if l.strip() and not l.startswith("#")]
for x in L:
    o = rodar(x[0], x[1], "1400", "dom")
    t = texto(o["dom"], None, 10**7)
    ruins = sorted(set(re.findall(r".{0,60}(?:nullº|NaN|\bnull\b|undefined).{0,60}", t)))
    print("==", x[0], x[1], "ruins:", len(ruins))
    for r in ruins[:8]: print("   ", r)
