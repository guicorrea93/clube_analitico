"""RC6/SA6: CO-020, as datas novas da col-1 (8c2778dd -> atual).
1) 1948 contra o ogol (data/coleta/col-1/ogol/24306.json, 2ª fonte), pelo id do ogol do fonte_id;
2) coerência interna de cada edição com datas novas: dia da semana, rodada com datas espalhadas (> 6 dias), datas fora de
   ordem entre rodadas, clube com 2 jogos no mesmo dia.
Uso: PYTHONIOENCODING=utf-8 python -I revisao/RC6/SA6/col1_datas.py"""
import csv, io, json, subprocess, unicodedata, re, datetime as dt
from collections import Counter, defaultdict
ref = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", "8c2778dd:data/coleta/col-1/pacote/partidas.csv"],
                                                      capture_output=True).stdout.decode("utf-8"))))
atu = list(csv.DictReader(open("data/coleta/col-1/pacote/partidas.csv", encoding="utf-8")))
def chave(ps):
    o, m = Counter(), {}
    for p in ps:
        k = (p["temporada"], p["fase"], p["mandante"], p["visitante"]); o[k] += 1; m[k + (o[k],)] = p
    return m
r, a = chave(ref), chave(atu)
novas = [v for k, v in a.items() if v["data"] and not (r.get(k) or {}).get("data")]
print("datas novas:", len(novas))
og = {j["id"]: j for j in json.load(open("data/coleta/col-1/ogol/24306.json", encoding="utf-8"))}
iguais, difs, sem = 0, [], 0
for p in novas:
    if p["temporada"] != "1948":
        continue
    m = re.search(r"ogol:(\d+)", p["fonte_id"])
    j = og.get(m.group(1)) if m else None
    if not j:
        sem += 1; continue
    if j["data"] == p["data"]:
        iguais += 1
    else:
        difs.append(f"{p['mandante']} x {p['visitante']}: pacote {p['data']} ogol {j['data']}")
print(f"1948 x ogol (pelo id do ogol no fonte_id): {iguais} iguais, {len(difs)} diferentes, {sem} sem id")
for d in difs:
    print("  DIF", d)
# coerência interna
por = defaultdict(list)
for p in atu:
    if p["data"]:
        por[p["temporada"]].append(p)
anos = sorted({p["temporada"] for p in novas})
for t in anos:
    ps = por[t]
    dsem = Counter(dt.date.fromisoformat(p["data"]).strftime("%a") for p in ps)
    rod = defaultdict(list)
    for p in ps:
        if p["rodada"]:
            rod[(p["fase"], int(p["rodada"]))].append(dt.date.fromisoformat(p["data"]))
    espalh = [(f, r_, min(v).isoformat(), max(v).isoformat()) for (f, r_), v in rod.items() if (max(v) - min(v)).days > 6]
    fora = []
    for f in {k[0] for k in rod}:
        rs = sorted(k[1] for k in rod if k[0] == f)
        for x, y in zip(rs, rs[1:]):
            if min(rod[(f, y)]) < min(rod[(f, x)]):
                fora.append(f"{f} r{x} {min(rod[(f, x)])} > r{y} {min(rod[(f, y)])}")
    dia = Counter()
    for p in ps:
        dia[(p["data"], p["mandante"])] += 1; dia[(p["data"], p["visitante"])] += 1
    dois = [k for k, v in dia.items() if v > 1]
    print(f"{t}: {len(ps)} com data; dia da semana {dict(dsem.most_common())}; rodadas espalhadas >6 dias: {len(espalh)} "
          f"{espalh[:4]}; rodadas fora de ordem: {len(fora)} {fora[:4]}; clube 2x no dia: {len(dois)} {dois[:3]}")
