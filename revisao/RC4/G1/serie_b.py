"""RC4/G1: Série B (SB-013, SB-017, TL-003, RV-003, RC-001, QA-005..012, SB-026, TL-005)."""
from comum import *
from collections import Counter
con = banco()
S = "bra-serie-b"
print("== SB-013 artilheiro")
for t in ["1971", "1988", "1989", "1990", "2004", "2016"]:
    print("  ", t, con.execute("SELECT a.jogador, a.gols FROM artilheiro a JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND e.temporada=? ORDER BY a.gols DESC", (S, t)).fetchall()[:3])
    e, _ = site_jogos(S, t); print("     site artof", e["artof"][:3] if e else None)
print("== SB-017 sem data / mesma data")
for t in ["1971", "1985", "1990", "1991", "1994", "1997", "1998"]:
    js = jogos_banco(con, S, t)
    sd = sum(1 for r in js if not r[1]); c = Counter(r[1] for r in js if r[1]).most_common(1)
    print("  ", t, "jogos", len(js), "sem data", sd, "data mais comum", c)
def conflitos(t):
    js = jogos_banco(con, S, t); n = Counter()
    for r in js:
        if r[1]:
            n[(r[1], r[2])] += 1; n[(r[1], r[3])] += 1
    return sum(v for v in n.values() if v > 1), [k for k, v in n.items() if v > 1][:4]
print("== TL-003/RC-001/QA-012 conflitos (clube com 2+ jogos no dia; contagem de aparições)")
for t in ["1980", "1981", "1982", "1988", "1989", "1990", "1991", "1997", "1998", "1999", "2009"]:
    print("  ", t, conflitos(t))
print("== RV-003")
for r in [x for x in jogos_banco(con, S, "1980") if "Semi" in (x[9] or "")]: print("  1980", r[:6], r[9])
for a, b in [("Moto Club", "Treze"), ("Remo", "Ceará")]:
    for r in jogo_banco(con, S, "1990", a, b): print("  1990", r[:6], r[9], r[10], r[11])
for a, b in [("Joinville", "Juventude"), ("Blumenau", "Figueirense")]:
    for r in jogo_banco(con, S, "1991", a, b): print("  1991", r[:6])
print("== RC-001")
for a, b in [("XV de Piracicaba", "Guarani"), ("Guarani", "Rio Branco-AC"), ("Rio Branco-AC", "XV de Novembro")]:
    for r in jogo_banco(con, S, "1990", a, b): print("  1990", r[:6])
for a, b in [("Sampaio Corrêa", "Criciúma"), ("Vila Nova-GO", "Botafogo-SP"), ("Volta Redonda", "Santa Cruz")]:
    for r in jogo_banco(con, S, "1998", a, b): print("  1998", r[:6], r[11])
for r in jogo_banco(con, "bra-serie-a", "1997", "Santos", "América-RN"): print("  A1997", r[:6], r[11])
print("== QA-005 1971 grupo A")
js = [r for r in jogos_banco(con, S, "1971") if r[10] and "A" == r[10].split()[-1] and r[9] == "Primeira fase"]
for r in js: print("  ", r[:6], r[10])
e, _ = site_jogos(S, "1971"); print("  site 1971 j", e["j"], "g", e["g"], "nota:", e["nota"][:200])
print("== QA-006/007/009/010/011/008")
for t, a, b in [("1972", "Atlético-BA", "Central"), ("1981", "Flamengo-PI", "Remo"), ("1992", "Ceará", "Fortaleza"), ("1994", "Democrata-GV", "Sergipe"),
                ("1982", "América-MG", "Uberaba"), ("1982", "Criciúma", "Athletico-PR"), ("1971", "Ferroviário-CE", "Itabaiana"), ("1981", "Flamengo-PI", "Rio Negro-AM"),
                ("1981", "Ceará", "Rio Negro-AM"), ("1991", "Independência", "Paysandu")]:
    for r in jogo_banco(con, S, t, a, b): print("  ", r[:9], r[9], (r[12] or "")[:80])
    _, sj = site_jogos(S, t)
    print("     site", [j[1:5] for j in sj if a in (j[1], j[2]) and b in (j[1], j[2])])
print("== SB-026 / TL-005")
print("  ", con.execute("SELECT e.temporada, e.oficial, e.observacao FROM edicao e JOIN competicao c USING(competicao_id) WHERE c.slug=? AND (e.oficial=0 OR e.temporada IN ('1979','1986','1987','2000'))", (S,)).fetchall())
print("  edições B:", [x["ano"] for x in site(S)["ED"]])
for sl in ["bra-serie-c"]:
    print("  ", sl, con.execute("SELECT e.temporada, e.oficial, substr(e.observacao,1,150) FROM edicao e JOIN competicao c USING(competicao_id) WHERE c.slug=? AND e.oficial=0", (sl,)).fetchall())
    d = site(sl)
    for x in d["ED"]:
        if x["ano"] in (1987, 2000): print("   site ED", x)
    for x in d["EDS"]:
        if x["ano"] in (1987, 2000): print("   site EDS", x["id"], x["j"], x["nota"][:200])
    print("   cartoes", d["TX"]["cartoes"][:600])
