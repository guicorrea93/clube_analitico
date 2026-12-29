"""Linhas de tabela (posição, nome, números) de um clube e cabeçalhos de seção, na página RSSSF: uf arquivo regex_nome"""
import html, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
uf, arq, padrao = sys.argv[1], sys.argv[2], sys.argv[3]
b = (Path(f"data/coleta/bra-{uf}-1/rsssfbrasil") / arq).read_bytes()
try: t = b.decode("utf-8")
except UnicodeDecodeError: t = b.decode("latin-1")
t = re.sub(r"(?i)<br\b[^>]*>", "\n", t); t = re.sub(r"(?i)</t[dh]>", "  ", t); t = re.sub(r"(?i)</tr>", "\n", t)
t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").expandtabs(8)
sec = ""
for i, l in enumerate(t.split("\n")):
    s = l.strip()
    if re.match(r"^[A-Z][A-Z0-9 ,'()\-/ºª]{4,}:?$", s) or re.search(r"(?i)standings|classifica|table|tabela|deduct|punid|descont|bonus|extra point|pontos extra|perdeu|lost \d", s):
        print(f"{i:5d}: {s}")
    if re.match(r"^\s*\d+\s*[.ºo]?\s*" , l) and re.search(padrao, l, re.I) and re.search(r"\d+\s*[-x]\s*\d+", l):
        print(f"{i:5d}: >>> {l}")
