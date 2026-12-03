"""RC4/G1: Série A (SA-016, SA-017, SA-023, SA-024, SA-025, QA-001..004, SA-031, CL-025)."""
from comum import *
con = banco()
S = "bra-serie-a"
def tab_site(chave, nomes):
    e, _ = site_jogos(S, chave)
    if not e: print("  site sem", chave); return
    for r in e["tab"]:
        if any(n == r[0] for n in nomes): print("  site", chave, r)
def tab_banco(temp, nomes):
    for r in con.execute("""SELECT cl.nome, cf.posicao, cf.jogos, cf.vitorias, cf.empates, cf.derrotas, cf.gols_pro, cf.gols_contra, cf.pontos
        FROM classificacao_final cf JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) JOIN clube cl USING(clube_id)
        WHERE c.slug=? AND e.temporada=?""", (S, temp)):
        if r[0] in nomes: print("  banco", temp, r)
print("== SA-016 1986")
n = ["Criciúma", "Inter de Limeira", "Treze", "Central", "Joinville", "Sergipe"]
tab_banco("1986", n); tab_site("1986", n)
for r in jogo_banco(con, S, "1986", "Joinville", "Sergipe"): print("  jogo", r[:10], r[12])
print("  clubes 1986 banco:", con.execute("SELECT count(*) FROM classificacao_final cf JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND e.temporada='1986'", (S,)).fetchone())
print("== SA-017")
tab_banco("1979", ["Vasco", "Central", "River-PI"]); tab_site("1979", ["Vasco", "Central", "River-PI"])
for r in jogo_banco(con, S, "1979", "Central", "Vasco"): print("  jogo", r[:10])
tab_banco("1984", ["Portuguesa", "Botafogo"]); tab_site("1984", ["Portuguesa", "Botafogo"])
for r in jogo_banco(con, S, "1984", "Portuguesa", "Botafogo"): print("  jogo", r[:10])
print("== SA-023")
for nm in ["Josiel Da Rocha", "Josiel", "Fernandao", "Fernandão", "Andre Felipe", "André Felipe", "Luciano da Rocha Neves", "Alerrandro Barra Mansa Realino de Souza", "Alerrandro", "Kleber", "Kléber Pereira"]:
    q = con.execute("""SELECT e.temporada, count(*) FROM gol g JOIN partida p USING(partida_id) JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id)
       WHERE c.slug=? AND g.jogador=? GROUP BY e.temporada""", (S, nm)).fetchall()
    a = con.execute("""SELECT e.temporada, a.gols FROM artilheiro a JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND a.jogador=?""", (S, nm)).fetchall()
    print("  ", nm, "gol:", q, "artilheiro:", a)
d = site(S)
txt = json.dumps(d, ensure_ascii=False)
for nm in ["Josiel Da Rocha", "Fernandao", "Andre Felipe", "Luciano da Rocha Neves", "Alerrandro Barra Mansa"]:
    print("   site contém", nm, nm in txt)
print("== SA-024")
for r in jogo_banco(con, S, "2005", "Brasiliense", "Vasco"): print("  ", r[:10], r[12])
print("  resultado_especial na Série A:", con.execute("SELECT e.temporada, p.resultado_especial, count(*) FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND p.resultado_especial IS NOT NULL AND p.resultado_especial<>'' GROUP BY 1,2", (S,)).fetchall())
for r in jogo_banco(con, S, "2016", "Chapecoense", "Atlético-MG"): print("  2016", r[:10], r[12])
e, _ = site_jogos(S, "2005"); print("  site 2005 nota:", e["nota"][:300])
e, _ = site_jogos(S, "2016"); print("  site 2016 nota:", e["nota"][:300], "j", e["j"])
print("== SA-025")
for r in jogo_banco(con, S, "1996", "Santos", "Portuguesa"): print("  ", r[:4], r[9], r[11], r[12])
for r in jogo_banco(con, S, "1997", "Vasco", "Atlético-MG"): print("  ", r[:6], r[12])
for r in jogo_banco(con, S, "1997", "Santos", "América-RN"): print("  ", r[:6], r[12])
for t in ["1996", "1997", "1998", "1995", "1974"]:
    print("  sem data", t, con.execute("SELECT count(*) FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND e.temporada=? AND (p.data IS NULL OR p.data='')", (S, t)).fetchone())
print("== QA-001")
for r in jogo_banco(con, S, "2001", "Bahia", "Ponte Preta"): print("  ", r[:10])
for r in jogo_banco(con, S, "2001", "Fluminense", "Ponte Preta"): print("  ", r[:10])
_, js = site_jogos(S, "2001")
print("  site", [j for j in js if "Ponte Preta" in (j[1], j[2]) and ("Bahia" in (j[1], j[2]) or "Fluminense" in (j[1], j[2]))])
print("== QA-002 1959")
for a, b in [("Atlético-MG", "Rio Branco-ES"), ("Bahia", "Santos"), ("Ceará", "ABC"), ("Tuna", "Ferroviário-MA"), ("Athletico-PR", "Hercílio Luz"), ("Sport", "Tuna")]:
    for r in jogo_banco(con, S, "1959", a, b): print("  ", r[:10])
_, js = site_jogos(S, "1959")
print("  site", [j for j in js if "Atlético-MG" in (j[1], j[2]) and "Rio Branco-ES" in (j[1], j[2])])
print("  site", [j for j in js if "Tuna Luso" in (j[1], j[2]) or "Hercílio Luz" in (j[1], j[2])])
print("== QA-003 datas (amostra)")
for r in jogo_banco(con, S, "1995", "Cruzeiro", "Juventude"): print("  ", r[:6], r[9], r[11])
for r in [x for x in jogos_banco(con, S, "1999") if x[11] in (6, 11, "6", "11")][:6]: print("  1999", r[:6], r[11])
print("== QA-004 1988 pênaltis")
print("  ", con.execute("SELECT count(*), sum(p.penaltis_mandante IS NOT NULL), sum(p.observacao LIKE '%enalti%') FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND e.temporada='1988'", (S,)).fetchone())
_, js = site_jogos(S, "1988"); print("  site jogos com pen:", sum(1 for j in js if j[6]))
print("== SA-031 1987")
print("  ", con.execute("SELECT count(DISTINCT cf.clube_id) FROM classificacao_final cf JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND e.temporada='1987'", (S,)).fetchone(),
      con.execute("SELECT count(*) FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND e.temporada='1987'", (S,)).fetchone(),
      con.execute("SELECT f.nome, count(*) FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) JOIN fase f USING(fase_id) WHERE c.slug=? AND e.temporada='1987' GROUP BY f.nome", (S,)).fetchall())
e, _ = site_jogos(S, "1987"); print("  site 1987 j", e["j"], "clubes", len(e["tab"]), e["grupos"], e["nota"][:200])
print("== CL-025 / CL-029")
print("  ", con.execute("SELECT clube_id, nome, cidade, nome_completo FROM clube WHERE nome LIKE 'Brasília%'").fetchall())
print("  site contém 'Brasília EC':", "Brasília EC" in txt)
