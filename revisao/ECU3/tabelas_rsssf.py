"""Lê TODAS as tabelas da seção "Segunda Categoría" das páginas da RSSSF de 2002-2010 (com e sem ponto depois da
posição, que o leitor da coleta não lê) e compara com a soma dos jogos do pacote entre os clubes de cada tabela.
O nome da página vira clube pelo próprio jogo do pacote (fonte_id rsssf:<pág>:<linha>).
Uso: python -I revisao/ECU3/tabelas_rsssf.py"""
import csv, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/ecu-3/pacote/"
sa = lambda s: re.sub(r"[^a-z0-9]", "", "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower())
nomes = defaultdict(dict)   # ano -> nome da página -> clube
for r in csv.DictReader(open(P + "clubes.csv", encoding="utf-8")):
    for it in r["nomes_fonte"].split("|"):
        p = it.split(":")
        if p[0] != "rsssf": continue
        a = p[-1]; a0, a1 = (a.split("-") + [a])[:2]
        for y in range(int(a0), int(a1) + 1): nomes[y][sa(":".join(p[1:-1]))] = r["clube"]
jogos = defaultdict(list); pags = {}
JOGO = re.compile(r"^\s*(.+?)\s+(?:\d+\s*-\s*\d+|n/p|awd|lt|bt|-)\s+(.+?)(?:\s{2,}|\s*\[|\s*$)")
for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    jogos[int(j["temporada"])].append(j)
    m = re.match(r"rsssf:(\w+):(\d+)", j["fonte_id"])
    if not m: continue
    pg = m.group(1)
    if pg not in pags: pags[pg] = open(f"data/coleta/ecu-1/rsssf/{pg}.html", encoding="latin-1").read().split("\n")
    l = re.sub(r"<[^>]*>", "", pags[pg][int(m.group(2)) - 1])
    mm = JOGO.match(l)
    if mm:
        nomes[int(j["temporada"])].setdefault(sa(mm.group(1)), j["mandante"])
        nomes[int(j["temporada"])].setdefault(sa(mm.group(2)), j["visitante"])
pag = {2002: "ecua02", 2003: "ecua03", 2004: "ecua04", 2005: "ecua05", 2006: "ecua06", 2007: "ecua07", 2008: "ecua08", 2009: "ecua09", 2010: "ecua2010"}
LIN = re.compile(r"^\s*(\d+)\s*\.?\s*([A-Za-zÀ-ÿ\"'.(), ]+?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)")
tot = ok = 0; vistos = set()
for ano, f in pag.items():
    txt = re.sub(r"<[^>]*>", "", open(f"data/coleta/ecu-1/rsssf/{f}.html", encoding="latin-1").read())
    i = txt.lower().find("segunda categor"); sec = txt[i:].split("\n") if i >= 0 else []
    blocos, cur = [], []
    for k, l in enumerate(sec):
        m = LIN.match(l)
        if m: cur.append((k, m))
        elif cur and not re.match(r"^\s*[- ]+$", l) and l.strip(): blocos.append(cur); cur = []
    if cur: blocos.append(cur)
    for b in blocos:
        if len(b) < 3: continue
        linhas = []
        for k, m in b:
            nm = m.group(2).strip()
            c = nomes[ano].get(sa(nm)) or nomes[ano].get(sa(re.sub(r"\(.*?\)", "", nm)))
            linhas.append((nm, c, [int(m.group(x)) for x in (3, 4, 5, 6, 7, 8)]))
        chave = (ano, tuple(tuple(t) for _, _, t in linhas))
        if chave in vistos: continue   # a mesma tabela repetida ("Final Tables" no fim da página)
        vistos.add(chave)
        cl = {c for _, c, _ in linhas if c}
        if len(cl) < 3: continue
        tot += 1
        js = [j for j in jogos[ano] if j["mandante"] in cl and j["visitante"] in cl and j["gols_mandante"] != ""]
        st = defaultdict(lambda: [0] * 6)
        for j in js:
            gm, gv = int(j["gols_mandante"]), int(j["gols_visitante"])
            for a, bb, x, y in ((j["mandante"], j["visitante"], gm, gv), (j["visitante"], j["mandante"], gv, gm)):
                v = st[a]; v[0] += 1; v[4] += x; v[5] += y; v[1 if x > y else 2 if x == y else 3] += 1
        dif = [f"{nm} ({c}): tabela {t} jogos {st[c] if c else '-'}" for nm, c, t in linhas if not c or st[c] != t]
        if dif: print(f"{ano} {f} linha {b[0][0]} da seção ({len(linhas)} clubes; {len(js)} jogos no pacote)\n   " + "\n   ".join(dif))
        else: ok += 1
print(f"tabelas lidas: {tot}; fecham: {ok}", file=sys.stderr)
