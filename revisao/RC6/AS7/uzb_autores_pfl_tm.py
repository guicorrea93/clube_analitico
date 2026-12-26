"""RC6/AS7: uzb-1, gols do pfl.uz x gols do transfermarkt (as duas fontes novas, independentes entre si), 2018-2026,
por minuto e lado; e o pacote (75e72a94e) contra a outra fonte. Uso: python -I revisao/RC6/AS7/uzb_autores_pfl_tm.py"""
import csv, io, json, subprocess, sys, datetime as dt
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
UZT = dt.timezone(dt.timedelta(hours=5))
P = {p["id"]: p for p in csv.DictReader(io.StringIO(subprocess.run(["git", "show", "75e72a94e:data/coleta/uzb-1/pacote/partidas.csv"], capture_output=True, check=True).stdout.decode("utf-8")))}
G = defaultdict(list)
for g in csv.DictReader(io.StringIO(subprocess.run(["git", "show", "75e72a94e:data/coleta/uzb-1/pacote/gols.csv"], capture_output=True, check=True).stdout.decode("utf-8"))):
    G[g["partida_id"]].append(g)
idx = defaultdict(list)
for p in P.values():
    if p["data"]: idx[(p["data"], int(p["gols_mandante"] or -1), int(p["gols_visitante"] or -1))].append(p)
c = Counter(); ex = []
for ano in range(2018, 2027):
    pfl = json.load(open(f"data/coleta/uzb-1/pfl/{ano}.json", encoding="utf-8"))
    try: tm = json.load(open(f"data/coleta/uzb-1/transfermarkt/gols_{ano-1}.json", encoding="utf-8"))
    except FileNotFoundError: tm = []
    tmi = defaultdict(list)
    for j in tm: tmi[(j["data"], j["gm"], j["gv"])].append(j)
    for e in pfl:
        if not e.get("inicio_utc"): continue
        d = dt.datetime.fromisoformat(e["inicio_utc"].replace("Z", "+00:00")).astimezone(UZT).date().isoformat()
        gp = sorted((l["lado"] or "?", l["minuto"] or -1) for l in e["lances"] if l["tipo"] in (1, 2, 3))
        tj = tmi.get((d, e["gm"], e["gv"]), [])
        if len(tj) == 1 and gp and tj[0]["lances"]:
            gt = sorted(({"home": "m", "away": "v"}[l["lado"]], l["minuto"] or -1) for l in tj[0]["lances"])
            if gp == gt: c[f"pfl=tm (lado e minuto)"] += 1
            elif len(gp) == len(gt) and sum(abs(a[1] - b[1]) <= 1 and a[0] == b[0] for a, b in zip(gp, gt)) == len(gp): c["pfl~tm (±1 min)"] += 1
            else:
                c["pfl≠tm"] += 1
                if len(ex) < 10: ex.append(f"{d} {e['m']} {e['gm']}-{e['gv']} {e['v']}: pfl {gp} tm {gt}")
        # pacote x pfl (tipos)
        pk = idx.get((d, e["gm"], e["gv"]), [])
        if len(pk) == 1 and pk[0]["id"] in G:
            nomes_p = Counter(g["jogador"] for g in G[pk[0]["id"]])
            tipos_pfl = Counter(l["tipo"] for l in e["lances"] if l["tipo"] in (1, 2, 3))
            c["pacote com gols casado c/ pfl"] += 1
print(dict(c)); print("\n".join(ex))
# tipos do pfl: 1, 2, 3 e o que viraram no pacote
# pacote x a OUTRA fonte (completa: nº de gols = placar), por minuto e sobrenome
import re, unicodedata
def sob(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z ]", "", n).split()[-1][:5] if n.strip() else ""
c2 = Counter(); ex2 = []
for ano in range(2010, 2027):
    try: tm = json.load(open(f"data/coleta/uzb-1/transfermarkt/gols_{ano-1}.json", encoding="utf-8"))
    except FileNotFoundError: tm = []
    pfl = json.load(open(f"data/coleta/uzb-1/pfl/{ano}.json", encoding="utf-8")) if ano >= 2018 else []
    outras = []
    for j in tm:
        L = [(l["minuto"] or -1, sob(l["jogador"] or "")) for l in j["lances"]]
        outras.append(("tm", j["data"], j["gm"], j["gv"], L))
    for e in pfl:
        if not e.get("inicio_utc"): continue
        d = dt.datetime.fromisoformat(e["inicio_utc"].replace("Z", "+00:00")).astimezone(UZT).date().isoformat()
        outras.append(("pfl", d, e["gm"], e["gv"], [(l["minuto"] or -1, sob(l["jogador"] or "")) for l in e["lances"] if l["tipo"] in (1, 2, 3)]))
    for p in P.values():
        if p["temporada"] != str(ano) or p["id"] not in G: continue
        fonte = Counter(g["fonte"] for g in G[p["id"]]).most_common(1)[0][0]
        outra = "pfl" if fonte == "transfermarkt" else "tm"
        cand = [o for o in outras if o[0] == outra and o[1] == p["data"] and (o[2], o[3]) == (int(p["gols_mandante"]), int(p["gols_visitante"])) and len(o[4]) == o[2] + o[3]]
        if len(cand) != 1: continue
        mp = sorted((int(g["minuto"] or -1), sob(g["jogador"])) for g in G[p["id"]]); mo = sorted(cand[0][4])
        if [m for m, _ in mp] == [m for m, _ in mo] or all(abs(a[0] - b[0]) <= 2 for a, b in zip(mp, mo)):
            c2[f"{fonte[:4]} x {outra}: minutos iguais (±2)"] += 1
            if [s for _, s in mp] != [s for _, s in mo]:
                c2[f"{fonte[:4]} x {outra}: sobrenome diferente em algum gol"] += 1
                if len(ex2) < 10: ex2.append(f"{p['id']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: pacote {mp} | {outra} {mo}")
        else:
            c2[f"{fonte[:4]} x {outra}: minutos diferentes"] += 1
            if len(ex2) < 20: ex2.append(f"MIN {p['id']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: pacote {mp} | {outra} {mo}")
print(dict(c2)); print("\n".join(ex2))
