# RC6/OC2: linhas "[...]" com cara de data que o leitor comum (rsssf_oce) ainda não aceita, nas páginas RSSSF do cache
# das 9 ligas. Só leitura (importa o leitor da coleta, não altera nada).
import sys, re, glob, html
from collections import Counter
sys.path.insert(0, "coleta/comum-oceania")
sys.stdout.reconfigure(encoding="utf-8")
import rsssf_oce as R
MES = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
LIGAS = ["nzl-1", "tah-1", "ncl-1", "fij-1", "png-1", "sol-1", "van-1", "cok-1", "sam-1"]
tot = Counter()
for s in LIGAS:
    for f in sorted(glob.glob(f"data/coleta/{s}/rsssf/*.htm*")):
        b = open(f, "rb").read()
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:
            t = b.decode("cp1252", errors="replace")
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
        L = t.splitlines()
        for i, l in enumerate(L):
            x = l.strip()
            if not x.startswith("["):
                continue
            dentro = x[1:].split("]")[0].strip()
            if not re.match(r"(" + MES + r"|\d{1,2}\s+" + MES + r"|date|tba|\?)", dentro, re.I):
                continue
            if R._linha_de_data(x) or R._data_com_texto(x):
                continue
            # jogo logo abaixo?
            prox = next((L[k] for k in range(i + 1, min(i + 4, len(L))) if L[k].strip()), "")
            tem_jogo = bool(R._jogo(prox)) if prox else False
            tot[s] += 1
            print(f"{s} {f.split('/')[-1]}:{i+1}: {x[:90]!r} | jogo abaixo: {'sim' if tem_jogo else 'não'}")
print(dict(tot))
