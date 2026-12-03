"""RC4/G1: Séries C e D e Copa (QC-001, SD-011, RC-005, QC-005, CB-007, QC-008, QC-009, QC-011, CB-005, SC-016)."""
from comum import *
con = banco()
D, C, CB = "bra-serie-d", "bra-serie-c", "bra-copa-do-brasil"
def tres(s, t, a, b, data=None):
    p = [r for r in pacote(s) if r["temporada"].startswith(t) and {a, b} <= {r["mandante"], r["visitante"]} and (data is None or r["data"] == data)]
    for r in p: print("   pac", r["data"], r["mandante"], r["gols_mandante"], "x", r["gols_visitante"], r["visitante"], "pen", r["penaltis_mandante"], r["penaltis_visitante"], r["resultado_especial"], "|", r["fase"], "|", (r["observacao"] or "")[:90])
    for r in jogo_banco(con, s, t + "%", a, b):
        if data is None or r[1] == data: print("   banco", r[1], r[2], r[4], "x", r[5], r[3], "pen", r[6], r[7], r[8])
    _, sj = site_jogos(s, t)
    print("   site", [j[1:5] + (j[6],) for j in sj if a in (j[1], j[2]) and b in (j[1], j[2])])
print("== QC-001 pênaltis (D)")
L = [("2011", "Oeste", "Cianorte", "2011-09-30", "4", "3"), ("2011", "Mirassol", "Oeste", "2011-10-16", "3", "4"), ("2012", "Cianorte", "Mogi Mirim", "2012-09-23", "2", "4"),
     ("2014", "Rio Branco-AC", "Anapolina", "2014-10-04", "12", "13"), ("2020", "Bragantino-PA", "Juventude-MA", "2020-12-12", "3", "4"), ("2020", "Mirassol", "Caxias", "2020-12-13", "3", "0"),
     ("2020", "Fast-AM", "Moto Club", "2020-12-13", "6", "5"), ("2020", "Fast-AM", "Globo FC", "2020-12-26", "6", "5"), ("2020", "Altos", "Salgueiro", "2020-12-27", "4", "2"),
     ("2021", "Campinense", "Sergipe", "2021-09-18", "4", "2"), ("2021", "Joinville", "Bangu", "2021-09-18", "4", "3"), ("2021", "Santo André", "Esportivo-RS", "2021-09-18", "4", "5"),
     ("2021", "Juazeirense", "Atlético Cearense", "2021-09-18", "3", "5"), ("2021", "Portuguesa", "Caxias", "2021-09-18", "1", "4"), ("2021", "Joinville", "Uberlândia", "2021-10-02", "1", "3"),
     ("2021", "Campinense", "América-RN", "2021-10-16", "4", "2"), ("2021", "Ferroviária-SP", "Atlético Cearense", "2021-10-17", "3", "4")]
ok = 0; probs = []
P = pacote(D)
site_pen = {}
for t, m, v, dt, pm, pv in L:
    p = [r for r in P if r["temporada"] == t and r["mandante"] == m and r["visitante"] == v and r["data"] == dt]
    b = [r for r in jogos_banco(con, D, t) if r[2] == m and r[3] == v and r[1] == dt]
    _, sj = site_jogos(D, t)
    s = [j for j in sj if j[1] == m and j[2] == v]
    okp = p and (p[0]["penaltis_mandante"], p[0]["penaltis_visitante"]) == (pm, pv)
    okb = b and (str(b[0][6]), str(b[0][7])) == (pm, pv)
    oks = any(j[6] and [str(x) for x in j[6]] == [pm, pv] for j in s)
    if okp and okb and oks: ok += 1
    else: probs.append((t, m, v, dt, pm, pv, p and (p[0]["penaltis_mandante"], p[0]["penaltis_visitante"]), b and b[0][6:8], [j[6] for j in s]))
print("   ok nos 3:", ok, "de", len(L)); [print("   ", x) for x in probs]
print("== SD-011"); tres(D, "2013", "Botafogo-PB", "Salgueiro")
print("== RC-005 (D 2014)")
e, _ = site_jogos(D, "2014"); print("   site j", e["j"], "g", e["g"])
print("   banco", con.execute("SELECT count(*), sum(gols_mandante+gols_visitante) FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) WHERE c.slug=? AND e.temporada='2014'", (D,)).fetchone())
for a, b in [("Itaporã", "Villa Nova-MG"), ("Anapolina", "Itaporã"), ("Barueri", "CEOV Operário")]: tres(D, "2014", a, b)
P14 = [r for r in pacote(D) if r["temporada"] == "2014"]
print("   pacote 2014 jogos", len(P14), "gols", sum(int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0) for r in P14), "especiais", [(r["mandante"], r["visitante"], r["gols_mandante"], r["gols_visitante"], r["resultado_especial"]) for r in P14 if r["resultado_especial"]])
print("== QC-005"); tres(CB, "1995", "Nacional-AM", "Cristal"); tres(CB, "1998", "Bahia", "Botafogo-PB")
print("== CB-007")
tres(CB, "1999", "Náutico", "Santa Cruz")
for t in ["1999", "2007", "2019", "2021"]:
    e, sj = site_jogos(CB, t)
    print("   ", t, "pacote", sum(1 for r in pacote(CB) if r["temporada"] == t), "banco", len(jogos_banco(con, CB, t)), "site j", e["j"], "clubes site", len(e["tab"]))
tres(CB, "2007", "Rio Branco-PR", "Villa Nova-MG"); tres(CB, "2007", "Avaí", "Villa Nova-MG")
tres(CB, "2019", "Aparecidense", "Ponte Preta")
tres(CB, "2021", "CRB", "Cuiabá"); tres(CB, "2021", "Sergipe", "Cuiabá"); tres(CB, "2021", "CRB", "Goianésia")
print("== QC-011"); tres(C, "2007", "ABC", "Vera Cruz-PE")
print("== QC-009")
d = site(C)
print("   site ED 1981", [x for x in d["ED"] if x["ano"] == 1981])
print("   'Manchete' no site C:", "Manchete" in json.dumps(d, ensure_ascii=False))
print("   banco vice 1981", con.execute("SELECT cl.nome FROM edicao e JOIN competicao c USING(competicao_id) JOIN clube cl ON cl.clube_id=e.vice_id WHERE c.slug=? AND e.temporada='1981'", (C,)).fetchall())
print("   clube_nome Santo Amaro-PE", con.execute("SELECT nome, ano_inicio, ano_fim FROM clube_nome WHERE clube_id=686").fetchall())
print("== SC-016 (12 jogos)")
for t, a, b in [("1981", "Izabelense", "Santo Amaro-PE"), ("1990", "Estudantes", "Campinense"), ("1992", "Nacional-AM", "Tuna Luso"), ("1992", "Rio Branco-MG", "Marília"),
                ("1994", "Caldas", "Vila Nova-GO"), ("1994", "Juventus-SP", "Valeriodoce"), ("1996", "Comercial-RP", "União Bandeirante"), ("1998", "Itabaiana", "São Raimundo"),
                ("1998", "Anapolina", "São Caetano"), ("2008", "Rio Branco-AC", "Fast-AM"), ("2013", "CRB", "Luverdense")]:
    print("  ", t, a, b); tres(C, t, a, b)
print("== CB-005")
for t, a, b in [("1990", "Santa Cruz", "América-RN"), ("1991", "Remo", "Vitória"), ("1993", "4 de Julho", "Palmeiras"), ("1994", "4 de Julho", "Palmeiras"), ("2000", "Fluminense", "Santa Cruz"),
                ("2000", "Rio Negro-AM", "Nacional-AM"), ("2002", "São Raimundo", "América-RN"), ("2007", "Baré", "América-RN"), ("2013", "ASA", "Flamengo"), ("2014", "América-RN", "Fluminense")]:
    print("  ", t, a, b); tres(CB, t, a, b)
