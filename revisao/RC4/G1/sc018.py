from comum import *
con = banco()
def pos(s, t, nomes):
    P = {r["clube"]: r["posicao"] for r in pacote(s, "classificacao_final.csv") if r["temporada"] == t}
    B = dict(con.execute("SELECT cl.nome, cf.posicao FROM classificacao_final cf JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) JOIN clube cl USING(clube_id) WHERE c.slug=? AND e.temporada=?", (s, t)).fetchall())
    e, _ = site_jogos(s, t); Sx = {r[0]: r[1] for r in e["tab"]}
    for n in nomes: print("  ", s, t, n, "pac", P.get(n), "banco", B.get(n), "site", Sx.get(n))
pos("bra-serie-c", "2008", ["Duque de Caxias", "Águia"])
pos("bra-serie-c", "2009", ["Rio Branco-AC", "Paysandu"])
pos("bra-serie-c", "2010", ["Brasil de Pelotas", "Alecrim"])
pos("bra-serie-c", "1988", ["ABC"])
pos("bra-serie-c", "2025", ["Guarani", "Caxias"])
pos("bra-serie-d", "2012", ["Comercial-PI"])
