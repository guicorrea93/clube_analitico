"""BR25: os títulos de classificação final / geral da página (o regex _CLASSIFICACAO_FINAL do rsssf.py, mais 'standings' e
'table' com 'final'/'overall'/'general') e as 7 linhas seguintes. Uso: python -I final_pag.py <uf> <ano> [regex extra]."""
import sys, re, html, pathlib
uf, ano = sys.argv[1], sys.argv[2]
raiz = pathlib.Path(r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\coleta") / f"bra-{uf}-1" / "rsssfbrasil"
p = next(iter(sorted(raiz.glob(f"{uf}{ano}*.htm*"))))
b = p.read_bytes()
try: t = b.decode("utf-8")
except UnicodeDecodeError: t = b.decode("cp1252")
t = re.sub(r"<[^>]+>", "", t); t = html.unescape(t).replace("\r", "")
ls = [l for l in t.split("\n") if l.strip()]
rx = re.compile(sys.argv[3] if len(sys.argv) > 3 else
                r"(?i)final\s+(standings|table|placings|classification)|classifica\S*\s+(final|geral)|overall\s+(table|standings|classification)|general\s+table|final\s+phase\s+table|standings")
sys.stdout.reconfigure(encoding="utf-8")
n = int(sys.argv[4]) if len(sys.argv) > 4 else 7
for i, l in enumerate(ls):
    if rx.search(l):
        print(f"--- {i}: {l.strip()}")
        for x in ls[i + 1:i + 1 + n]:
            print("     " + x.rstrip())
