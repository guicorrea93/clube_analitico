"""RC6/AS7: aus-1 1984: jogos da fase regular (ad8f8620b) x matriz da Wikipédia en (data/cache/revisao/RC6/AS7/enwiki_1984_NSL.txt)."""
import csv, io, re, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
t = open("data/cache/revisao/RC6/AS7/enwiki_1984_NSL.txt", encoding="utf-8").read()
t = t[t.index("==Results=="):]
nomes = {k: (v.split("|")[-1]) for k, v in re.findall(r"\|\s*name_(\w+)\s*=\s*\{\{nowrap\|\[\[([^\]]+)\]\]\}\}", t)}
MAP = {"Adelaide City": "Adelaide City", "APIA Leichhardt": "APIA Leichhardt", "Blacktown City": "Blacktown City", "Brisbane City": "Brisbane City",
       "Brisbane Lions": "Brisbane Lions", "Brunswick Juventus": "Brunswick Zebras", "Canberra Arrows": "Canberra City", "Footscray JUST": "Footscray JUST",
       "Green Gully": "Green Gully", "Heidelberg United": "Heidelberg United", "Marconi Fairfield": "Marconi Stallions", "Melbourne Croatia": "Melbourne Knights",
       "Melita Eagles": "Parramatta FC", "Newcastle Rosebud United": "Newcastle Rosebud United", "Penrith City": "Penrith City", "Preston Makedonia": "Preston Lions",
       "South Melbourne": "South Melbourne", "St George-Budapest": "St George", "St George": "St George", "Sunshine George Cross": "Sunshine George Cross", "Sydney City": "Hakoah Sydney City East",
       "Sydney Croatia": "Sydney United", "Sydney Olympic": "Sydney Olympic", "West Adelaide": "West Adelaide", "Wollongong City": "Wollongong Wolves"}
print({k: v for k, v in nomes.items() if v not in MAP})
wk = Counter()
for leg, a, b, s in re.findall(r"\|\s*match(\d)_(\w+?)_(\w+?)\s*=\s*([^\n|]*)", t):
    s = s.strip()
    m = re.match(r"\[?[^ ]*?\s?(\d+)[–-](\d+)", s) or re.match(r"(\d+)[–-](\d+)", s)
    m = re.search(r"(\d+)[–-](\d+)", s)
    if not m: continue
    wk[(MAP[nomes[a]], MAP[nomes[b]], int(m.group(1)), int(m.group(2)))] += 1
# 5 terceiros
bloco = t.split("Five matches occurred")[1].split("==Finals")[0]
for a, x, y, b in re.findall(r"\*\s*\[\[[^|\]]*\|([^\]]+)\]\]\s*(\d+)[–-](\d+)\s*\[\[[^|\]]*\|([^\]]+)\]\]", bloco):
    a = "St George" if a.startswith("St George") else a
    wk[(MAP[a], MAP[b], int(x), int(y))] += 1
P = [p for p in csv.DictReader(io.StringIO(subprocess.run(["git", "show", "ad8f8620b:data/coleta/aus-1/pacote/partidas.csv"], capture_output=True).stdout.decode())) if p["temporada"] == "1984" and p["fase"] == "Liga"]
pk = Counter((p["mandante"], p["visitante"], int(p["gols_mandante"]), int(p["gols_visitante"])) for p in P)
print(f"en: {sum(wk.values())} jogos; pacote: {sum(pk.values())}; iguais {sum((wk & pk).values())}")
print("só no pacote:", sorted((pk - wk).elements()))
print("só na en:", sorted((wk - pk).elements()))
# tabela da en x RSSSF
from collections import defaultdict
T = [x for x in csv.DictReader(io.StringIO(subprocess.run(["git", "show", "ad8f8620b:data/coleta/aus-1/pacote/tabelas_publicadas.csv"], capture_output=True).stdout.decode())) if x["temporada"] == "1984"]
def tabela(C):
    tb = defaultdict(lambda: [0]*6)
    for (m, v, a, b), n in C.items():
        for _ in range(n):
            for c, x, y in ((m, a, b), (v, b, a)):
                r = tb[c]; r[0] += 1; r[4] += x; r[5] += y; r[1 if x > y else 2 if x == y else 3] += 1
    return tb
for nome, C in (("en", wk), ("pacote", pk)):
    tb = tabela(C); ok = [x["clube"] for x in T if tb[x["clube"]] == [int(x[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]]
    print(f"{nome}: fecha com a RSSSF em {len(ok)} de 24; não fecha: {[ (x['clube'], tb[x['clube']], [x[k] for k in ('jogos','vitorias','empates','derrotas','gols_pro','gols_contra')]) for x in T if x['clube'] not in ok]}")
