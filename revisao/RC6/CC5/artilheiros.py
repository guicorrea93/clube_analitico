# RC6/CC5: artilheiros "contagem dos gols com autor" x recontagem do gols.csv atual
import csv, collections, sys
sys.stdout.reconfigure(encoding="utf-8")
for slug in ["pan-1", "jam-1", "tri-1", "sur-1", "hai-1"]:
    d = f"data/coleta/{slug}/pacote/"
    temp = {p["id"]: p["temporada"] for p in csv.DictReader(open(d + "partidas.csv", encoding="utf-8"))}
    cont = collections.defaultdict(collections.Counter)
    for g in csv.DictReader(open(d + "gols.csv", encoding="utf-8")):
        if g["jogador"] and g["tipo"] != "contra":
            cont[temp.get(g["partida_id"])][(g["jogador"], g["clube"])] += 1
    art = collections.defaultdict(list)
    for a in csv.DictReader(open(d + "artilheiros.csv", encoding="utf-8")):
        art[a["temporada"]].append(a)
    n = 0
    for t, lst in art.items():
        if not lst or "contagem" not in lst[0]["fonte"]:
            continue
        c = cont.get(t, collections.Counter())
        mx = max(c.values()) if c else 0
        top = sorted(k for k, v in c.items() if v == mx)
        pub = sorted((a["jogador"], a["clube"]) for a in lst)
        if pub != top or any(int(a["gols"]) != mx for a in lst):
            n += 1
            print(slug, t, "pacote:", [(a["jogador"], a["gols"]) for a in lst], "| recontagem:", top, mx)
    print(slug, "edições com artilheiro por contagem diferente da recontagem:", n)
