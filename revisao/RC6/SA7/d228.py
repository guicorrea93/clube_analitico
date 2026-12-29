"""RC6/SA7: jogos que perderam a data (06582ab0 -> atual) na chi-2, chi-3 e chi-copa: confere na página da RSSSF se o
cabeçalho de data acima do jogo é um intervalo (D-228). Uso: python -I revisao/RC6/SA7/d228.py <dir_base> <dir_novo>"""
import csv, re, sys, os, collections
sys.stdout.reconfigure(encoding="utf-8")
B, N = sys.argv[1], sys.argv[2]
RS = "data/coleta/chi-1/rsssf"
MES = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
CAB = re.compile(r"\[(" + MES + r"[^\]]*)\]")
cache = {}
for s in ("chi-2", "chi-3", "chi-copa"):
    b = {p["id"]: p for p in csv.DictReader(open(f"{B}/{s}/partidas.csv", encoding="utf-8"))}
    res = collections.Counter(); ex = []
    for p in csv.DictReader(open(f"{N}/{s}/partidas.csv", encoding="utf-8")):
        q = b.get(p["id"])
        if not q or not q["data"] or p["data"]:
            continue
        m = re.match(r"rsssf:(\w+):(\d+)", p["fonte_id"])
        if not m:
            res["sem rsssf"] += 1; ex.append(("sem rsssf", p["id"], p["fonte_id"])); continue
        pg, n = m.group(1), int(m.group(2))
        f = os.path.join(RS, pg + ".html")
        if not os.path.exists(f):
            res["página não baixada"] += 1; continue
        L = cache.setdefault(pg, open(f, encoding="latin-1").read().splitlines())
        # o número da linha do fonte_id pode estar alguns à frente da linha do html: sobe a partir de n-4, e se o
        # cabeçalho achado for uma data simples diferente da data antiga, tenta de novo a partir de n
        def acha(k):
            k = min(k, len(L) - 1)
            while k >= 0:
                mm = CAB.search(L[k])
                if mm and not re.search(r"\d+-\d+\s+\S", L[k]):
                    return mm.group(1)
                k -= 1
        cab = acha(n - 4)
        if cab and not re.search(r"\d\s*-\s*(" + MES + r"\s*)?\d", cab):
            meses = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
            mm = re.match(MES + r" (\d+)", cab)
            if mm and q["data"][5:] != f"{meses.index(mm.group(1)) + 1:02d}-{int(mm.group(2)):02d}":
                cab2 = acha(n)
                if cab2: cab = cab2
        if cab is None:
            res["sem cabeçalho"] += 1; ex.append(("sem cabeçalho", p["id"], p["fonte_id"]))
        elif re.search(r"\d\s*-\s*(" + MES + r"\s*)?\d", cab):
            res["intervalo"] += 1
        else:
            res["DATA SIMPLES"] += 1; ex.append(("DATA SIMPLES", p["id"], p["fonte_id"], cab, q["data"]))
    print(s, dict(res))
    for e in ex[:15]:
        print("   ", e)
