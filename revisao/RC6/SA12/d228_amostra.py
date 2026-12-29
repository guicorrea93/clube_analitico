"""RC6 / SA12 (29/12): D-228 numa amostra: os jogos que perderam a data (06582ab0 -> commit atual) estão sob um intervalo
"[Mon d-d]" na página da RSSSF? E as linhas de ida e volta sob "[May 20-27]" ficaram com as duas datas?

Uso: python -I revisao/RC6/SA12/d228_amostra.py   (da raiz). Saída: revisao/RC6/SA12/d228_amostra_saida.txt
"""
import csv
import html
import io
import os
import random
import re
import subprocess
from collections import Counter

RAIZ = os.getcwd()
COMPS = {"arg-2": "c91955e24", "arg-3": "c91955e24", "uru-1": "9b13dd49c"}
PASTAS = {"arg-2": ["data/coleta/arg-2/rsssf", "data/coleta/arg-1/rsssf"],
          "arg-3": ["data/coleta/arg-3/rsssf", "data/coleta/arg-1/rsssf"],
          "uru-1": ["data/coleta/uru-1/rsssf"]}
INTERV = re.compile(r"\[\s*([A-Z][a-z]{2})\w*\.?\s+(\d{1,2})\s*[-/]\s*(?:([A-Z][a-z]{2})\w*\.?\s+)?(\d{1,2})\s*[,\]]")
SIMPLES = re.compile(r"^\s*\[\s*([A-Z][a-z]{2})\w*\.?\s+(\d{1,2})(?:,\s*\w+)?\s*\]\s*$")


def git(c, p):
    return subprocess.run(["git", "show", f"{c}:{p}"], capture_output=True, cwd=RAIZ).stdout.decode("utf-8")


def linhas(slug, pag):
    for d in PASTAS[slug]:
        p = os.path.join(RAIZ, d, pag + ".html")
        if os.path.exists(p):
            t = open(p, encoding="latin-1").read().split("\n")
            return [html.unescape(re.sub(r"<[^>]+>", "", x)) for x in t]
    return None


def cabecalho(L, n):
    """procura para trás (até 60 linhas) a 1ª linha só de colchete de data."""
    mes = r"\[(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d"
    for i in range(n - 2, max(0, n - 60), -1):  # o fonte_id do leitor conta 1 linha a mais
        s = L[i].strip()
        if re.search(mes, s) and (s.startswith("[") or re.match(r"(?i)^(round|fecha|jornada|matchday)\b", s)):
            return i + 1, s
    return None, ""


def main():
    random.seed(29)
    out = []
    for slug, c in COMPS.items():
        a = list(csv.DictReader(io.StringIO(git("06582ab0", f"data/coleta/{slug}/pacote/partidas.csv"))))
        b = list(csv.DictReader(io.StringIO(git(c, f"data/coleta/{slug}/pacote/partidas.csv"))))
        ia = {(p["temporada"], p["fonte_id"], p["mandante"], p["visitante"]): p for p in a}
        perdeu = [p for p in b if not p["data"] and "data entre" in p["observacao"]
                  and ia.get((p["temporada"], p["fonte_id"], p["mandante"], p["visitante"]), {}).get("data")]
        amostra = random.sample(perdeu, min(40, len(perdeu)))
        cont = Counter()
        out.append(f"===== {slug}: {len(perdeu)} jogos perderam a data pela D-228; amostra {len(amostra)}")
        for p in sorted(amostra, key=lambda x: x["fonte_id"]):
            m = re.match(r"rsssf:([^:]+):(\d+)", p["fonte_id"])
            if not m:
                cont["sem fonte_id rsssf"] += 1
                out.append(f"  ? {p['temporada']} {p['mandante']} x {p['visitante']} {p['fonte_id']}")
                continue
            L = linhas(slug, m.group(1))
            if L is None:
                cont["página fora do cache"] += 1
                continue
            n = int(m.group(2))
            i, cab = cabecalho(L, n)
            ok = bool(INTERV.search(cab))
            cont["intervalo" if ok else "NÃO é intervalo"] += 1
            era = ia[(p["temporada"], p["fonte_id"], p["mandante"], p["visitante"])]["data"]
            obs = re.search(r"data entre[^;|]*", p["observacao"])
            out.append(f"  {'ok ' if ok else 'XX '} {p['temporada']} {p['mandante']} x {p['visitante']} (era {era}) "
                       f"linha {n}: cabeçalho {i}: {cab!r} | nota: {obs.group(0) if obs else ''!r}")
        out.append(f"  resumo: {dict(cont)}")
        # ida e volta numa linha sob intervalo: ficaram com data?
        idv = Counter()
        for p in b:
            m = re.match(r"rsssf:([^:]+):(\d+)", p["fonte_id"])
            if not m:
                continue
            L = linhas(slug, m.group(1))
            if not L:
                continue
            n = int(m.group(2))
            s = L[n - 1] if n - 1 < len(L) else ""
            if len(re.findall(r"\b\d{1,2}-\d{1,2}\b", s)) >= 2:
                i, cab = cabecalho(L, n)
                if INTERV.search(cab):
                    idv["com data" if p["data"] else "SEM data"] += 1
        out.append(f"  linhas de ida e volta sob intervalo: {dict(idv)}")
    with open(os.path.join(RAIZ, "revisao", "RC6", "SA12", "d228_amostra_saida.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
