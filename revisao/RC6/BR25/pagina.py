"""BR25: texto da página da RSSSF guardada pela coleta (data/coleta/bra-<uf>-1/rsssfbrasil/<uf><ano>.htm), sem as marcas.
Uso: python -I pagina.py <uf> <ano> [de [até]] (linhas)."""
import sys, re, html, pathlib
uf, ano = sys.argv[1], sys.argv[2]
raiz = pathlib.Path(r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\coleta") / f"bra-{uf}-1" / "rsssfbrasil"
p = next(iter(sorted(raiz.glob(f"{uf}{ano}*.htm*"))))
b = p.read_bytes()
try: t = b.decode("utf-8")
except UnicodeDecodeError: t = b.decode("cp1252")
t = re.sub(r"(?is)<(script|style).*?</\1>", "", t)
t = re.sub(r"<[^>]+>", "", t)
t = html.unescape(t).replace("\r", "")
ls = t.split("\n")
de = int(sys.argv[3]) if len(sys.argv) > 3 else 0
ate = int(sys.argv[4]) if len(sys.argv) > 4 else len(ls)
sys.stdout.reconfigure(encoding="utf-8")
for i in range(de, min(ate, len(ls))):
    print(f"{i}: {ls[i]}")
