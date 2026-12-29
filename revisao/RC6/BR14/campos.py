"""Campos que mudam por linha (dfd9b513 x commit), para edicoes e classificacao_final.

Uso: python revisao/RC6/BR14/campos.py <slug> <arquivo> [chave1,chave2]
"""
import csv, io, subprocess, sys

sys.stdout.reconfigure(encoding="utf-8")
slug, arq = sys.argv[1], sys.argv[2]
ch = (sys.argv[3] if len(sys.argv) > 3 else "temporada").split(",")
novo = subprocess.run(["git", "log", "-1", "--format=%h", "origin/main", "--", f"data/coleta/{slug}/pacote"],
                      capture_output=True, text=True).stdout.strip()


def ler(c):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


o = {tuple(r[k] for k in ch): r for r in ler("dfd9b513")}
n = {tuple(r[k] for k in ch): r for r in ler(novo)}
for k in sorted(set(o) | set(n)):
    a, b = o.get(k), n.get(k)
    if a == b:
        continue
    if a is None or b is None:
        print(k, "SÓ NO", "commit" if a is None else "site", b or a)
        continue
    for c in b:
        if a[c] != b[c]:
            if c == "observacao" and b[c].startswith(a[c]):
                print(k, c, "+ACRESCENTA:", b[c][len(a[c]):])
            else:
                print(k, c, repr(a[c]), "->", repr(b[c]))
