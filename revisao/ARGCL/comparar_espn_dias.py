"""Compara os jogos de um pacote com os placares diários da ESPN baixados (data/cache/revisao/ARGCL/espn/<liga>/), e, para a
copa da liga 2020, com o cache da arg-1 (data/coleta/arg-1/espn/). Casamento: mesmo par de clubes, data local (UTC-3) a até 1
dia. Saída: <pasta>/espn_dias_<slug>.csv. Uso: python -I revisao/ARGCL/comparar_espn_dias.py <liga> <slug> <pasta_saida>"""
import csv, json, sys, datetime as dt
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent)); from espn import nm
sys.stdout.reconfigure(encoding="utf-8")
liga, slug, saida = sys.argv[1:4]
ev = {}
for f in (RAIZ / "data/cache/revisao/ARGCL/espn" / liga).glob("*.json"):
    for e in json.loads(f.read_bytes()).get("events", []):
        c = e["competitions"][0]; cs = {x["homeAway"]: x for x in c["competitors"]}
        t = dt.datetime.strptime(e["date"], "%Y-%m-%dT%H:%MZ") - dt.timedelta(hours=3)
        sh = cs["home"].get("shootoutScore"); sa = cs["away"].get("shootoutScore")
        ven = c.get("venue", {}); end = ven.get("address", {})
        ev[e["id"]] = dict(d=t.date(), m=nm(cs["home"]["team"]["displayName"]), v=nm(cs["away"]["team"]["displayName"]),
                          gm=cs["home"].get("score"), gv=cs["away"].get("score"), pm=sh, pv=sa,
                          st=c.get("status", {}).get("type", {}).get("name", ""), est=ven.get("fullName", ""), cid=end.get("city", ""),
                          nome=e.get("season", {}).get("slug", ""), id=e["id"])
if slug == "arg-copa-liga":
    for a in (2020, 2021):
        for x in json.load(open(RAIZ / f"data/coleta/arg-1/espn/arg1_{a}.json", encoding="utf-8")):
            t = dt.datetime.strptime(x["data_hora"], "%Y-%m-%dT%H:%MZ") - dt.timedelta(hours=3)
            ev["a1-" + x["id"]] = dict(d=t.date(), m=nm(x["mandante"]), v=nm(x["visitante"]), gm=x["gols_mandante"], gv=x["gols_visitante"],
                                     pm=None, pv=None, st=x["situacao"], est=x["estadio"], cid=x["cidade"], nome="arg1", id=x["id"])
nomes_espn = {e["m"] for e in ev.values()} | {e["v"] for e in ev.values()}
linhas, cont, usados = [], {}, set()
for p in csv.DictReader(open(RAIZ / "data/coleta" / slug / "pacote/partidas.csv", encoding="utf-8")):
    d = dt.date.fromisoformat(p["data"])
    c = [e for e in ev.values() if {e["m"], e["v"]} == {p["mandante"], p["visitante"]} and abs((e["d"] - d).days) <= 1 and e["id"] not in usados]
    if not c:
        st = "sem_par"; e = None
        if slug == "arg-copa-liga" and p["temporada"] == "2020": st = "sem_par (ano?)"
    else:
        e = sorted(c, key=lambda e: abs((e["d"] - d).days))[0]; usados.add(e["id"])
        inv = e["m"] != p["mandante"]
        gm, gv = (e["gv"], e["gm"]) if inv else (e["gm"], e["gv"])
        pm, pv = (e["pv"], e["pm"]) if inv else (e["pm"], e["pv"])
        dif = []
        if (str(gm), str(gv)) != (p["gols_mandante"], p["gols_visitante"]): dif.append("placar")
        if pm is not None and (str(pm), str(pv)) != (p["penaltis_mandante"], p["penaltis_visitante"]): dif.append("penaltis")
        if pm is None and p["penaltis_mandante"] and e["nome"] != "arg1": dif.append("penaltis_so_pacote")
        if e["d"] != d: dif.append("data")
        if inv: dif.append("mando")
        st = "+".join(dif) or "igual"
    cont[st] = cont.get(st, 0) + 1
    linhas.append(dict(temporada=p["temporada"], fase=p["fase"], grupo=p["grupo"], data=p["data"], mandante=p["mandante"],
                       placar=f'{p["gols_mandante"]}-{p["gols_visitante"]}', pen=f'{p["penaltis_mandante"]}-{p["penaltis_visitante"]}' if p["penaltis_mandante"] else "",
                       visitante=p["visitante"], status=st, espn_data=e["d"].isoformat() if e else "",
                       espn=f'{e["m"]} {e["gm"]}-{e["gv"]} {e["v"]}' if e else "", espn_pen=f'{e["pm"]}-{e["pv"]}' if e and e["pm"] is not None else "",
                       espn_situacao=e["st"] if e else "", espn_estadio=f'{e["est"]}, {e["cid"]}' if e else "", espn_id=e["id"] if e else "",
                       obs=p["observacao"]))
Path(saida).mkdir(parents=True, exist_ok=True)
with open(Path(saida) / f"espn_dias_{slug}.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(linhas[0])); w.writeheader(); w.writerows(linhas)
porano = {}
for l in linhas: porano.setdefault(l["temporada"], {}).setdefault(l["status"], 0); porano[l["temporada"]][l["status"]] += 1
print(slug, cont)
for k, v in porano.items(): print(" ", k, v)
for l in linhas:
    if l["status"] not in ("igual", "data", "mando", "data+mando"): print("  >", l["temporada"], l["fase"], l["data"], l["mandante"], l["placar"], l["pen"], l["visitante"], "|", l["status"], l["espn_data"], l["espn"], l["espn_pen"], l["espn_situacao"])
nao_mapeados = sorted(n for n in nomes_espn if n not in {l["mandante"] for l in linhas} | {l["visitante"] for l in linhas})
print("nomes da ESPN sem par no pacote:", nao_mapeados[:40])
