# RC5 / OC: linhas "[...data...]" que o leitor não aceita como data; o jogo logo abaixo tem outra data no pacote? (hoje x 03/12)
import sys, re, glob, csv, io, subprocess
sys.path.insert(0, "coleta/comum-oceania")
from pathlib import Path
from rsssf_oce import texto, _linha_de_data, achar_data, _jogo
def part(slug, rev=None):
    c = f"data/coleta/{slug}/pacote/partidas.csv"
    t = subprocess.run(["git","show",f"{rev}:{c}"],capture_output=True).stdout.decode("utf-8-sig") if rev else open(c,encoding="utf-8-sig").read()
    d = {}
    for p in csv.DictReader(io.StringIO(t)):
        for f in p["fonte_id"].split("|"): d[f] = p
    return d
for slug in ["fij-1","ncl-1","nzl-1","png-1","sam-1","tah-1","sol-1","van-1","cok-1"]:
    hoje, antes = part(slug), part(slug, "fd10782e")
    for f in sorted(glob.glob(f"data/coleta/{slug}/rsssf/*.html")):
        pg = Path(f).stem; L = texto(Path(f))
        for i, l in enumerate(L):
            s = l.strip()
            if not (s.startswith("[") and s.endswith("]") and len(s) < 60) or _linha_de_data(l): continue
            md = achar_data(s)
            if not md: continue
            p = hoje.get(f"rsssf:{pg}:{i+1}")
            if not p: continue
            d = p["data"]
            if d and int(d[5:7]) == md[0] and int(d[8:10]) == md[1]: continue
            a = antes.get(f"rsssf:{pg}:{i+1}", {}).get("data", "?")
            print(f"{slug} {pg}:{i} {s!r}: {p['temporada']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} hoje={d or '-'} 03/12={a or '-'}{'  MUDOU' if a != d else ''}")
