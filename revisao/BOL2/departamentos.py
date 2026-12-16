"""bol-2: o departamento de cada clube (clubes.csv) x o departamento do grupo onde ele aparece nas tabelas da RSSSF
("Grupo 1 (Beni; 2 qualifiers)", "Grupo E (Oruro)") e nas notas "[Oruro]" da linha. Acha clube de nome genérico ligado ao
departamento errado. Uso (na raiz): python -I revisao/BOL2/departamentos.py"""
import csv, re, sys, html
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/bol-2/pacote/"
cl = {r["clube"]: r for r in csv.DictReader(open(P + "clubes.csv", encoding="utf-8"))}
DEPS = ["Beni", "Pando", "La Paz", "Oruro", "Cochabamba", "Chuquisaca", "Potosí", "Tarija", "Santa Cruz", "Sucre"]
paginas = {}
def linhas(pag):
    if pag not in paginas:
        t = open(f"data/coleta/bol-1/rsssf/{pag}.html", encoding="latin-1").read().split("\n")
        paginas[pag] = [html.unescape(re.sub(r"<[^>]+>", "", x)) for x in t]
    return paginas[pag]
n = 0
for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")):
    m = re.match(r"RSSSF \((\w+), linha (\d+)\)", r["fonte"])
    if not m: continue
    ls = linhas(m.group(1)); i = int(m.group(2)) - 1
    dep = None
    nm = r["nome_fonte"].split(" (")[0][:8]
    j0 = next((k for k in range(i + 12, max(0, i - 25), -1) if k < len(ls) and re.match(r"\s*\d+\.", ls[k]) and nm in ls[k]), i)
    for k in range(j0, max(0, j0 - 40), -1):
        h = re.match(r"\s*(Grupo|Group|Serie)\s+\w+\s*\(([^;)]+)", ls[k])
        if h:
            dep = h.group(2).strip(); break
    nota = None
    for k in [j0]:
        if nm in ls[k]:
            if mm := re.search(r"\[(Beni|Pando|La Paz|Oruro|Cochabamba|Chuquisaca|Potos.|Tarija|Santa Cruz|Sucre)\]", ls[k]): nota = mm.group(1)
            break
    d = nota or dep
    if not d or not any(x.lower()[:5] in d.lower() for x in DEPS): continue
    reg = cl.get(r["clube"], {}).get("regiao", "")
    alvo = "Chuquisaca" if d.startswith("Sucre") else d.replace("Potos?", "Potosí")
    if reg and alvo.lower()[:5] != reg.lower()[:5]:
        n += 1
        print(f"{r['temporada']}\t{r['fase']} {r['grupo']}\t{r['nome_fonte']} -> {r['clube']} ({reg})\tgrupo/nota: {d}\t{r['fonte']}")
print(n, "casos", file=sys.stderr)
