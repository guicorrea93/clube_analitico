"""cze-1: 1º, 2º e 3º da Wikipédia tcheca (1. česká fotbalová liga, 'Přehled vítězů') x banco."""
import re, sqlite3
w = open("revisao/EUC/cs_cze_liga.txt", encoding="utf-8").read()
i = w.find("=== Přehled vítězů"); j = w.find("=== Nejlepší kluby")
rows = []
for row in w[i:j].split("|-")[2:]:
    links = re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", row)
    links = [l for l in links if not l.startswith("Soubor")]
    if len(links) >= 4 and re.search(r"\d{4}/\d{4}", links[0]):
        a = re.search(r"(\d{4})/(\d{4})", links[0])
        rows.append((f"{a.group(1)}/{a.group(2)[2:]}", links[1], links[2], links[3]))
MAP = {"AC Sparta Praha": "Sparta Praga", "SK Slavia Praha": "Slavia Praga", "FC Baník Ostrava": "Baník Ostrava", "FC Zbrojovka Brno": "Zbrojovka Brno",
       "SK Sigma Olomouc": "Sigma Olomouc", "FK Jablonec": "Jablonec", "FK Teplice": "Teplice", "1. FK Drnovice": "Drnovice",
       "FC Slovan Liberec": "Slovan Liberec", "FK Viktoria Žižkov": "Viktoria Žižkov", "FK Mladá Boleslav": "Mladá Boleslav",
       "FC Viktoria Plzeň": "Viktoria Plzeň"}
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
b = {}
for t, eid, ca, vi in c.execute("select e.temporada, e.edicao_id, e.campeao_id, e.vice_id from edicao e join competicao co using(competicao_id) where co.slug='cze-1'"):
    t3 = c.execute("select clube_id from classificacao_final where edicao_id=? and posicao=3", (eid,)).fetchone()
    b[t] = (nome.get(ca), nome.get(vi), nome.get(t3[0]) if t3 else None)
ok = 0
for t, x, y, z in rows:
    s = tuple(MAP.get(v, v) for v in (x, y, z))
    if b.get(t) == s: ok += 1
    else: print("DIF", t, "cs:", s, "banco:", b.get(t))
print("linhas", len(rows), "ok", ok)
