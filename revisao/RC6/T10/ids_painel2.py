"""RC6/T10: mais provas para ids abertos (BRAMG1-009, RC5-094, RC5-103, BRC-001, SP-028, BRMA1-016). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T10/ids_painel2.py"""
import json, subprocess, re, collections, sqlite3
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def P(s, rev="5a862453"):
    t = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "5a862453", "painel/dados/"], capture_output=True, text=True).stdout.split()]
D = P("bra-mg-1"); cl = {r[0] for e in D["EDS"] for r in e["tab"]}
print("bra-mg-1 nomes:", [c for c in cl if re.search(r"13 De|Atl\. |Nacional Atl|Divinopolis", c)])
print("  cidades:", db.execute("SELECT nome, cidade FROM clube WHERE nome IN ('Christovam Colombo','Progresso-BH','Ipanema','Hellênico-MG','Syrio Horizontino')").fetchall())
# RC5-094: parênteses desbalanceados e ids da revisão nas notas
bad = []
for s in slugs:
    D = P(s)
    for e in D["EDS"]:
        n = e.get("nota") or ""
        if n.count("(") != n.count(")") or re.search(r"\b(D-\d+|[A-Z]{2,6}\d?-\d{3}|RC5-\d+)\b|revisão", n):
            bad.append((s, e.get("t") or e["ano"], n[-120:]))
print("RC5-094 notas com parêntese desbalanceado ou id da revisão:", len(bad), collections.Counter(b[0] for b in bad))
for b in bad[:40]: print("  ", b)
# RC5-103
D = P("bra-rs-1")
for e, ed in zip(D["EDS"], D["ED"]):
    if e["ano"] == 1918: print("RC5-103 bra-rs-1 1918 ED", ed, "tab", e["tab"])
# BRC-001
for s in ("bra-al-1", "bra-pa-1", "bra-mt-1", "bra-am-1"):
    D = P(s); n = sum(len(e.get("sp", [])) for e in D["EDS"])
    b = db.execute("SELECT COUNT(*) FROM partida p JOIN edicao e USING (edicao_id) JOIN competicao c USING (competicao_id) WHERE c.slug=? AND p.gols_mandante IS NULL", (s,)).fetchone()[0]
    print("BRC-001", s, "sem placar painel", n, "banco", b)
D = P("bra-al-1")
for e in D["EDS"]:
    if e["ano"] == 2025:
        print("  AL 2025 Igaci na tab:", [r[:2] for r in e["tab"] if "Igaci" in r[0]], "sp Igaci:", [x for x in e.get("sp", []) if "Igaci" in (x[1], x[2])][:3], "nota:", (e.get("nota") or "")[:200])
# SP-028
D = P("bra-sp-1"); cl = {r[0] for e in D["EDS"] for r in e["tab"]}
print("SP-028 nomes:", [c for c in cl if "Red Bull" in c or "Bragantino" in c])
print("  ", db.execute("SELECT nome, cidade FROM clube WHERE nome IN ('Humberto Primeiro','São Caetano EC','São Caetano')").fetchall())
print("  clube_nome:", db.execute("SELECT c.nome, n.nome, n.ano_inicio, n.ano_fim FROM clube_nome n JOIN clube c USING (clube_id) WHERE (c.nome='Juventus-SP' AND n.nome='Ponte Preta') OR (c.nome='União Barbarense' AND n.nome='União Bandeirante') OR (c.nome LIKE 'Inter%Limeira%' AND n.nome LIKE 'Internacional%') OR n.nome LIKE 'Red Bull%'").fetchall())
# BRMA1-016
D = P("bra-ma-1"); n = sum(1 for e in D["EDS"] for g in e["jogos"] if "Moto Club" in (e["tab"][g[1]][0], e["tab"][g[2]][0]))
b = db.execute("SELECT COUNT(*) FROM partida p JOIN edicao e USING (edicao_id) JOIN competicao c USING (competicao_id) WHERE c.slug='bra-ma-1' AND 150 IN (p.mandante_id, p.visitante_id) AND p.gols_mandante IS NOT NULL").fetchone()[0]
print("BRMA1-016 Moto Club bra-ma-1 jogos painel", n, "banco (clube 150)", b, "outros 'Moto' na tab:", sorted({r[0] for e in D["EDS"] for r in e["tab"] if "Moto" in r[0]}))
