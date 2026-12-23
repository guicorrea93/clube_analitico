"""Revisão ARG3: campeão, vice e 3º do 3º nível argentino pela Wikipédia es "Tercera categoría del fútbol argentino"
(fonte que a coleta não usou) x edicoes.csv do pacote arg-3. Também a lista "Primera B" (es "Primera B (Argentina)").
Uso (na raiz): python -I revisao/RC6/SA5/es_tercera.py > revisao/RC6/SA5/es_tercera_saida.txt (cópia do revisao/ARG3/es_tercera.py, RC6 23/12)"""
import csv, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
C = "data/cache/revisao/ARG3/"
P = "data/coleta/arg-3/pacote/"


def limpa(c):
    c = re.sub(r"<ref[^>/]*/>", "", c)
    c = re.sub(r"<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    alvo = re.findall(r"\[\[([^\]|]+)\|?[^\]]*\]\]", c)
    c = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", c)
    c = re.sub(r"\[\[([^\]]+)\]\]", r"\1", c)
    c = re.sub(r"'''?", "", c)
    c = re.sub(r"<[^>]+>", "", c)
    return c.strip(), alvo


def linhas(w):
    out = []
    for bloco in re.split(r"\n\|-[^\n]*", w):
        cel = []
        for ln in bloco.split("\n"):
            if ln.startswith("|") and not ln.startswith("|}") and not ln.startswith("|-"):
                cel += ln[1:].split("||")
        if not cel or not re.search(r"\[\[[^\]]*\|\s*\d{4}", cel[0]):
            continue
        t, alvo_t = limpa(cel[0])
        out.append((t, [limpa(x) for x in cel[1:]]))
    return out


w = json.load(open(C + "es_tercera.json", encoding="utf-8"))["parse"]["wikitext"]["*"]
fim = w.find("== Equipos indirectamente afiliados")
rows = linhas(w[:fim])
ed = list(csv.DictReader(open(P + "edicoes.csv", encoding="utf-8")))


def chave(t):
    t = t.replace("-", "/").replace("–", "/")
    m = re.match(r"(\d{4})(?:/(\d{2,4}))?\s*(?:\((\w+)\))?", t)
    if not m:
        return t
    a, b, liga = m.groups()
    if b:
        b = b[-2:]
        return f"{a}/{b}"
    return a + ({"AAF": " Asociación", "FAF": " Federación", "AAmF": " Amateurs"}.get(liga, "") if liga else "")


def sa(s):
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()


wk = {}
wb = json.load(open(C + "es_pbm.json", encoding="utf-8"))["parse"]["wikitext"]["*"]
i = wb.find("=== Tercera categoría"); f = wb.find("=== Títulos por equipo")
rows = rows + linhas(wb[i:f])
for t, cols in rows:
    k = chave(t)
    vals = [c[0] for c in cols]
    alvos = [c[1] for c in cols]
    # tabelas com "N.º de equipos" na 2ª coluna
    if vals and re.fullmatch(r"\d+", vals[0]):
        vals, alvos = vals[1:], alvos[1:]
    wk.setdefault(k, (vals, alvos))

print("linhas da es:", len(rows), "chaves:", len(wk))
for e in ed:
    t = e["temporada"]
    k = t if t[:4] < "2014" or "/" in t else t
    if t.startswith("2014 Grupo"):
        k = "2014"
    v = wk.get(k)
    if not v:
        print(f"{t}\tSEM LINHA NA ES\tpacote {e['campeao']} / {e['vice']}")
        continue
    vals, alvos = v
    camp = vals[0] if vals else ""
    vice = vals[1] if len(vals) > 1 else ""
    terc = vals[2] if len(vals) > 2 else ""
    al = [a[0] if a else "" for a in alvos]
    print(f"{t}\tes: {camp} [{al[0] if al else ''}] / {vice} [{al[1] if len(al) > 1 else ''}] / {terc}\tpacote: {e['campeao']} / {e['vice']}")
