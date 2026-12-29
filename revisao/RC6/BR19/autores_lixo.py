"""Autores suspeitos em gols.csv (fa589a5a9) nos 7 estaduais do BR19: sufixo p/pen/og/c, '?', U+FFFD, 'Ã', parêntese,
colchete, ';' e dígitos. Uso: python revisao/RC6/BR19/autores_lixo.py"""
import csv, io, subprocess, sys, re, collections
sys.stdout.reconfigure(encoding="utf-8")
for s in ["rr", "ro", "pi", "ac", "es", "to", "ap"]:
    for rev in ("6121ddd97", "fa589a5a9"):
        r = subprocess.run(["git", "show", f"{rev}:data/coleta/bra-{s}-1/pacote/gols.csv"], capture_output=True)
        c = collections.Counter()
        for g in csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))):
            j = g["jogador"]
            if re.search(r"\s(p|pen|og|c|pk)$|[?\ufffd()\[\];]|Ã|\d", j):
                c[(g["partida_id"][:4], j, g["tipo"])] += 1
        print(f"bra-{s}-1 {rev}: {sum(c.values())} gols: {sorted(c.items())}")
