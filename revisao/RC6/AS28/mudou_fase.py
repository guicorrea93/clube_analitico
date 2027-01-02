# -*- coding: utf-8 -*-
"""RC6/AS28: linhas da classificação cuja posição mudou (base x alvo), com a fase da observação e o formato da edição.
Uso: python revisao/RC6/AS28/mudou_fase.py <slug> <base> <alvo>  (só leitura)"""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
slug, b, a = sys.argv[1:4]
def ler(c, f):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{f}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
ed = {e["temporada"]: e for e in ler(a, "edicoes")}
B = {(r["temporada"], r["clube"]): r["posicao"] for r in ler(b, "classificacao_final")}
for r in ler(a, "classificacao_final"):
    k = (r["temporada"], r["clube"])
    if B.get(k) != r["posicao"]:
        print(f"{r['temporada']} | {ed[r['temporada']]['formato'][:70]} | {B.get(k)} -> {r['posicao']} {r['clube']} | {r['observacao'][:60]}")
