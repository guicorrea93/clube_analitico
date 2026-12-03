"""Pódio por edição: pacote x banco x painel (dados locais). Uso: python -I revisao/EUA/podio.py <slug>"""
import csv, json, sqlite3, sys
slug = sys.argv[1]
P = f"data/coleta/{slug}/pacote/"
ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
cf = {}
for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")):
    cf.setdefault(r["temporada"], []).append(r)
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
db = {t: (nome.get(a), nome.get(b), nome.get(cc), o) for t, a, b, cc, o in c.execute(
    "select temporada, campeao_id, vice_id, co_campeao_id, oficial from edicao join competicao using(competicao_id) where slug=?", (slug,))}
s = open(f"painel/dados/{slug}.js", encoding="utf-8").read()
d = json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
pn = {e["t"]: e for e in d["ED"]}
print("temporada | pacote camp/vice/co | banco | painel camp/vice/3º | 1º-2º-3º classif | obs")
for t in sorted(set(ed) | set(db) | set(pn), key=lambda x: x[:4]):
    e = ed.get(t, {}); b = db.get(t); p = pn.get(t, {})
    cl = sorted(cf.get(t, []), key=lambda r: int(r["posicao"]))
    top = [f'{r["posicao"]}:{r["clube"]}' for r in cl[:3]]
    flag = []
    if b and (e.get("campeao") or None) != b[0]: flag.append("CAMP pacote!=banco")
    if p and (p.get("campeao") or None) != (e.get("campeao") or None): flag.append("CAMP painel!=pacote")
    if p and (p.get("vice") or None) != (e.get("vice") or None): flag.append("VICE painel!=pacote")
    if e.get("campeao") and cl and cl[0]["clube"] != e["campeao"]: flag.append("campeão não é 1º")
    if e.get("vice") and len(cl) > 1 and cl[1]["clube"] != e["vice"] and not e.get("co_campeao"): flag.append("vice não é 2º")
    print(" | ".join([t, f'{e.get("campeao")}/{e.get("vice")}/{e.get("co_campeao","")}', str(b), f'{p.get("campeao")}/{p.get("vice")}/{p.get("terceiro")} nota={p.get("nota","")[:60]}', ", ".join(top), " ".join(flag)]))
