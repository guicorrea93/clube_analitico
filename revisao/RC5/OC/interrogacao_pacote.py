# RC5 / OC: para cada linha "[... ?]" não aceita, a data que o jogo de baixo recebeu no pacote atual e no de 03/12.
import sys, re, glob, csv, io, subprocess
sys.path.insert(0, "coleta/comum-oceania")
from pathlib import Path
from rsssf_oce import texto, _linha_de_data, MESES
mes = re.compile(r"\b(" + "|".join(MESES) + r")[a-z]*\b", re.I)
def part(slug, rev=None):
    c = f"data/coleta/{slug}/pacote/partidas.csv"
    t = subprocess.run(["git","show",f"{rev}:{c}"],capture_output=True).stdout.decode("utf-8-sig") if rev else open(c,encoding="utf-8-sig").read()
    d = {}
    for p in csv.DictReader(io.StringIO(t)):
        for fid in p["fonte_id"].split("|"):
            d[fid] = p
    return d
for slug in ["fij-1","ncl-1","nzl-1","png-1","sam-1","tah-1","sol-1","van-1","cok-1"]:
    hoje, antes = part(slug), part(slug, "fd10782e")
    for f in sorted(glob.glob(f"data/coleta/{slug}/rsssf/*.html")):
        pg = Path(f).stem
        L = texto(Path(f))
        for i, l in enumerate(L):
            s = l.strip()
            if "?" in s and s.startswith("[") and len(s) < 60 and mes.search(s) and not _linha_de_data(l):
                for j in range(i+1, min(i+12, len(L))):
                    if _linha_de_data(L[j]) or (L[j].strip().startswith("[") and mes.search(L[j]) and "?" in L[j]) or re.match(r"\s*(Round|Roun|Final|Semi)", L[j], re.I):
                        break
                    p = hoje.get(f"rsssf:{pg}:{j}")
                    if p:
                        a = antes.get(f"rsssf:{pg}:{j}", {})
                        print(f"{slug} {pg}:{i} {s!r}: {p['temporada']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} data hoje={p['data'] or '-'} (03/12={a.get('data','?') or '-'}) obs={p['observacao'][:60]!r}")
