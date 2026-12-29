"""Onde a página casa o DESCONTO/BONUS do punicoes.py (o que deixa passar o ajuste da classificação geral): uf ano..."""
import html, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "coleta/comum")
from punicoes import DESCONTO, BONUS
for arg in sys.argv[1:]:
    uf, ano = arg.split(":")
    for p in sorted(Path(f"data/coleta/bra-{uf}-1/rsssfbrasil").glob(f"*{ano}*")):
        b = p.read_bytes()
        try: t = b.decode("utf-8")
        except UnicodeDecodeError: t = b.decode("latin-1")
        t = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"(?i)<br\b[^>]*>", "\n", t)))
        for l in t.split("\n"):
            for nome, rx in (("DESC", DESCONTO), ("BONUS", BONUS)):
                if rx.search(l): print(f"{uf} {ano} {p.name} {nome}: {l.strip()[:170]}")
