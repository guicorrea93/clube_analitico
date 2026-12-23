"""Jogos com placar da página da es "Segunda Categoría de Ecuador 2010" (fonte que a coleta não usou nesse ano) x os do
pacote (que vêm da RSSSF): mesmo par de clubes, placar e data. Uso: python -I revisao/ECU3/es2010_x_pacote.py"""
import csv, glob, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
sa = lambda s: re.sub(r"[^a-z]", "", "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower())
MES = {m: k for k, m in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"], 1)}
txt = open(glob.glob("data/cache/revisao/ECU3/wiki_es_Segunda_Categor*_2010.txt")[0], encoding="utf-8").read()
ls = [re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", re.sub(r"\[\[Archivo:[^\]]*\]\]", "", l)) for l in txt.split("\n")]
limpa = lambda s: re.sub(r"bgcolor=#\w+\||'''|^\|", "", s).strip()
jogos = []; data = ""
for k, l in enumerate(ls):
    m = re.match(r"^\|\s*(\d+)\s*-\s*(\d+)\s*$", l)
    if not m: continue
    d = ls[k + 3] if k + 3 < len(ls) else ""
    md = re.search(r"(\d+) de (\w+)", d)
    if md: data = f"2010-{MES[md.group(2).lower()]:02d}-{int(md.group(1)):02d}"
    jogos.append((limpa(ls[k - 1]), int(m.group(1)), int(m.group(2)), limpa(ls[k + 1]), data))
pac = [j for j in csv.DictReader(open("data/coleta/ecu-3/pacote/partidas.csv", encoding="utf-8")) if j["temporada"] == "2010"]
ap = {"cuniburu": "vinotinto", "racingjr": "racingjunior", "teodorogomezdelatorre": "teodorogomezdelatorre"}
ok = 0
for m, gm, gv, v, d in jogos:
    a, b = ap.get(sa(m), sa(m)), ap.get(sa(v), sa(v))
    c = [j for j in pac if a[:6] in sa(j["mandante"]) and b[:6] in sa(j["visitante"])]
    if not c: print("não achado no pacote:", m, gm, gv, v, d); continue
    j = c[0]; igual = (j["gols_mandante"], j["gols_visitante"]) == (str(gm), str(gv))
    ok += igual and j["data"] == d
    if not igual or j["data"] != d: print(f"{m} {gm}-{gv} {v} {d} | pacote {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} {j['data']}")
print(f"jogos da es com placar: {len(jogos)}; placar e data iguais: {ok}")
