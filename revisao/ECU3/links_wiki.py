"""Identidade pelos links da Wikipédia es (páginas que a coleta baixou): para cada clube do pacote, os artigos linkados
com o nome da tabela em cada ano. Mais de um artigo para o mesmo clube = homônimos juntados?
Uso: python -I revisao/ECU3/links_wiki.py <slug>"""
import csv, re, sys, glob
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
s = sys.argv[1] if len(sys.argv) > 1 else "ecu-3"
P = f"data/coleta/{s}/pacote/"
links = {}
for f in glob.glob(f"data/coleta/{s}/wikipedia/es_*.txt"):
    ano = re.search(r"es_(\d{4})", f).group(1); d = defaultdict(set)
    for m in re.finditer(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]", open(f, encoding="utf-8").read()):
        alvo = m.group(1).strip(); disp = (m.group(2) or alvo).strip().strip("'")
        if alvo.startswith(("Archivo", "File", "Imagen")): continue
        d[disp].add(alvo)
    links[ano] = d
por_clube = defaultdict(lambda: defaultdict(set))
for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")):
    t = r["temporada"][:4]
    if t not in links: continue
    for alvo in links[t].get(r["nome_fonte"], {"?"}): por_clube[r["clube"]][alvo].add(t)
for c, d in sorted(por_clube.items()):
    alvos = {a for a in d if a != "?"}
    if len(alvos) > 1:
        print(c, "|", "; ".join(f"{a}: {','.join(sorted(v))}" for a, v in sorted(d.items())))
