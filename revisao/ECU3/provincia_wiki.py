"""Província da bandeira da Wikipédia es (tabelas de cada ano) x província do clube no pacote. Diferença = clube
de outra província juntado a um homônimo? Uso: python -I revisao/ECU3/provincia_wiki.py"""
import csv, re, sys, glob, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/ecu-3/pacote/"
sa = lambda s: "".join(c for c in unicodedata.normalize("NFD", s or "") if unicodedata.category(c) != "Mn").lower().replace(" (ecuador)", "").strip()
reg = {r["clube"]: r["regiao"] for r in csv.DictReader(open(P + "clubes.csv", encoding="utf-8"))}
tab = defaultdict(dict)
for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")): tab[r["temporada"][:4]][r["nome_fonte"]] = r["clube"]
vistos = set()
for f in sorted(glob.glob("data/coleta/ecu-3/wikipedia/es_*.txt")):
    ano = re.search(r"es_(\d{4})", f).group(1); txt = open(f, encoding="utf-8").read()
    pares = re.findall(r"\{\{[Bb]andera\|([^}|]+)[^}]*\}\}\s*'*\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", txt)
    pares += [(p, a, d) for p, a, d in re.findall(r"Bandera Prov[ií]ncia ([^.|\]]+)\.svg[^\]]*\]\]\s*'*\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", txt)]
    for prov, alvo, disp in pares:
        disp = (disp or alvo).strip("' ")
        c = tab[ano].get(disp)
        if not c: continue
        pv = prov.replace("(Ecuador)", "").strip()
        if sa(pv) not in sa(reg.get(c, "")) and sa(reg.get(c, "")) not in sa(pv):
            k = (ano, c, pv, alvo)
            if k in vistos: continue
            vistos.add(k); print(f"{ano}\t{c} (pacote: {reg.get(c)})\twiki: {pv} [[{alvo}]]")
