"""RC6/AS5: amostra da hora (CHN1-013): Soccerway (feed em cache, AD = unix UTC) x pacote atual, por data local + placar + 1ª palavra do mandante."""
import re, sys, csv, datetime, collections
sys.stdout.reconfigure(encoding="utf-8")
pa = list(csv.DictReader(open("data/coleta/chn-1/pacote/partidas.csv", encoding="utf-8")))
tz = datetime.timezone(datetime.timedelta(hours=8))
for ano in ("2024", "2025", "2011"):
    try:
        s = open(f"data/cache/revisao/CHN1/sw_{ano}.html", encoding="utf-8", errors="replace").read()
    except FileNotFoundError:
        continue
    ev = []
    for bloco in s.split("~AA÷")[1:]:
        f = dict(re.findall(r"(\w\w)÷([^¬]*)", bloco))
        if "AD" in f and "AE" in f and "AG" in f:
            t = datetime.datetime.fromtimestamp(int(f["AD"]), tz)
            ev.append((t.date().isoformat(), t.strftime("%H:%M"), f["AE"], f["AF"], f["AG"], f["AH"]))
    pk = collections.defaultdict(list)
    for j in pa:
        if j["temporada"] == ano:
            pk[(j["data"], j["gols_mandante"], j["gols_visitante"], j["mandante"].split()[0].lower())].append(j)
    ig = dif = sem = vazio = 0
    exemplos = []
    for d, h, m, v, gm, gv in ev:
        js = pk.get((d, gm, gv, m.split()[0].lower()), [])
        if len(js) != 1:
            sem += 1; continue
        hp = js[0]["hora"]
        if not hp:
            vazio += 1
        elif hp == h:
            ig += 1
        else:
            dif += 1; exemplos.append((d, m, v, "sw", h, "pacote", hp))
    print(ano, "eventos", len(ev), "iguais", ig, "diferentes", dif, "pacote vazio", vazio, "sem par", sem, exemplos[:5])
