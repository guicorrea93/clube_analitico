"""BR25: a página sem as linhas de jogo (placar) nem as datas: só títulos, tabelas e notas. Uso: python -I estrutura.py uf ano [max]."""
import sys, re, html, pathlib
uf, ano = sys.argv[1], sys.argv[2]
raiz = pathlib.Path(r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\coleta") / f"bra-{uf}-1" / "rsssfbrasil"
p = next(iter(sorted(raiz.glob(f"{uf}{ano}*.htm*"))))
b = p.read_bytes()
try: t = b.decode("utf-8")
except UnicodeDecodeError: t = b.decode("cp1252")
t = re.sub(r"<[^>]+>", "", t); t = html.unescape(t).replace("\r", "")
jogo = re.compile(r"\S\s+\d{1,2}\s*[-x]\s*\d{1,2}\s+\S|\s-\s+[A-Z]|^\s*\[.*\]\s*$|^\s*\d{1,2}[-/][a-zA-Z0-9]{2,3}\b.*\d-\d|^\s*$|^\s*(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d", re.I)
tab = re.compile(r"^\s*\d{1,2}[.º°]")
n = 0
sys.stdout.reconfigure(encoding="utf-8")
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 120
for l in t.split("\n"):
    if tab.match(l) or not jogo.search(l):
        if l.strip() and not re.search(r"(?i)copyright|prepared|author|updated|acknowledgement|rights reserved|^\s*\d{4}\s*$", l):
            print(l.rstrip()[:110]); n += 1
            if n >= mx: break
