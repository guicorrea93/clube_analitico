"""Revisão PER2: linhas "Relegated"/"Promoted"/"Retired"/"withdrew" da seção da 2ª divisão das páginas anuais da RSSSF
(cache da coleta, data/coleta/per-1/rsssf/, só leitura) x rebaixados do pacote per-2 e clubes que aparecem na per-1 do ano
seguinte (pacote per-1). Uso (na raiz): python -I revisao/PER2/rebaixados_rsssf.py"""
import csv, html, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
R = "data/coleta/per-1/rsssf/"


def pagina(ano):
    a = int(ano)
    nome = f"peru{a % 100:02d}" if a < 2010 else f"peru{a}"
    try:
        t = open(R + nome + ".html", encoding="latin-1").read()
    except FileNotFoundError:
        return ""
    return html.unescape(re.sub(r"<[^>]+>", "", t))


pk = defaultdict(list)
for r in csv.DictReader(open("data/coleta/per-2/pacote/classificacao_final.csv", encoding="utf-8")):
    if r["situacao"] == "rebaixado": pk[r["temporada"]].append(r["clube"])
p1 = defaultdict(set)
for r in csv.DictReader(open("data/coleta/per-1/pacote/classificacao_final.csv", encoding="utf-8")):
    p1[r["temporada"][:4]].add(r["clube"])
p2 = defaultdict(set)
for r in csv.DictReader(open("data/coleta/per-2/pacote/classificacao_final.csv", encoding="utf-8")):
    p2[r["temporada"][:4]].add(r["clube"])
for ano in range(1998, 2027):
    t = pagina(ano)
    m = re.search(r"(?im)^\s*(Second (Level|Division)|Segunda (Divisi.n|Profesional)|Liga ?2)\b[^\n]*$", t)
    if not m:
        print(ano, "seção da 2ª não achada"); continue
    s = t[m.start():]
    fim = re.search(r"(?im)^\s*(Copa Per[uú]|Liga Distrital|Liga 3|Third Level)\b", s[200:])
    s = s[:200 + fim.start()] if fim else s[:60000]
    marc = []
    for linha in s.split("\n"):
        if re.search(r"(?i)relegat|retired|withdr|excluded|disqualif|promoted", linha) and re.match(r"\s*[-\d]{1,2}\s*\.", linha):
            marc.append(re.sub(r"\s+", " ", linha.strip())[:110])
    print(f"== {ano}: pacote rebaixados {pk.get(str(ano), [])}")
    for x in marc: print("     RSSSF:", x)
    subiram = sorted(p2[str(ano)] & p1[str(ano + 1)])
    print("     da per-2 na per-1 do ano seguinte:", subiram)
