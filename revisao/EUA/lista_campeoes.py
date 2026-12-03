"""Compara campeão, vice e 3º do banco com a lista da Wikipédia en (List of Belgian/Scottish football champions)."""
import json, re, sqlite3, sys, unicodedata
slug, arq = sys.argv[1], sys.argv[2]
w = json.load(open(arq, encoding="utf-8"))["parse"]["wikitext"]["*"]
def limpa(x):
    x = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|\{\{efn.*?\}\}|\{\{refn.*?\}\}", "", x, flags=re.S)
    x = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", x)
    x = re.sub(r"\{\{[^}]*\}\}", "", x); x = re.sub(r"'''?|\(\d+\)", "", x)
    return x.strip()
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(r|k|kv|kfc|rfc|fc|sc|rsc|krc|kaa|ksk|ksv|vv|r\.|royal|royale|sporting|club|de|f\.c\.|a\.c\.|ac|rc|cs|vac)\b", " ", s)
    return set(t for t in re.split(r"[^a-z0-9]+", s) if len(t) > 2)
lin = {}
for linha in w.split("\n|-"):
    m = re.search(r"\[\[(\d{4})[–-](\d{2,4})[^\]]*\]\]\s*(.*)", linha, re.S) or re.search(r"\|\s*(\d{4})[–-](\d{2,4})\s*(.*)", linha, re.S)
    if not m: continue
    cels = [limpa(x) for x in re.split(r"\|\||\n\|", m.group(3))]
    cels = [x for x in cels if x and not x.startswith("align") and not x.startswith("style")]
    lin[int(m.group(1))] = cels[:3]
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
n = ok = 0
for t, a, camp, vice, co in c.execute("select temporada, ano_inicio, campeao_id, vice_id, co_campeao_id from edicao join competicao using(competicao_id) where slug=? order by ano_inicio", (slug,)):
    tres = c.execute("select clube_id from classificacao_final join edicao using(edicao_id) join competicao using(competicao_id) where slug=? and temporada=? and posicao=3", (slug, t)).fetchone()
    b = [nome.get(camp), nome.get(vice), nome.get(tres[0]) if tres else None]
    wl = lin.get(a)
    if not wl: print(t, "sem linha na lista", b); continue
    n += 1
    dif = [k for k in range(min(3, len(wl))) if b[k] and not (norm(b[k]) & norm(wl[k]))]
    if dif or not b[0]: print(t, "banco", b, "| wiki", wl, "| difere em", dif)
    else: ok += 1
print(f"## {n} temporadas comparadas, {ok} iguais")
