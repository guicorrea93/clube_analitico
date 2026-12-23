# RC6/OC2: para cada linha de data que o leitor comum não aceita ("[Jun]", "[date?]", "[dates?]", "[Nov-3]", "[Mar ? (...)]",
# "[Oct 29]   texto;"), o jogo de baixo no PACOTE (pela fonte_id rsssf:<página>:<linha>): que data ficou. Só leitura.
import sys, re, glob, csv
from collections import Counter, defaultdict
sys.path.insert(0, "coleta/comum-oceania")
sys.stdout.reconfigure(encoding="utf-8")
import rsssf_oce as R
from pathlib import Path
MES = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
PAT = re.compile(r"^\[(?:" + MES + r"(?:/" + MES + r")?\s*\??|dates?\s*\??.*|dates? unknown.*|" + MES + r"\s*-\s*\d{1,2}|"
                 + MES + r"\s*\?\s*\(.*\)|" + MES + r"\s+\d{1,2}\]\s{2,}.*[^\]]|\?)\]?$", re.I)
LIGAS = ["nzl-1", "tah-1", "ncl-1", "fij-1", "png-1", "sol-1", "van-1", "cok-1", "sam-1"]
res = Counter()
for s in LIGAS:
    por_linha = defaultdict(list)
    for p in csv.DictReader(open(f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8-sig")):
        for f in p["fonte_id"].split("|"):
            m = re.match(r"rsssf:([^:]+):(\d+)$", f)
            if m:
                por_linha[(m.group(1), int(m.group(2)))].append(p)
    for f in sorted(glob.glob(f"data/coleta/{s}/rsssf/*.htm*")):
        pg = Path(f).stem
        L = R.texto(Path(f))
        for i, l in enumerate(L):
            x = l.strip()
            if not x.startswith("[") or not PAT.match(x) or R._linha_de_data(x) or R._data_com_texto(x):
                continue
            # jogos logo abaixo (até a próxima linha vazia, de data ou de rodada); fonte_id = índice da linha em rsssf_oce.texto
            for k in range(i + 1, min(i + 12, len(L))):
                y = L[k].strip()
                if not y or (y.startswith("[") and (R._linha_de_data(y) or R._data_com_texto(y) or PAT.match(y))) or re.match(r"(?i)^(round|rodada|\d+(st|nd|rd|th) round|journ)", y):
                    break
                for p in por_linha.get((pg, k), []):
                    tipo = "herdou data" if p["data"] else "sem data"
                    res[(s, tipo)] += 1
                    print(f"{s} {pg}:{i}: {x[:50]!r} -> {p['id']} {p['data'] or '(sem data)'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | obs={p['observacao'][:50]!r}")
            # jogo de cima com o texto da linha nos autores
            for k in range(max(0, i - 3), i):
                for p in por_linha.get((pg, k), []):
                    if x.strip("[] ")[:6] and x.strip("[] ")[:6] in p["gols_texto"]:
                        res[(s, "texto nos autores")] += 1
                        print(f"{s} {pg}:{i}: {x[:50]!r} NOS AUTORES DE {p['id']} {p['mandante']} x {p['visitante']}: gt={p['gols_texto'][:60]!r}")
print(dict(res))
