"""Revisão ARG3: ascendidos e descendidos da ficha de cada temporada da Wikipédia es ("Campeonato de Primera B <temp>
(Argentina)", fonte que a coleta não usou fora de 2012/13 e 2026) x o pacote arg-3 (situacao "rebaixado" da
classificação) e x a presença do clube na arg-2 e na arg-3 da temporada seguinte (banco, só leitura).
Uso (na raiz): python -I revisao/ARG3/ficha_es.py > revisao/ARG3/ficha_es_saida.txt"""
import csv, glob, json, re, sqlite3, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
C = "data/cache/revisao/ARG3/"
P = "data/coleta/arg-3/pacote/"


def sa(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]", " ", s).strip()


def campo(w, nome):
    m = re.search(r"\|\s*" + nome + r"\s*=\s*(.*?)\n\s*\|", w, re.S)
    if not m:
        return []
    v = m.group(1)
    v = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", v, flags=re.S)
    alvos = re.findall(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", v)
    return [(a, b or a) for a, b in alvos if not a.startswith(("Archivo:", "File:", "Primera", "Campeonato"))]


ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
cf = defaultdict(list)
for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")):
    cf[r["temporada"]].append(r)
reb = {t: [r["clube"] for r in rs if r["situacao"] == "rebaixado"] for t, rs in cf.items()}
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
part = defaultdict(set)   # (slug, temporada) -> clubes
for slug, temp, nome in db.execute(
        "select k.slug, e.temporada, c.nome from classificacao_final f join edicao e using(edicao_id) join competicao k using(competicao_id) "
        "join clube c on c.clube_id=f.clube_id where k.slug in ('arg-2','arg-3')"):
    part[(slug, temp)].add(nome)
temps = [t for t in ed if cf.get(t)]
for f in sorted(glob.glob(C + "es_temp_*.json")):
    k = f.split("es_temp_")[1][:-5]
    t = k.replace("-", "/") if "-" in k else k
    if t == "2014":
        t = "2014 Grupo A"
    if t == "2020":
        t = "2019/20"
    w = json.load(open(f, encoding="utf-8"))["parse"]["wikitext"]["*"]
    asc = campo(w, "ascendidos?")
    des = campo(w, "descendidos?")
    pac = reb.get(t, []) + (reb.get("2014 Grupo B", []) if t.startswith("2014") else [])
    i = temps.index(t) if t in temps else -1
    prox = temps[i + 1] if 0 <= i < len(temps) - 1 else None
    if t == "2014 Grupo A":
        prox = "2015"
    noprox = set()
    if prox:
        cl = {r["clube"] for r in cf[t]} | ({r["clube"] for r in cf["2014 Grupo B"]} if t.startswith("2014") else set())
        noprox = cl - {r["clube"] for r in cf[prox]}
    print(f"{t}\tes ascendidos: {[b for a, b in asc]}\tes descendidos: {[b for a, b in des]}\tpacote rebaixado: {pac}"
          f"\tfora da arg-3 seguinte ({prox}): {sorted(noprox)}")
