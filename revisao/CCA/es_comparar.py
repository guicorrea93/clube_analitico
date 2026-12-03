"""Jogos de uma edição do banco x Wikipédia es (matriz 'football results' ou linhas datadas '|16 de septiembre de 1909||A||3-1||B').
uso: python -I revisao/CCA/es_comparar.py <slug> <temporada> <arquivo_json> [--map=Nome=Banco]"""
import json, re, sys, sqlite3, unicodedata, datetime
sys.stdout.reconfigure(encoding="utf-8")
MES = {m: i for i, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(), 1)}
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s); s = re.sub(r"[^a-z0-9 ]", " ", s)
    stop = {"fc", "cf", "club", "de", "deportivo", "futbol", "cd", "ac", "c", "f", "a", "d", "real", "the", "rc", "fv", "del"}
    return {w for w in s.split() if w not in stop and len(w) > 1}
def link(x):
    x = re.sub(r"\[\[(?:File|Archivo|Imagen|Image):[^\]]*\]\]", "", x)
    m = re.search(r"\[\[([^\]|]*)(?:\|([^\]]*))?\]\]", x)
    return (m.group(2) or m.group(1)) if m else re.sub(r"'''?", "", x).strip()
args = [a for a in sys.argv[1:] if not a.startswith("--")]
slug, temp, arq = args
manual = dict(a[6:].split("=", 1) for a in sys.argv[1:] if a.startswith("--map="))
t = json.load(open(arq, encoding="utf-8"))["parse"]["wikitext"]["*"]
fonte = [m for m in re.findall(r"fuente\s*=\s*([^\n]*)", t)][:1]
jogos_es = []
nomes = {k: link(v) for k, v in re.findall(r"\|\s*nombre_([A-Z0-9]+)\s*=\s*([^\n]*)", t)}
for a, b, g1, g2 in re.findall(r"partido_([A-Z0-9]+)_([A-Z0-9]+)\s*=\s*(\d+)\s*[-–]\s*(\d+)", t):
    jogos_es.append((None, nomes.get(a, a), nomes.get(b, b), int(g1), int(g2)))
for d, mes, ano, m, g1, g2, v in re.findall(r"\n\|\s*(\d{1,2}) de ([a-z]+) de (\d{4})\s*\|\|(.*?)\|\|\s*(?:align=\"center\"\|)?\s*(\d+)\s*[-–]\s*(\d+)\s*\|\|(.*?)\|\|", t):
    jogos_es.append((datetime.date(int(ano), MES[mes], int(d)).isoformat(), link(m), link(v), int(g1), int(g2)))
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
eid = db.execute("select edicao_id from edicao e join competicao c using(competicao_id) where c.slug=? and e.temporada=?", (slug, temp)).fetchone()[0]
jogos = db.execute("""select p.data, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante, f.nome from partida p join clube cm on cm.clube_id=p.mandante_id
    join clube cv on cv.clube_id=p.visitante_id join fase f on f.fase_id=p.fase_id where p.edicao_id=?""", (eid,)).fetchall()
clubes = sorted({j[1] for j in jogos} | {j[2] for j in jogos})
def casa(n):
    if n in manual: return manual[n]
    k = norm(n); best = max(clubes, key=lambda c: (len(k & norm(c)), -len(k ^ norm(c))))
    return best if k & norm(best) else None
usados, ok, dif, sem, dex, dd = set(), 0, [], [], 0, []
mapa = {}
for d, m, v, g1, g2 in jogos_es:
    cm, cv = casa(m), casa(v); mapa[m] = cm; mapa[v] = cv
    c = [(i, j) for i, j in enumerate(jogos) if i not in usados and j[1] == cm and j[2] == cv]
    if d: c.sort(key=lambda x: abs((datetime.date.fromisoformat(x[1][0]) - datetime.date.fromisoformat(d)).days) if x[1][0] else 999)
    if not c: sem.append((d, m, v, g1, g2)); continue
    i, j = c[0]; usados.add(i)
    if (j[3], j[4]) == (g1, g2): ok += 1
    else: dif.append((d, j[0], cm, cv, f"es {g1}-{g2}", f"banco {j[3]}-{j[4]}", j[5]))
    if d:
        if j[0] == d: dex += 1
        else: dd.append((d, j[0], cm, cv))
print(f"== {slug} {temp}: es {len(jogos_es)} jogos (fonte da página: {fonte[0][:80] if fonte else '-'}) | banco {len(jogos)} | placar igual {ok} | diferente {len(dif)} | sem par {len(sem)} | data igual {dex} | data diferente {len(dd)}")
for x in dif: print("   PLACAR", x)
for x in dd: print("   DATA", x)
for x in sem[:10]: print("   SEM PAR", x, mapa.get(x[1]), mapa.get(x[2]))
if "--mapa" in sys.argv: print("   MAPA", mapa)
