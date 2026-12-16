"""RC5 AF2: mostra linhas de uma página da RSSSF guardada pela coleta (mesmo texto do rsssf_africa.texto()).
Uso: python -I revisao/RC5/AF2/ver.py <slug> <pagina> <linha (0-based, como o fonte_id)> [antes] [depois]
     python -I revisao/RC5/AF2/ver.py <slug> <pagina> re:<regex> [contexto]
"""
import html
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]


def texto(caminho):
    b = caminho.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", "ignore")
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"</?(p|h\d|tr|div)\b[^>]*>", "\n", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ").replace("\r", "")
    return [l.expandtabs(8).rstrip() for l in t.split("\n")]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    slug, pag, alvo = sys.argv[1:4]
    p = RAIZ / "data" / "coleta" / slug / "rsssf" / f"{pag}.html"
    ls = texto(p)
    if alvo.startswith("re:"):
        rx = re.compile(alvo[3:], re.I)
        ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 2
        for i, l in enumerate(ls):
            if rx.search(l):
                for k in range(max(0, i - ctx), min(len(ls), i + ctx + 1)):
                    print(f"{k:5d}{'>' if k == i else ' '} {ls[k]}")
                print("-----")
        return
    n = int(alvo)
    a = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    d = int(sys.argv[5]) if len(sys.argv) > 5 else 5
    for k in range(max(0, n - a), min(len(ls), n + d + 1)):
        print(f"{k:5d}{'>' if k == n else ' '} {ls[k]}")


if __name__ == "__main__":
    main()
