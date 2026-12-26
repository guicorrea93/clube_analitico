"""RC6/T10: confere as afirmações do agente 1 sobre o Brasil no 5a862453 (banco e painel). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T10/afirmacoes.py"""
import sqlite3, json, subprocess, collections
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def P(s):
    t = subprocess.run(["git", "show", f"5a862453:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
cols = [r[1] for r in db.execute("PRAGMA table_info(edicao)")]
print("edicao cols:", cols)
q = lambda sql, *a: db.execute(sql, a).fetchall()
# AC não oficiais
ac = q("SELECT e.temporada, e.oficial, e.campeao_id FROM edicao e JOIN competicao c USING (competicao_id) WHERE c.slug='bra-ac-1' AND (e.oficial=0 OR e.oficial='não') ORDER BY e.temporada")
print("AC não oficiais banco:", len(ac), ac[0][0] if ac else None, ac[-1][0] if ac else None, "com campeão:", sum(1 for x in ac if x[2]))
D = P("bra-ac-1"); nof = [(e["ano"], ed.get("campeao")) for e, ed in zip(D["EDS"], D["ED"]) if ed.get("nof")]
print("AC não oficiais painel:", len(nof), nof[:2], nof[-1:], "com campeão:", sum(1 for x in nof if x[1]))
for s, t in (("bra-rn-1", "1920"), ("bra-rn-1", "1921"), ("bra-rn-1", "1925"), ("bra-rn-1", "1926"), ("bra-se-1", "1982"), ("bra-ce-1", "1992"), ("bra-pr-1", "1980"), ("bra-ba-1", "1938"), ("bra-ba-1", "1999"), ("bra-sp-1", "1973")):
    D = P(s)
    for e, ed in zip(D["EDS"], D["ED"]):
        if str(e.get("t") or e["ano"]) == t:
            r = q("""SELECT cc.nome, cv.nome, (SELECT group_concat(x.nome, ' / ') FROM edicao_co_campeao k JOIN clube x ON x.clube_id=k.clube_id WHERE k.edicao_id=e.edicao_id)
                     FROM edicao e JOIN competicao c USING (competicao_id) LEFT JOIN clube cc ON cc.clube_id=e.campeao_id LEFT JOIN clube cv ON cv.clube_id=e.vice_id
                     WHERE c.slug=? AND e.temporada=?""", s, t)
            print(f"{s} {t}: painel campeão={ed.get('campeao')} co={ed.get('co')} vice={ed.get('vice')} 3º={ed.get('terceiro')} | banco {r}")
# Santa Cruz-SE
r = q("""SELECT cl.clube_id, cl.nome, COUNT(*) FROM partida p JOIN clube cl ON cl.clube_id IN (p.mandante_id, p.visitante_id) WHERE cl.nome LIKE 'Santa Cruz-SE%' GROUP BY cl.clube_id""")
print("Santa Cruz-SE jogos no banco (todas as competições):", r)
r = q("""SELECT c.slug, COUNT(*) FROM partida p JOIN edicao e USING (edicao_id) JOIN competicao c USING (competicao_id) JOIN clube cl ON cl.clube_id IN (p.mandante_id, p.visitante_id) WHERE cl.nome='Santa Cruz-SE' GROUP BY c.slug""")
print("  por competição:", r)
D = P("bra-se-1"); n = sum(1 for e in D["EDS"] for g in e["jogos"] if "Santa Cruz-SE" in (e["tab"][g[1]][0], e["tab"][g[2]][0])) + sum(1 for e in D["EDS"] for g in e.get("xj", []) if "Santa Cruz-SE" in (g[1], g[2]))
print("  painel bra-se-1 jogos com placar do Santa Cruz-SE:", n, "+ sem placar:", sum(1 for e in D["EDS"] for g in e.get("sp", []) if "Santa Cruz-SE" in (g[1], g[2])))
# PI outra linhagem
D = P("bra-pi-1"); ol = [e.get("t") or e["ano"] for e in D["EDS"] if "outra linhagem" in (e.get("nota") or "")]
print("PI painel 'outra linhagem':", len(ol), ol)
ol = q("SELECT e.temporada FROM edicao e JOIN competicao c USING (competicao_id) WHERE c.slug='bra-pi-1' AND e.observacao LIKE '%outra linhagem%'")
print("PI banco 'outra linhagem':", len(ol), [x[0] for x in ol])
