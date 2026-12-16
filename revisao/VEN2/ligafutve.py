"""Revisão VEN2: lê as tabelas oficiais da Liga FUTVE (ligafutve.org/table/liga-futve-2-<ano>-...) do cache.
Uso: python -I revisao/VEN2/ligafutve.py <arquivo.html> ..."""
import re, html, sys
sys.stdout.reconfigure(encoding="utf-8")


def tabela(arq):
    t = open(arq, encoding="utf-8", errors="replace").read()
    i = t.find("<table"); j = t.find("</table>", i)
    out = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t[i:j], re.S):
        cel = [html.unescape(re.sub(r"<[^>]+>", " ", c)).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
        cel = [re.sub(r"\s+", " ", c) for c in cel]
        if len(cel) >= 10 and cel[0].isdigit():
            out.append({"pos": int(cel[0]), "clube": cel[1], "J": int(cel[2]), "V": int(cel[3]), "E": int(cel[4]), "D": int(cel[5]),
                        "GP": int(cel[6]), "GC": int(cel[7]), "P": int(cel[9])})
    return out


if __name__ == "__main__":
    for a in sys.argv[1:]:
        print("==", a)
        for r in tabela(a): print(r)
