# -*- coding: utf-8 -*-
"""RC6/AS20: ajuda para ler o pacote de um commit (git show). Uso em scripts: from pk import P; P('idn-1','c1ee7ee73','partidas')
Na linha de comando: python pk.py <slug> <commit> <arquivo> <temporada|*> [texto a procurar ...]"""
import csv, io, subprocess, sys

ATUAL = {"idn-1": "c1ee7ee73", "kuw-1": "98d61c848", "irq-1": "8f7115acd", "vie-1": "e705f364c", "cam-1": "d0c890a47"}
BASE = {"idn-1": "e025d6539", "kuw-1": "38c81fa11", "irq-1": "163fa383c", "vie-1": "3b733cb9c", "cam-1": "8cc9b2b6f"}


def P(slug, commit, arq):
    commit = {"a": ATUAL, "b": BASE}.get(commit, {}).get(slug, commit)
    ext = "json" if arq == "competicao" else "csv"
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.{ext}"], capture_output=True)
    if ext == "json":
        return r.stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


if __name__ == "__main__":
    slug, commit, arq, temp = sys.argv[1:5]
    termos = sys.argv[5:]
    for x in P(slug, commit, arq):
        if temp != "*" and x.get("temporada") != temp:
            continue
        s = " | ".join(f"{v}" for v in x.values())
        if all(t.lower() in s.lower() for t in termos):
            print(s[:700])
