"""BR28: mostra o texto da página da RSSSF (data/coleta/bra-<uf>-1/rsssfbrasil/<uf><ano>.htm) em volta de um título.
Uso: python -I ver.py <uf> <ano> <regex do título> [linhas depois=40] [ocorrência=todas] [linhas antes=3]"""
import re, html, sys, pathlib
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
uf, ano, rx = sys.argv[1], sys.argv[2], sys.argv[3]
dep = int(sys.argv[4]) if len(sys.argv) > 4 else 40
antes = int(sys.argv[6]) if len(sys.argv) > 6 else 3
p = sorted(pathlib.Path(rf"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\coleta\bra-{uf}-1\rsssfbrasil").glob(f"{uf}{ano}*.htm*"))[0]
b = p.read_bytes()
try:
    t = b.decode("utf-8")
except UnicodeDecodeError:
    t = b.decode("cp1252", "replace")
ls = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").split("\n")
ocs = [i for i, l in enumerate(ls) if re.search(rx, l, re.I)]
if len(sys.argv) > 5 and sys.argv[5] != "all":
    ocs = [ocs[int(sys.argv[5])]]
print(f"{p.name}: {len(ls)} linhas; ocorrências {ocs}")
for i in ocs:
    print(f"----- linha {i}")
    print("\n".join(x.rstrip() for x in ls[max(0, i - antes):i + dep] if x.strip()))
