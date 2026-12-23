"""Revisão CHI3: Transición 2013 do pacote (fonte: Wikipédia es) x a seção "Segunda División" da página da RSSSF chile2013
(data/coleta/chi-1/rsssf/chile2013.html, que a coleta da chi-3 não usou): jogo casado por data (±1 dia) e placar; mostra os
que não casam. Uso (na raiz): python -I revisao/CHI3/rsssf2013T.py"""
import csv, re, sys, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
L = open("data/coleta/chi-1/rsssf/chile2013.html", encoding="latin-1").read().split("\n")
i0 = next(i for i, l in enumerate(L) if 'name="segunda"' in l)
M = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6, "Jul": 7}
data = None; rs = []
for l in L[i0:]:
    if l.startswith("</pre>"): break
    m = re.match(r"\[(\w{3}) (\d+)\]", l.strip())
    if m and m.group(1) in M: data = dt.date(2013, M[m.group(1)], int(m.group(2))); continue
    m = re.match(r"^(\S.*?)\s+(\d+)-(\d+)\s+(\S.*?)\s*(\[.*)?$", l)
    if m and data and not re.match(r"^\s*\d+\.", l): rs.append((data, m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)))
pk = [r for r in csv.DictReader(open("data/coleta/chi-3/pacote/partidas.csv", encoding="utf-8")) if r["temporada"] == "2013 Transición"]
def chave(a, nome):
    ws = [w for w in re.findall(r"\w+", a.lower()) if len(w) >= 4 and w not in ("dep", "deportes")]
    return any(w[:5] in nome.lower().replace("ñ", "n") or w[:5] in nome.lower() for w in ws)


usados = set(); ok = 0
for d, a, ga, gb, b in rs:
    c = [r for r in pk if r["id"] not in usados and r["data"] and abs((dt.date.fromisoformat(r["data"]) - d).days) <= 1
         and (int(r["gols_mandante"]), int(r["gols_visitante"])) == (ga, gb) and chave(a, r["mandante"])]
    if c: usados.add(c[0]["id"]); ok += 1
    else: print("RSSSF sem par no pacote:", d, a, ga, gb, b)
print(f"RSSSF {len(rs)} jogos; casados no pacote (data ±1, placar e mandante): {ok}; pacote {len(pk)}")
