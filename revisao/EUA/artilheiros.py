"""Artilheiros do banco x listas da Wikipédia en (Eredivisie: List of Dutch football champions; Bélgica: Belgian Pro League top scorers)."""
import json, re, sqlite3, sys, unicodedata
from collections import defaultdict
slug, arq = sys.argv[1], sys.argv[2]
w = json.load(open(arq, encoding="utf-8"))["parse"]["wikitext"]["*"]
def norm(s): return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
wk = defaultdict(list)
for bloco in w.split("\n|-"):
    m = re.search(r"\[\[(\d{4})[–-]\d{2,4}[^\]]*\]\]", bloco)
    if not m: continue
    a = int(m.group(1))
    nomes = re.findall(r"\{\{sortname\|([^|}]*)\|([^|}]*)", bloco) + [(x, "") for x in re.findall(r"\[\[([^|\]]+)\]\](?=\s*(?:/|\n|$))", bloco) if not re.search(r"\d{4}|Eredivisie|F\.C\.|Ajax|PSV|Feyenoord", x)]
    gols = re.findall(r"align=center\|(\d+)|text-align:center\"\|(\d+)", bloco)
    g = [int(x or y) for x, y in gols]
    if nomes and g: wk[a].append(([norm(f + " " + l) for f, l in nomes], g[-1]))
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
db = defaultdict(list)
for a, j, g in c.execute("select e.ano_inicio, a.jogador, a.gols from artilheiro a join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug=?", (slug,)):
    db[a].append((j, g))
ok = n = 0
for a in sorted(set(db) | set(wk)):
    if a not in wk or a not in db:
        print(a, "só no", "banco" if a in db else "wiki", db.get(a) or wk.get(a)); continue
    n += 1
    wnomes = [x for ns, _ in wk[a] for x in ns]; wg = {g for _, g in wk[a]}
    falha = []
    for j, g in db[a]:
        sob = norm(j).split()[-1] if j else ""
        if not any(sob and sob in x for x in wnomes): falha.append(f"nome {j}")
        if g not in wg: falha.append(f"gols {j} {g} (wiki {sorted(wg)})")
    if len(db[a]) != sum(len(ns) for ns, _ in wk[a]): falha.append(f"qtd banco {len(db[a])} wiki {sum(len(ns) for ns,_ in wk[a])}")
    if falha: print(a, "; ".join(falha), "| banco", db[a], "| wiki", wk[a])
    else: ok += 1
print(f"## {n} temporadas nas duas, {ok} iguais")
