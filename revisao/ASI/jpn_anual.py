"""Compara a ordem da classificação final do banco com a tabela anual (年間順位) da Wikipédia ja."""
import sqlite3, sys, os, re, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.getcwd(), "revisao", "ASI"))
from jpn_nomes import nome
import baixar
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def titulo(y):
    return f"{y}年のJリーグ" if y <= 1998 else (f"{y}年のJリーグ ディビジョン1" if y <= 2014 else f"{y}年のJ1リーグ")
for y in [int(a) for a in sys.argv[1:]]:
    arq = baixar.pegar("https://ja.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo(y)) + "&action=raw")
    s = open(arq, encoding="utf-8").read()
    i = s.find("=== 年間")
    if i < 0: i = s.find("年間順位")
    j = s.find("|}", i)
    bloco = s[i:j]
    w = []
    for m in re.finditer(r"\{\{[Ff]b cl2? team\s*\|p=\s*([^|]*?)\s*\|t=\s*([^|}]+)", bloco):
        w.append(nome(m.group(2)) or m.group(2))
    if not w:
        for row in bloco.split("|-")[1:]:
            for x in re.split(r"\|\||\n\|", row):
                if nome(x): w.append(nome(x)); break
    b = [r[0] for r in c.execute("""select cl.nome from classificacao_final cf join clube cl using(clube_id)
        join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug='jpn-1' and e.temporada=? order by posicao""", (str(y),))]
    print(y, "IGUAL" if w == b else "DIFERENTE", len(w), len(b))
    if w != b:
        for k in range(max(len(w), len(b))):
            print("   ", k + 1, w[k] if k < len(w) else "-", "|", b[k] if k < len(b) else "-", "" if (k < len(w) and k < len(b) and w[k] == b[k]) else "  <==")
