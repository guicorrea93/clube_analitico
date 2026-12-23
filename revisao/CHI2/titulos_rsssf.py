"""Títulos de seção da 2ª divisão em cada página anual da RSSSF (data/coleta/chi-1/rsssf/chileAA.html) ao lado das fases
do pacote chi-2, para achar fases fundidas (liguilla de promoção, fase de rebaixamento, Promotion Stage).
Uso (na raiz): python -I revisao/CHI2/titulos_rsssf.py > revisao/CHI2/titulos_rsssf_saida.txt"""
import csv, html, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
fases = defaultdict(list)
for r in csv.DictReader(open("data/coleta/chi-2/pacote/fases.csv", encoding="utf-8")): fases[r["temporada"][:4]].append(r["fase"])
IGN = re.compile(r"^(Round \d+|Final Tables?:?|Reported Final Tables?:?|Results?:?|First Legs?|Second Legs?|Northern|Southern|NB|Note|Top ?scorers|\d)", re.I)
for ano in list(range(1952, 1984)) + list(range(1987, 2012)):
    yy = str(ano)[2:] if ano < 2010 else str(ano)
    try: t = open(f"data/coleta/chi-1/rsssf/chile{yy}.html", encoding="latin-1").read()
    except FileNotFoundError: print(ano, "sem página"); continue
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    m = re.search(r"(?m)^\s*(Second Division|Segunda Divisi.n|Primera B)", t)
    if not m: print(ano, "sem seção"); continue
    sec = t[m.start():]
    fim = re.search(r"(?m)^\s*(Third Division|Tercera|Regional|Copa Chile|Cup|list of champions)", sec[50:])
    if fim: sec = sec[:fim.start() + 50]
    tit = []
    for ln in sec.split("\n"):
        s = ln.strip()
        if s and len(s) < 70 and not re.search(r"\d+-\d+|\s\d+\s+\d+\s+\d+", s) and not IGN.match(s) and not re.match(r"^[A-ZÁÉÍÓÚÑ][\w .'’()\-]+\s*$", s) is None:
            tit.append(s)
    tit = [x for x in tit if re.search(r"(?i)stage|liguilla|playoff|play-off|final|group|zona|zone|torneo|apertura|clausura|promotion|relegat|descenso|ascenso|campeonato|tabla|overall|table", x)]
    print(f"{ano} | pacote: {fases.get(str(ano), [])}\n      rsssf: {tit[:25]}")
