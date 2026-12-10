"""RC5/CC2: autores de gol suspeitos (dígitos, '?', '(', '+', 'pen', 'penalties', 'half', 'Estadio', ']') no pacote atual e em fd10782e.
Uso: python -I revisao/RC5/CC2/autores_ruins.py  -> revisao/RC5/CC2/autores_ruins_saida.txt"""
import csv, io, re, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
RX = re.compile(r"\d|\?|\(|\)|\+|\bpen\b|peb|penalt|half|Estadio|\]|\[|�|Ã|simultan|^\W|\bog\b", re.I)
out = []
for slug in ["crc-1", "hon-1", "gua-1", "slv-1"]:
    for ref in ("fd10782e", None):
        if ref:
            r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/gols.csv"], capture_output=True)
            rows = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
        else:
            rows = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/gols.csv", encoding="utf-8", newline="")))
        c = Counter(g["jogador"] for g in rows if RX.search(g["jogador"] or ""))
        out.append(f"== {slug} {ref or 'atual'}: {sum(c.values())} gols com autor suspeito ({len(c)} nomes); total gols {len(rows)}")
        for n, k in c.most_common(): out.append(f"   {k}x {n!r}")
    for ref in ("fd10782e", None):
        if ref:
            r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/artilheiros.csv"], capture_output=True)
            rows = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
        else:
            rows = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/artilheiros.csv", encoding="utf-8", newline="")))
        col = "jogador" if rows and "jogador" in rows[0] else (list(rows[0].keys())[2] if rows else "")
        bad = [r for r in rows if RX.search(r.get(col, "") or "")]
        out.append(f"   artilheiros {ref or 'atual'} suspeitos: {[(r.get('temporada'), r.get(col)) for r in bad][:20]}")
open("revisao/RC5/CC2/autores_ruins_saida.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
