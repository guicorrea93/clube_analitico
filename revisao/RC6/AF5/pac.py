"""Leitura do pacote atual e do pacote de um commit (só leitura; git show)."""
import csv, io, subprocess, os

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
BASE = {"civ-1": "1127f788c", "lby-1": "cc1fde253"}


def ler(slug, arq, commit=None):
    if commit is None:
        with open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq + ".csv"), encoding="utf-8") as f:
            return list(csv.DictReader(f))
    txt = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ,
                         capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(txt)))
