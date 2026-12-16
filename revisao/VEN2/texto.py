"""Revisão VEN2: HTML -> texto (linhas de tabela separadas por " | "). Uso: python -I revisao/VEN2/texto.py <html> [inicio] [tamanho]"""
import re, html, sys
sys.stdout.reconfigure(encoding="utf-8")


def texto(arq):
    t = open(arq, encoding="utf-8", errors="replace").read()
    t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", t)
    t = re.sub(r"(?i)</t[dh]>", " | ", t)
    t = re.sub(r"(?i)<tr[^>]*>|<br\s*/?>|</p>|</li>|</h\d>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t\xa0]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t


if __name__ == "__main__":
    x = texto(sys.argv[1])
    if len(sys.argv) > 2 and not sys.argv[2].isdigit():
        k = x.find(sys.argv[2]); x = x[max(k, 0):]
    elif len(sys.argv) > 2:
        x = x[int(sys.argv[2]):]
    print(x[: int(sys.argv[3]) if len(sys.argv) > 3 else 6000])
