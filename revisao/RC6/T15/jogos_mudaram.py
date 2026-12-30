"""RC6/T15 (30/12/2026; de RC6/T14, sem mudança de regra; saídas em revisao/RC6/T15/). Antes: RC6/T14 (30/12/2026): o que mudou de A para B em painel/dados/<slug>.js, por edição, olhando os jogos pelo NOME dos
clubes (e não pelo índice da tabela): jogos que entraram/saíram (mandante, visitante, placar, fase), tabela (linhas por
nome), artilheiros (art) e gols com autor (soma de art e cobertura). Também compara o nº de gols do banco (tabela gol)
e do pacote (gols.csv de PACOTES) por temporada. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T15/jogos_mudaram.py A B slug PACOTES"""
import json, subprocess, sys, sqlite3, csv, collections, os
A_, B_, s, PAC = sys.argv[1:5]
def P(rev):
    t = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
A, B = P(A_), P(B_)
def chave(e): return (e["ano"], e.get("t"))
def jogos(e):
    n = [r[0] for r in e["tab"]]
    return collections.Counter((n[g[1]], n[g[2]], g[3], g[4], e["grupos"][g[0]] if isinstance(g[0], int) else g[0]) for g in e["jogos"])
ea = {chave(e): e for e in A["EDS"]}; eb = {chave(e): e for e in B["EDS"]}
print("edições", len(ea), len(eb), "só A", set(ea) - set(eb), "só B", set(eb) - set(ea))
tj = 0
for k in sorted(set(ea) & set(eb), key=str):
    a, b = ea[k], eb[k]
    ja, jb = jogos(a), jogos(b)
    if ja != jb:
        print(k, "JOGOS só A", list((ja - jb).elements())[:4], "só B", list((jb - ja).elements())[:4], len(list((ja - jb).elements())), len(list((jb - ja).elements())))
    ta = {r[0]: r[1:] for r in a["tab"]}; tb = {r[0]: r[1:] for r in b["tab"]}
    if ta != tb:
        print(k, "TAB", {c: (ta.get(c), tb.get(c)) for c in set(ta) | set(tb) if ta.get(c) != tb.get(c)})
    if [r[0] for r in a["tab"]] != [r[0] for r in b["tab"]]:
        print(k, "ORDEM TAB", [r[0] for r in a["tab"]][:8], "->", [r[0] for r in b["tab"]][:8])
    for c in ("art", "artof", "cob", "g", "j", "gol", "rb", "po", "mv", "nota", "pv", "cor", "est", "ac"):
        if a.get(c) != b.get(c) and c not in ("art",):
            print(k, c, str(a.get(c))[:200], "->", str(b.get(c))[:200])
    if a.get("art") != b.get("art"):
        sa = sum(x[2] for x in a["art"]); sb = sum(x[2] for x in b["art"]); tj += 1
        print(k, "art soma", sa, "->", sb, "top", a["art"][:2], "->", b["art"][:2])
print("edições com art mudado", tj)
# banco x pacote: gols por temporada
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
bg = collections.Counter(dict(db.execute("""SELECT e.temporada, count(*) FROM gol g JOIN partida p USING (partida_id) JOIN edicao e USING (edicao_id)
    JOIN competicao c USING (competicao_id) WHERE c.slug = ? GROUP BY 1""", (s,))))
pg = collections.Counter()
part = {r["id"]: r for r in csv.DictReader(open(os.path.join(PAC, s, "pacote", "partidas.csv"), encoding="utf-8"))}

cab = None
for r in csv.DictReader(open(os.path.join(PAC, s, "pacote", "gols.csv"), encoding="utf-8")):
    cab = cab or list(r)
    p = part.get(r.get("partida_id"))
    pg[p["temporada"] if p else "?"] += 1
print("cab gols.csv", cab, "cab partidas", list(next(iter(part.values())))[:8])
print("gols banco", sum(bg.values()), "pacote", sum(pg.values()))
dif = {k: (bg.get(k), pg.get(k)) for k in set(bg) | set(pg) if bg.get(k) != pg.get(k)}
print("temporadas com banco != pacote", dif)
# ordem dos jogos: edições em que só a ordem mudou (o mesmo conjunto)
for k in sorted(set(ea) & set(eb), key=str):
    a, b = ea[k], eb[k]
    if a["jogos"] != b["jogos"] and jogos(a) == jogos(b):
        print(k, "só a ORDEM dos jogos mudou", len(a["jogos"]))
