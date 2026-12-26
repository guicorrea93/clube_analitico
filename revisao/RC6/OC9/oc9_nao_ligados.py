"""OC9: por que jogos da FTF com cronologia que fecha ficaram sem ligação (tah-1, tah-2)."""
import json, sys, csv, re, glob
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
saida = open("revisao/RC6/OC9/oc9_ftf_saida.txt", encoding="utf-8").read()
for slug in ["tah-1", "tah-2"]:
    bloco = saida.split(f"== pares FTF -> pacote {slug}\n")[1].split("==")[0]
    mapa = {}
    for l in bloco.strip().splitlines():
        a, b = l.strip().split(" -> ")
        mapa[a] = max(eval(b).items(), key=lambda kv: kv[1])[0]
    part = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    gols = defaultdict(Counter)
    for g in csv.DictReader(open(f"data/coleta/{slug}/pacote/gols.csv", encoding="utf-8")):
        gols[g["partida_id"]][g["fonte"]] += 1
    used = set()
    for p in part:
        for x in re.findall(r"ftf:([^|]+)", p["fonte_id"]): used.add(x.rsplit(":", 1)[-1])
    motivo = Counter(); ex = defaultdict(list)
    for f in sorted(glob.glob(f"data/coleta/{slug}/ftf/gols_*.json")):
        t = f.split("gols_")[1][:9]; temp = t[:4] + "/" + t[7:9]
        for x in json.load(open(f, encoding="utf-8")):
            if x["gols"] is None or x["id"] in used: continue
            m, v = mapa.get(x["mandante"]), mapa.get(x["visitante"])
            if not m or not v:
                k = "nome FTF sem clube conhecido"; motivo[k] += 1; ex[k].append((x["id"], x["mandante"], x["visitante"])); continue
            cand = [p for p in part if p["temporada"] == temp and {p["mandante"], p["visitante"]} == {m, v}]
            exato = [p for p in cand if p["data"] == x["data"]]
            if not exato:
                k = "sem jogo do pacote na mesma data"; motivo[k] += 1; ex[k].append((x["id"], x["data"], m, v, x["gm"], x["gv"], [(p["data"], p["gols_mandante"], p["gols_visitante"]) for p in cand])); continue
            p = exato[0]
            sc = (int(x["gm"]), int(x["gv"])) if p["mandante"] == m else (int(x["gv"]), int(x["gm"]))
            if p["resultado_especial"]: k = "jogo especial no pacote (" + p["resultado_especial"] + ")"
            elif gols[p["id"]].get("RSSSF"): k = "RSSSF já dá autores"
            elif (p["gols_mandante"], p["gols_visitante"]) != tuple(map(str, sc)): k = "placar diferente"
            else: k = "OUTRO (deveria ter ligado?)"
            motivo[k] += 1; ex[k].append((x["id"], x["data"], p["mandante"], p["visitante"], p["gols_mandante"] + "-" + p["gols_visitante"], f"FTF {sc}", p["fonte_id"]))
    print("==", slug, dict(motivo))
    for k, v in ex.items():
        if k != "RSSSF já dá autores":
            for e in v[:30]: print("   ", k, e)
