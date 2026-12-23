"""Linhas da seção "Segunda Categoría" das páginas da RSSSF (2002-2010) com cara de jogo (dois nomes e um placar, ou
n/p, awd, lt, bt, ou placar com letra) que não viraram jogo no pacote (fonte_id rsssf:<pág>:<linha>).
Uso: python -I revisao/ECU3/linhas_perdidas.py"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/ecu-3/pacote/"
usados = set()
for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    m = re.match(r"rsssf:(\w+):(\d+)", j["fonte_id"])
    if m: usados.add((m.group(1), int(m.group(2))))
pag = ["ecua02", "ecua03", "ecua04", "ecua05", "ecua06", "ecua07", "ecua08", "ecua09", "ecua2010"]
J = re.compile(r"^\s*[A-Za-zÀ-ÿ][^\[\]]{1,40}?\s+(\d+\s*-\s*[\dOo]+|[\dOo]+\s*-\s*\d+|\d{2}|n/p|awd|lt|bt|drw|w/o|abd|-)\s+[A-Za-zÀ-ÿ]")
for pg in pag:
    ls = open(f"data/coleta/ecu-1/rsssf/{pg}.html", encoding="latin-1").read().split("\n")
    ini = next((k for k, l in enumerate(ls) if "segunda categor" in l.lower()), None)
    if ini is None: continue
    # a linha do fonte_id não é sempre a do arquivo (+2 em 2004-2007, +10 em 2010): escolhe o deslocamento que casa mais
    cand = [k for k in range(ini, len(ls)) if J.match(re.sub(r"<[^>]*>", "", ls[k]))]
    desl = max(range(0, 30), key=lambda d: sum((pg, k + 1 + d) in usados for k in cand))
    prov = False
    for k in range(ini, len(ls)):
        l = re.sub(r"<[^>]*>", "", ls[k])
        low = l.lower()
        if re.match(r"\s*(campeonato provincial|copa credife)", low): prov = True
        if re.match(r"\s*(zonales|zonal de ascenso|zona 1|zona norte|north zone|first phase|primera fase)", low) and "provincial" not in low: prov = False
        if "about this document" in low or "list of champions" in low: break
        if J.match(l) and (pg, k + 1 + desl) not in usados and not re.search(r"\d+\s+\d+\s+\d+\s+\d+", l):
            print(f"{pg}:{k+1} (fonte_id {k+1+desl}){' (provincial)' if prov else ''}\t{l.strip()}")
