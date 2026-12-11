"""RC5 etapa 3, T1: os 112 altos "corrigido ... falta recarga", um a um, no banco e no painel: o valor da SUGESTÃO está lá?
python revisao/RC5/T1/altos.py  -> revisao/RC5/T1/altos_saida.txt"""
import sys
from collections import defaultdict
from q import E, C, R, J, fases, art, clube, clubes_como, P, PT, Ppos, T, chave, db, temporadas

RES = defaultdict(list)


def ck(i, desc, atual, esperado):
    ok = atual == esperado
    RES[i].append((ok, f"{desc}: {atual!r}" + ("" if ok else f" (esperado {esperado!r})")))


def pod(i, slug, t, camp=None, vice=None, ter=None, so_vice=False):
    """campeão e vice no banco e no painel; 3º no painel"""
    e = E(slug, t)
    p = P(slug, t)
    if not so_vice:
        ck(i, f"{t} campeão banco", e["campeao"], camp)
        ck(i, f"{t} campeão painel", p[0].get("campeao") if p else "fora", camp)
    ck(i, f"{t} vice banco", e["vice"], vice)
    ck(i, f"{t} vice painel", p[0].get("vice") if p else "fora", vice)
    if ter is not None:
        ck(i, f"{t} 3º painel", p[0].get("terceiro") if p else "fora", ter)


def pos(i, slug, t, clube_, n, pts=None, j=None):
    r = R(slug, t, clube_)
    ck(i, f"{t} {clube_} posição banco", r[0] if r else None, n)
    ck(i, f"{t} {clube_} posição painel", Ppos(slug, t, r[1] if r else clube_), n)
    if pts is not None:
        ck(i, f"{t} {clube_} pontos banco", r[8] if r else None, pts)
    if j is not None:
        ck(i, f"{t} {clube_} J banco", r[2] if r else None, j)


def sit(i, slug, t, clube_, s):
    r = R(slug, t, clube_)
    ck(i, f"{t} {clube_} situação", r[10] if r else "sem linha", s)


def nj(i, slug, t, n):
    e = E(slug, t)
    ck(i, f"{t} jogos banco", e["jogos"], n)
    p = P(slug, t)
    ck(i, f"{t} jogos painel (j+sem placar)", (p[1]["j"] + len(p[1].get("sp", []))) if p else "fora", n)


def ordem(i, slug, t, clubes_, desde=1):
    rs = C(slug, t)
    got = [r[1] for r in rs if r[0] is not None and desde <= r[0] < desde + len(clubes_)]
    ck(i, f"{t} ordem {desde}º-{desde + len(clubes_) - 1}º banco", [chave(x) for x in got], [chave(x) for x in clubes_])
    tab = PT(slug, t) or []
    gotp = [r[0] for r in tab if r[1] is not None and desde <= r[1] < desde + len(clubes_)]
    ck(i, f"{t} ordem painel", [chave(x) for x in gotp], [chave(x) for x in clubes_])


def N(slug, t, c):
    r = R(slug, t, c)
    return r[1] if r else f"?{c}"


def rebaixados(slug, t):
    return sorted(r[1] for r in C(slug, t) if r[10] == "rebaixado")


S = "arg-1"
ck_ = None
# AR-005
pod("AR-005", S, "2008/09 Apertura", "Boca Juniors", "Tigre")
pos("AR-005", S, "2008/09 Apertura", "San Lorenzo", 3)
for c, n in (("Arsenal", 6), ("Estudiantes", 7), ("Argentinos", 11), ("Godoy Cruz", 12), ("Banfield", 13)):
    pos("AR-005", S, "2008/09 Apertura", c, n)
# AR-010
t = "1912 Asoc"
ck("AR-010", "1912 Asociación clubes na tabela", len(C(S, t)), 6)
for c, p_ in (("Quilmes", 15), ("San Isidro", 11), ("Racing", 10), ("Estudiantes", 8), ("Belgrano", 7), ("River", 7)):
    r = R(S, t, c)
    ck("AR-010", f"1912 {c} pontos", r[8] if r else None, p_)
ck("AR-010", "1912 jogos (31 linhas, 2 n/p)", E(S, t)["jogos"], 31)
ck("AR-010", "1912 jogos de clubes que foram para a FAF", len([j for j in J(S, t) if any(x in chave(j[2] + " " + j[3]) for x in ("alumni", "gimnasia y esgrima", "porteno", "estudiantes de la plata"))]), 0)
pod("AR-010", S, t, E(S, t)["campeao"], "San Isidro", so_vice=True)
# AR-012
pod("AR-012", S, "1895", E(S, "1895")["campeao"], "Lomas Academicals", so_vice=True)
pos("AR-012", S, "1895", "Lomas Academicals", 2, 13, 10)
pos("AR-012", S, "1895", "Flores", 3, 12)
# AR-013
nj("AR-013", S, "1896", 20)
for c, p_ in (("Lomas Academicals", 12), ("Flores", 10), ("Lomas Athletic", 9), ("Belgrano", 8)):
    r = R(S, "1896", c)
    ck("AR-013", f"1896 {c} pontos", r[8] if r else None, p_)
ck("AR-013", "1896 Belgrano x Lomas Athletic (os de 17/08 saíram; ficam 10/05 3-0 e 13/07 2-2)", [(j[1], j[4], j[5]) for j in J(S, "1896", "Belgrano", "Lomas Athletic")], [("1896-05-10", 3, 0), ("1896-07-13", 2, 2)])

S = "bra-sp-2"
# A2-009
for t, c in (("1950", "XV de Jaú"), ("1979", "Catanduvense"), ("2001", "Francana"), ("2002", "Atlético Sorocaba")):
    r = R(S, t, c)
    ck("A2-009", f"{t} {c} situação (sem acesso)", (r[10] if r else "sem linha") != "acesso", True)
    p = P(S, t)
    ck("A2-009", f"{t} {c} fora do 'ac' do painel", c not in (p[1].get("ac") or []), True)

S = "col-1"
# CO-001: vices = colchamp; 1989 sem campeão e sem vice
e = E(S, "1989")
ck("CO-001", "1989 campeão/vice banco", (e["campeao"], e["vice"]), (None, None))
p = P(S, "1989")
ck("CO-001", "1989 painel sem campeão/vice", (p[0].get("campeao"), p[0].get("vice"), p[1].get("sc")), (None, None, 1))
import csv
lista = {}
try:
    for ln in open("revisao/CO/lista_vices.txt", encoding="utf-8"):
        pass
except FileNotFoundError:
    pass
# CO-002
pos("CO-002", S, "2002 Apertura", "Santa Fe", 3)
pos("CO-002", S, "2002 Apertura", "Unión Magdalena", 4)
pos("CO-002", S, "2019 Apertura", "Tolima", 3)
pos("CO-002", S, "2019 Apertura", "Millonarios", 4)
# CO-006
ck("CO-006", "1976 hexagonal jogos", len(J(S, "1976", fase="hexagonal")), 30)
ck("CO-006", "1986 clubes na classificação", E(S, "1986")["n_tab"], 14)
nj("CO-006", S, "1988", 222)
nj("CO-006", S, "1989", 242)
ck("CO-006", "1989 clubes", E(S, "1989")["n_tab"], 15)
# CO-007
n = sum(len(rebaixados(S, t)) for t in temporadas(S) if int(t[:4]) >= 1992)
ck("CO-007", "rebaixados 1992-2025 no banco", n, 46)
t21 = [t for t in temporadas(S) if t.startswith("2021") and "Final" in t][0]
ck("CO-007", f"{t21} rebaixados", rebaixados(S, t21), ["Atlético Huila", "Deportes Quindío"])
t96 = [t for t in temporadas(S) if t.startswith("1996")][0]
r = R(S, t96, "Pereira")
ck("CO-007", f"{t96} Pereira situação/obs", (r[10], "D-18" in r[11]) if r else None, ("rebaixado", True))

S = "par-1"
# PY-003
for t in ("1919", "1925", "1944"):
    ck("PY-003", f"{t} clubes na tabela / num_clubes", (E(S, t)["n_tab"], E(S, t)["num_clubes"]), (10, 10))
# PY-004
ck("PY-004", "1989 clubes", E(S, "1989")["n_tab"], 12)
pos("PY-004", S, "1989", "Olimpia", 1, 50, 33)
r = R(S, "1989", "Guaraní")
ck("PY-004", "1989 Guaraní pontos", r[8] if r else None, 44)
for t in ("1987", "1988", "1990", "1991", "1992", "1993", "1995"):
    ck("PY-004", f"{t} só campeão e vice", E(S, t)["n_tab"], 2)

S = "ecu-1"
# EC-001
pos("EC-001", S, "1988", "LDU de Quito", 3)
pos("EC-001", S, "1988", "Barcelona", 4)
pos("EC-001", S, "2025", "Macará", 7)
r = R(S, "2025", "El Nacional")
ck("EC-001", "2025 El Nacional ajuste", r[9] if r else None, -9)
# EC-003
fs = {t: [f[1] for f in fases(S, t)] for t in ("2009", "2010", "2011", "2012")}
for t in ("2009", "2010", "2011"):
    ck("EC-003", f"{t} fase 'Disputa do 3º lugar'", any("Disputa do 3" in x for x in fs[t]), True)
ck("EC-003", "2012 fase 'Disputa do 4º lugar'", any("Disputa do 4" in x for x in fs["2012"]), True)
pos("EC-003", S, "2010", "Deportivo Quito", 3)
pos("EC-003", S, "2011", "El Nacional", 3)
pos("EC-003", S, "2012", "LDU de Quito", 3)
pos("EC-003", S, "2012", "LDU de Loja", 4)
ck("EC-003", "2012 datas da disputa do 4º", sorted(j[1] for j in J(S, "2012", fase="Disputa do 4")), ["2012-12-08", "2012-12-15"])

S = "chi-1"
# CH-005
r = R(S, "1969", "Universidad de Chile")
ck("CH-005", "1969 U. de Chile pts/ajuste", (r[8], r[9]) if r else None, (57, 5))
r = R(S, "1969", "Rangers")
ck("CH-005", "1969 Rangers pts/ajuste", (r[8], r[9]) if r else None, (53, 5))
pod("CH-005", S, "1982", "Cobreloa", "Colo Colo")
r = R(S, "1982", "Colo")
ck("CH-005", "1982 Colo Colo pts/ajuste", (r[0], r[8], r[9]) if r else None, (2, 41, 2))
ck("CH-005", "1970 algum ajuste de bônus", any((x[9] or 0) > 0 for x in C(S, "1970")), True)
# CH-009
ck("CH-009", "1997 Apertura fase 'Desempate do título'", any("Desempate do t" in f[1] for f in fases(S, "1997 Apertura")), True)
ck("CH-009", "1997 Ap datas do desempate", sorted(j[1] for j in J(S, "1997 Apertura", fase="Desempate do t")), ["1997-07-08", "1997-07-10"])
ordem("CH-009", S, "1997 Apertura", ["Universidad Católica", N(S, "1997 Apertura", "Colo"), "Universidad de Chile", N(S, "1997 Apertura", "Temuco")])
r = R(S, "1997 Apertura", "Colo")
ck("CH-009", "1997 Ap Colo Colo J (soma D-02)", r[2], 17)
# CH-010
n = sum(len(rebaixados(S, t)) for t in temporadas(S))
ck("CH-010", "marcas 'rebaixado' no chi-1", n, 105)
t20 = [t for t in temporadas(S) if t.startswith("2020")][-1]
ck("CH-010", f"{t20} U. de Concepción rebaixado", "Universidad de Concepción" in rebaixados(S, t20), True)
ck("CH-010", "1982 Rangers sem rebaixado", "Rangers" in rebaixados(S, "1982"), False)

S = "ita-1"
# RC4-004
for t, v in (("1901", "Genoa"), ("1902", "Milan"), ("1921/22 (CCI)", "Fortitudo"), ("1923/24", "Savoia")):
    tt = T(S, t) if t != "1921/22 (CCI)" else [x for x in temporadas(S) if x.startswith("1921/22") and "CCI" in x.upper() or x.startswith("1921/22") and "C.C.I" in x][0] if [x for x in temporadas(S) if x.startswith("1921/22") and "CCI" in x.upper()] else T(S, "1921/22")
    e = E(S, tt)
    p = P(S, tt)
    ck("RC4-004", f"{tt} vice banco", chave(v) in chave(e["vice"] or ""), True)
    ck("RC4-004", f"{tt} vice painel", chave(v) in chave((p[0].get("vice") if p else "") or ""), True)

S = "bra-sc-1"
# BRASC1-001
for t, v in (("1967", "Marcílio Dias"), ("1969", "América-SC"), ("2004", "Hermann Aichinger")):
    pod("BRASC1-001", S, t, E(S, t)["campeao"], v, so_vice=True)
    pos("BRASC1-001", S, t, v, 2)
pos("BRASC1-001", S, "2004", "Chapecoense", 3)
# BRASC1-002
pod("BRASC1-002", S, "1960", E(S, "1960")["campeao"], "Marcílio Dias", so_vice=True)
sit("BRASC1-002", S, "1960", "Marcílio Dias", "vice")
# BRASC1-003
pod("BRASC1-003", S, "1973", E(S, "1973")["campeao"], "Juventus de Rio do Sul", so_vice=True)
pos("BRASC1-003", S, "1973", "Juventus de Rio do Sul", 2, 36)

S = "bra-go-1"
# BRAGO1-001
pod("BRAGO1-001", S, "1990", E(S, "1990")["campeao"], "Mineiros", so_vice=True)
ck("BRAGO1-001", "1990 rebaixados", rebaixados(S, "1990"), ["Itumbiara", "Rio Verde-GO"])
nj("BRAGO1-001", S, "1990", 158)
ck("BRAGO1-001", "1990 'Torneio de rebaixamento' jogos", len(J(S, "1990", fase="Torneio de rebaixamento")), 30)
# BRAGO1-002
ck("BRAGO1-002", "2000 rebaixados", rebaixados(S, "2000"), sorted(["Minaçu", "Atlético-GO", "Goiatuba EC", "Aparecida-GO", "Itumbiara", "Vila Nova-GO"]))
pod("BRAGO1-002", S, "2000", E(S, "2000")["campeao"], "Anapolina", so_vice=True)
# BRAGO1-003
pod("BRAGO1-003", S, "1958", E(S, "1958")["campeao"], "Atlético-GO", so_vice=True)

S = "bra-ce-1"
# BRACE1-002
ck("BRACE1-002", "2016 rebaixados", rebaixados(S, "2016"), ["Icasa", "Quixadá"])
ck("BRACE1-002", "2024 rebaixados", rebaixados(S, "2024"), sorted(["Caucaia", "Atlético Cearense"]))

S = "bra-ba-1"
# BRABA1-001
pod("BRABA1-001", S, "1991", E(S, "1991")["campeao"], "Fluminense-BA", so_vice=True)
nj("BRABA1-001", S, "1991", 117)

S = "bra-pe-1"
ck("BRAPE1-003", "2008 rebaixados", rebaixados(S, "2008"), sorted(["Centro Limoeirense", "Vera Cruz-PE"]))
ck("BRAPE1-003", "2021 rebaixados", rebaixados(S, "2021"), sorted(["Central", "Vitória das Tabocas"]))

S = "bra-rs-1"
# CL4-009 e BRARS1-001
pod("CL4-009", S, "1933", "São Paulo-RS", E(S, "1933")["vice"])
ck("CL4-009", "cadastros com 'são paulo' no RS", [(x[1], x[3], x[4]) for x in clubes_como("S%o Paulo%") if x[2] == "BRA" and x[3] == "RS"], [("São Paulo-RS", "RS", "Rio Grande")])
anos = sorted({t for t in temporadas(S) if R(S, t, "São Paulo-RS")})
ck("CL4-009", "edições do São Paulo-RS 1927-1975", len([a for a in anos if int(a[:4]) <= 1975]), 12)
ck("BRARS1-001", "nome quebrado 'SÃO PAULO' como clube", clubes_como("SÃO PAULO%"), [])
pod("BRARS1-001", S, "1933", "São Paulo-RS", E(S, "1933")["vice"])
# BRARS1-002
for t, v in (("1921", "Riograndense"), ("1986", "Internacional"), ("1993", "Internacional"), ("2013", "Lajeadense")):
    e = E(S, t)
    p = P(S, t)
    ck("BRARS1-002", f"{t} vice banco", chave(v) in chave(e["vice"] or ""), True)
    ck("BRARS1-002", f"{t} vice painel", chave(v) in chave(p[0].get("vice") or ""), True)
# BRARS1-003
nj("BRARS1-003", S, "1986", 194)
nj("BRARS1-003", S, "1987", 237)
ck("BRARS1-003", "1986/1987 clubes", (E(S, "1986")["n_tab"], E(S, "1987")["n_tab"]), (14, 14))
# BRARS1-012
e = E(S, "1918")
p = P(S, "1918")
ck("BRARS1-012", "1918 oficial=0 banco", e["oficial"], 0)
ck("BRARS1-012", "1918 painel nof e sem campeão", (p[0].get("nof"), p[0].get("campeao")), (1, None))

S = "bra-pr-1"
for t in ("1923", "1940"):
    pod("BRAPR1-001", S, t, E(S, t)["campeao"], "Operário-PR", so_vice=True)
for t, n in (("1963", 391), ("1920", 33), ("1968", 184)):
    nj("BRAPR1-003", S, t, n)
    js = J(S, t)
    from collections import Counter
    dup = [k for k, v in Counter((j[1], frozenset((j[2], j[3]))) for j in js if j[1]).items() if v > 1]
    ck("BRAPR1-003", f"{t} pares mesmo dia/mesmos clubes", len(dup), 0)
ck("BRAPR1-008", "2014 jogos Prudentópolis x Rio Branco fora da 1ª fase (final do Interior)", [j[0] for j in J(S, "2014", "Prudentópolis", "Rio Branco") if j[0] != "Primeira fase"], [])
pos("BRAPR1-008", S, "2014", "Athletico-PR", 3)
pos("BRAPR1-008", S, "2014", "Coritiba", 4)

S = "bra-al-1"
nj("BRAL1-001", S, "1984", 33)
pod("BRAL1-001", S, "1984", "CSA", "CRB")
ck("BRAL1-001", "1984 observação 'jogos incompletos' (banco) e nota do painel", (E(S, "1984")["obs"].startswith("jogos incompletos"), P(S, "1984")[1].get("nota")), (True, "Jogos incompletos: só o 1º turno."))
nj("BRAL1-002", S, "2009", 102)
ck("BRAL1-002", "2009 jogos com data em 2008", len([j for j in J(S, "2009") if (j[1] or "").startswith("2008")]), 0)

S = "bra-pa-1"
nj("BRPA1-001", S, "1971", 0)
pod("BRPA1-001", S, "1971", "Paysandu", "Remo")
ck("BRPA1-001", "1971 nota da RSSSF (1970) no banco", "1970" in E(S, "1971")["obs"], True)
ck("BRPA1-001", "1971 nota no painel (vazia: o painel tira da nota os trechos que citam fonte, FONTE_NA_NOTA)", P(S, "1971")[1].get("nota"), "")
ck("BRPA1-001", "1971 artilheiro", [(a[0], a[2]) for a in art(S, "1971")][:1], [("Bené", 20)])
pod("BRPA1-004", S, "1908", E(S, "1908")["campeao"], "Sport Club do Pará", so_vice=True)
pos("BRPA1-004", S, "1908", "Sport Club do Pará", 2)
pos("BRPA1-004", S, "1908", "Pará Club", 3)
pod("BRPA1-004", S, "1924", E(S, "1924")["campeao"], "Paysandu", so_vice=True)
pos("BRPA1-004", S, "1924", "Paysandu", 2)
pos("BRPA1-004", S, "1924", "União Sportiva", 3)
pod("BRPA1-004", S, "1971", "Paysandu", "Remo")

S = "bra-mt-1"
for t, v in (("1943", "Mixto"), ("1947", "Americano-MT"), ("1950", "Mixto"), ("1951", "Dom Bosco-MT"), ("1953", "Mato Grosso EC")):
    pod("BRMT1-001", S, t, E(S, t)["campeao"], v, so_vice=True)
    pos("BRMT1-001", S, t, v, 2)
ck("BRMT1-002", "1978 jogos com data", len([j for j in J(S, "1978") if j[1]]), 102)
ck("BRMT1-002", "1984/1991 jogos sem data", (E(S, "1984")["sem_data"], E(S, "1991")["sem_data"]), (0, 0))
nj("BRMT1-003", S, "2011", 74)
nj("BRMT1-003", S, "2004", 142)
ck("BRMT1-003", "2004 CEOV 2x1 Cuiabá de 13/06", [j for j in J(S, "2004", "CEOV", "Cuiabá") if j[1] == "2004-06-13" and (j[4], j[5]) == (2, 1)], [])
ck("BRMT1-003", "2011 Barra 1x3 Cuiabá", len([j for j in J(S, "2011", "Barra", "Cuiabá") if (j[4], j[5]) == (1, 3)]), 1)
ck("BRMT1-003", "2006 final datas", sorted(j[1] for j in J(S, "2006", "Operário", "Barra", fase="Final")), ["2006-05-24", "2006-05-28"])

S = "bra-am-1"
pod("BRAM1-001", S, "1996", E(S, "1996")["campeao"], "Cliper", so_vice=True)
pos("BRAM1-001", S, "1996", "Cliper", 2)
pos("BRAM1-001", S, "1996", "Rio Negro-AM", 3)

S = "chi-copa"
nj("CHICOPA-001", S, "1983", 210)
pod("CHICOPA-001", S, "1983", "Universidad Católica", "O'Higgins")
ck("CHICOPA-001", "1983 clubes", E(S, "1983")["n_tab"], 20)

S = "par-copa"
for t, a, b in (("2023", "Nacional", "Guaraní"), ("2024", "Sportivo Luqueño", "Guaraní")):
    pos("PARCOPA-001", S, t, a, 3)
    pos("PARCOPA-001", S, t, b, 4)

S = "ven-copa"
pod("VENCOPA-002", S, "1971", E(S, "1971")["campeao"], "Unión Deportiva Canarias" if clube("Unión Deportiva Canarias") else E(S, "1971")["vice"], so_vice=True)
ck("VENCOPA-002", "1971 vice é Canarias", "canarias" in chave(E(S, "1971")["vice"]), True)

S = "ncl-1"
js = {(j[2], j[3]): (j[4], j[5]) for j in J(S, "1998")}
ck("NCL1-001", "1998 jogos (5, 16 gols)", (E(S, "1998")["jogos"], E(S, "1998")["gols"]), (5, 16))
fin = J(S, "1998", fase="Final")
ck("NCL1-001", "1998 jogos", [(j[2], j[3], j[4], j[5]) for j in J(S, "1998")], [("AS Poum", "Wé-Luécilla", 0, 1), ("Wé-Luécilla", "AS Poum", 1, 3), ("JS Traput", "JS Baco", 4, 0), ("JS Baco", "JS Traput", 1, 0), ("AS Poum", "JS Traput", 4, 2)])
pos("NCL1-001", S, "1998", "Wé", 3)
pos("NCL1-001", S, "1998", "Baco", 4)

S = "bol-1"
pod("BOL1-005", S, "1968", E(S, "1968")["campeao"], "Litoral de Cochabamba", so_vice=True)
ck("BOL1-005", "1968 nota da FBF na linha do vice (classificacao_final.observacao; o painel não mostra observação de linha)", "FBF" in R(S, "1968", "Litoral de Cochabamba")[11], True)
r = R(S, "2024", E(S, "2024")["campeao"])
ck("BOL1-009", "2024 J do campeão (soma de todos os jogos, 38-45)", 38 <= (r[2] or 0) <= 45, True)
ck("BOL1-009", "1990/1991/1993 posições sem repetição", all(len({x[0] for x in C(S, t)}) == len(C(S, t)) for t in ("1990", "1991", "1993")), True)

S = "ven-1"
r = R(S, "1999/00", "Deportivo Táchira")
ck("VEN1-002", "1999/00 Táchira J", r[2] if r else None, 50)
r = R(S, "2025", "Carabobo")
ck("VEN1-002", "2025 Carabobo J", r[2] if r else None, 41)
pod("VEN1-005", S, "1966", E(S, "1966")["campeao"], "Deportivo Portugués", so_vice=True)
pos("VEN1-005", S, "1966", "Deportivo Galicia", 3)

S = "uae-1"
ck("UAE1-001", "1985/86 clubes / num_clubes", (E(S, "1985/86")["n_tab"], E(S, "1985/86")["num_clubes"]), (10, 10))
pos("UAE1-001", S, "1985/86", "Al-Nasr de Dubai", 1, 27)
pos("UAE1-001", S, "1985/86", "Al-Wasl", 2, 25)
pos("UAE1-001", S, "1985/86", "Al-Jazira", 10, 9)
pos("UAE1-002", S, "1982/83", "Al-Wasl", 1, 25)
pos("UAE1-002", S, "1982/83", "Sharjah", 2)
ck("UAE1-003", "1989/90 clubes", E(S, "1989/90")["n_tab"], 14)
pos("UAE1-003", S, "1989/90", "Al-Shabab de Dubai", 1, 40)
pos("UAE1-003", S, "1989/90", "Al-Wasl", 2)
pos("UAE1-003", S, "1989/90", "Sharjah", 3)

S = "arg-2"
for t, n in (("2024", 39), ("2025", 34)):
    ck("ARG2-002", f"{t} jogos do Talleres de Remedios de Escalada", len(J(S, t, "Talleres de Remedios de Escalada")), n)
    ck("ARG2-002", f"{t} jogos do Talleres (Córdoba)", len([j for j in J(S, t) if "Talleres" in (j[2], j[3])]), 0)
ck("ARG2-003", "cadastro Unión de Mar del Plata", [(x[1], x[4]) for x in clube("Unión de Mar del Plata")], [("Unión de Mar del Plata", "Mar del Plata")])
ck("ARG2-003", "2015 jogos do Unión de Mar del Plata", len(J(S, "2015", "Unión de Mar del Plata")), 42)
r = R(S, "2005/06", "Nueva Chicago")
ck("ARG2-007", "2005/06 Nueva Chicago J", r[2] if r else None, 42)
ordem("ARG2-007", S, "1970", ["Ferro Carril Oeste" if R(S, "1970", "Ferro Carril Oeste") else N(S, "1970", "Ferro")] + [N(S, "1970", c) for c in ("Almirante Brown", "Arsenal", "Estudiantes", "All Boys", "San Telmo", "Excursionistas", "Morón")])

S = "col-2"
ck("COL2-001", "edição '2025' inteira fora", "2025" in temporadas(S), False)
for t, c, v, n in (("2025-I", "Jaguares", "Patriotas", 154), ("2025-II", "Cúcuta", "Real Cundinamarca", 154)):
    tt = [x for x in temporadas(S) if x.replace(" ", "-").startswith(t) and (x.endswith(t[-2:]) or x.endswith(t[-3:]))]
    tt = [x for x in temporadas(S) if x.startswith("2025") and x.split("-")[-1].strip() == t.split("-")[-1]] or tt
    if not tt:
        ck("COL2-001", f"{t} existe", temporadas(S)[-3:], t)
        continue
    e = E(S, tt[0])
    ck("COL2-001", f"{tt[0]} campeão/vice", (chave(c) in chave(e["campeao"] or ""), chave(v) in chave(e["vice"] or "")), (True, True))
    nj("COL2-001", S, tt[0], n)

S = "ecu-2"
pos("ECU2-001", S, "2018", "Mushuc Runa", 1, 80)
r = R(S, "2018", "América")
ck("ECU2-001", "2018 América de Quito pts", r[8] if r else None, 74)
pos("ECU2-001", S, "2022", "El Nacional", 1, 63)
r = R(S, "2000", "LDU de Portoviejo") or R(S, "2000", "Portoviejo")
ck("ECU2-001", "2000 LDU Portoviejo J", r[2] if r else None, 29)
pod("ECU2-002", S, "2018", E(S, "2018")["campeao"], "América de Quito", so_vice=True)

S = "uru-2"
for t, v in (("2022", "La Luz"), ("2024", "Torque"), ("2025", "Central Español")):
    tt = T(S, t)
    pod("URU2-001", S, tt, E(S, tt)["campeao"], N(S, tt, v) if R(S, tt, v) else v, so_vice=True)
    pos("URU2-001", S, tt, v, 2)

S = "tur-1"
t = [x for x in temporadas(S) if x.startswith("1946")][0]
ck("TUR1-001", f"{t} clubes", E(S, t)["n_tab"], 6)
pos("TUR1-001", S, t, "Fenerbahçe", 1, 28)
pos("TUR1-001", S, t, "Beşiktaş", 2, 25)
ck("TUR1-001", f"{t} Vefa e Galatasaray fora", [r[1] for r in C(S, t) if r[1] in ("Vefa", "Galatasaray")], [])
ck("TUR1-002", "1962/63 rebaixados", sorted(c for c in rebaixados(S, "1962/63") if c in ("Vefa", "Karagümrük", "Yeşildirek", "Şekerspor")), sorted(["Vefa", "Karagümrük", "Yeşildirek", "Şekerspor"]))

S = "gre-1"
for t, v in (("2007/08", "Panathinaikos"), ("2008/09", "Panathinaikos"), ("2009/10", "PAOK"), ("2013/14", "Panathinaikos"), ("2015/16", "PAOK"), ("2016/17", "AEK Atenas")):
    pod("GRE1-001", S, t, E(S, t)["campeao"], v, so_vice=True)
js = J(S, "1932/33", "AEK", "Aris")
ck("GRE1-002", "1932/33 AEK 1-2 Aris", [(j[2], j[3], j[4], j[5]) for j in js], [("AEK Atenas", "Aris Salônica", 1, 2)])
js = J(S, "1932/33", "Olympiacos", "AEK")
ck("GRE1-002", "1932/33 Olympiacos x AEK com awd", [(j[2], j[4], j[5], j[6]) for j in js if j[6]], [("Olympiacos", 2, 0, "awd")])
pod("GRE1-002", S, "1932/33", E(S, "1932/33")["campeao"], "Aris Salônica", so_vice=True)
r = R(S, "2004/05", "Chalkidona")
ck("GRE1-003", "2004/05 Chalkidona situação/obs", (r[10], "Atromitos" in r[11]) if r else None, (None, True))

S = "cyp-1"
for t, c in (("1935/36", "EPA"), ("1993/94", "Pezoporikos"), ("1999/00", "APOP")):
    r = R(S, t, c)
    ck("CYP1-004", f"{t} {c} sem 'rebaixado' e com obs", (r[10], bool(r[11])) if r else "sem linha", (None, True))
ck("CYP1-004", "1954/55 só Aris rebaixado", [c for c in rebaixados(S, "1954/55")], [N(S, "1954/55", "Aris")] if R(S, "1954/55", "Aris") else ["Aris"])

S = "nor-1"
for t, cs in (("1980", ["Molde"]), ("1983", ["HamKam"]), ("1987", ["HamKam", "Start"]), ("1988", ["Djerv 1919"])):
    for c in cs:
        sit("NOR1-002", S, t, c, "rebaixado")
S = "sui-1"
n = sum(len(rebaixados(S, t)) for t in temporadas(S) if "1943/44" <= t[:7] <= "2001/02")
ck("SUI1-001", "rebaixados 1943/44-2001/02", n, 109)
for c in ("Lugano", "Sion", "Lausanne"):
    r = R(S, "2001/02", c)
    ck("SUI1-001", f"2001/02 {c} rebaixado com obs de licença", (r[10], "licen" in r[11]) if r else None, ("rebaixado", True))
S = "aut-1"
for t, cs in (("1984/85", ["Wiener Sport-Club", "Spittal", "First Vienna"]), ("1985/86", ["DSV Leoben"]), ("1990/91", ["Wiener Sport-Club"]), ("1991/92", ["DSV Leoben"]), ("1993/94", ["St. Pölten", "Wiener Sport-Club"])):
    for c in cs:
        sit("AUT1-001", S, t, c, "rebaixado")
for t in ("1985/86", "1991/92", "1992/93"):
    r = R(S, t, "Wacker Innsbruck") or R(S, t, "Innsbruck")
    ck("AUT1-002", f"{t} {r[1] if r else 'Innsbruck'} sem rebaixado", r[10] if r else "sem linha", None)
r = R(S, "2019/20", "Mattersburg")
ck("AUT1-002", "2019/20 Mattersburg rebaixado com obs", (r[10], bool(r[11])) if r else None, ("rebaixado", True))
for t in ("1960/61", "1961/62", "1962/63", "1963/64"):
    nj("CL4-023", S, t, 182)
    ck("CL4-023", f"{t} todos com 26 J", {r[2] for r in C(S, t)}, {26})
    ck("CL4-023", f"{t} jogo de um clube contra ele mesmo", len([j for j in J(S, t) if j[2] == j[3]]), 0)
for t, a, b in (("1960/61", 7, 9), ("1961/62", 2, 8), ("1962/63", 5, 11), ("1963/64", 3, 12)):
    pos("CL4-023", S, t, "LASK", a)
    pos("CL4-023", S, t, "SVS Linz", b)

S = "ned-1"
for t, c in (("1892/93", "Koninklijke HFC"), ("1896/97", "RAP Amsterdam")):
    e = E(S, t)
    ck("NED1-001", f"{t} campeão banco", e["campeao"], c)
    ck("NED1-001", f"{t} campeão painel", P(S, t)[0].get("campeao"), c)
for t in ("1888/89", "1889/90"):
    e = E(S, t)
    p = P(S, t)
    ck("NED1-001", f"{t} sem campeão (banco) e fora do painel (edição vazia: sem tabela, jogos ou observação)", (e["campeao"], e["n_tab"], e["jogos"], p), (None, 0, 0, None))

S = "sco-1"
sit("SCO1-004", S, "2011/12", "Rangers", None)
ck("SCO1-004", "2011/12 rebaixados", rebaixados(S, "2011/12"), ["Dunfermline"] if R(S, "2011/12", "Dunfermline") and N(S, "2011/12", "Dunfermline") == "Dunfermline" else [N(S, "2011/12", "Dunfermline")])
S = "bel-1"
sit("BEL1-001", S, "2001/02", "Lommel", None)
sit("BEL1-001", S, "2008/09", "Mouscron", None)
S = "pol-1"
ordem("POL1-001", S, "1952", [N(S, "1952", c) for c in ("Cracovia", "Wisła", "Lech Poznań", "Legia", "Lechia", "Wawel", "AKS", "Górnik Radlin", "Polonia Varsóvia", "ŁKS")], desde=3)

S = "hon-1"
for t, c in (("1982", "Independiente"), ("1989/90", "Curaçao"), ("1995/96", "Broncos")):
    tt = [x for x in temporadas(S) if x.startswith(t)][-1]
    sit("HON1-003", S, tt, c, "rebaixado")
for t, c in (("2024", "Vida"), ("2025", "Real Sociedad"), ("2026", "Victoria")):
    tt = [x for x in temporadas(S) if x.startswith(t) and "Clausura" in x]
    if tt:
        sit("HON1-003", S, tt[0], c, "rebaixado")
    else:
        ck("HON1-003", f"{t} Clausura existe", [x for x in temporadas(S) if x.startswith(t)], "Clausura")
t67 = [x for x in temporadas(S) if x.startswith("1967")][0]
ck("HON1-003", f"{t67} rebaixados", rebaixados(S, t67), ["San Pedro"] if R(S, t67, "San Pedro") and N(S, t67, "San Pedro") == "San Pedro" else [N(S, t67, "San Pedro")] if R(S, t67, "San Pedro") else ["San Pedro"])
ck("HON1-003", "1985 rebaixados", rebaixados(S, [x for x in temporadas(S) if x.startswith("1985")][0]), [R(S, [x for x in temporadas(S) if x.startswith("1985")][0], "Universidad")[1]])

S = "crc-1"
for t, c, j_, p_ in (("1999/00", "Alajuelense", 44, 102), ("2002/03", "Alajuelense", 44, 99), ("2001/02", "Alajuelense", 46, 95), ("2003/04", "Saprissa", 46, 108)):
    r = R(S, t, c)
    ck("CRC1-001", f"{t} {c} J/pts", (r[2], r[8]) if r else None, (j_, p_))
r = R(S, "2001/02", "Santos")
ck("CRC1-001", "2001/02 Santos 2º 77", (r[0], r[8]) if r else None, (2, 77))
r = R(S, "2003/04", "Herediano")
ck("CRC1-001", "2003/04 Herediano 2º 90", (r[0], r[8]) if r else None, (2, 90))
ck("CRC1-002", "2000/01 clubes", E(S, "2000/01")["n_tab"], 12)
pos("CRC1-002", S, "2000/01", "Pérez Zeledón", 7, None, 38)
pos("CRC1-002", S, "2000/01", "Limonense", 10, None, 38)
sit("CRC1-002", S, "2000/01", "Puntarenas", "rebaixado")
ck("CRC1-003", "1995/96 clubes / num_clubes", (E(S, "1995/96")["n_tab"], E(S, "1995/96")["num_clubes"]), (12, 12))
pod("CRC1-004", S, "1932", E(S, "1932")["campeao"], "Orión", so_vice=True)
ordem("CRC1-004", S, "1932", ["Herediano", "Orión", N(S, "1932", "Gimnástica"), "La Libertad"])

S = "gua-1"
for t, v in (("1957/58", "Municipal"), ("1969/70", "Aurora"), ("1975", "Comunicaciones"), ("1977", "Municipal"), ("1979/80", "Cobán Imperial"), ("1980", "Juventud Retalteca"),
             ("1981", "Xelajú"), ("1985/86", "Juventud Retalteca"), ("1989/90", "Suchitepéquez"), ("1990/91", "Municipal"), ("1992/93", "Comunicaciones"),
             ("1993/94", "Escuintla"), ("1994/95", "Aurora"), ("1998/99", "Municipal")):
    tt = T(S, t)
    e = E(S, tt)
    p = P(S, tt)
    ck("GUA1-002", f"{tt} vice banco/painel", (chave(v) in chave(e["vice"] or ""), chave(v) in chave(p[0].get("vice") or "")), (True, True))

S = "slv-1"
t = [x for x in temporadas(S) if x.startswith("2020") and "Clausura" in x][0]
e = E(S, t)
p = P(S, t)
ck("SLV1-001", f"{t} sem campeão/vice (banco)", (e["campeao"], e["vice"]), (None, None))
ck("SLV1-001", f"{t} painel sem pódio (sc)", (p[0].get("campeao"), p[0].get("vice"), p[1].get("sc")), (None, None, 1))
ck("SLV1-001", f"{t} classificação sem campeao/vice", [r[1] for r in C(S, t) if r[10] in ("campeao", "vice")], [])
pod("SLV1-002", S, "1987/88", E(S, "1987/88")["campeao"], "FAS", so_vice=True)

S = "sdn-1"
ck("SDN1-003", "competição com o aviso (D-44)", "D-44" in (db.execute("SELECT observacao FROM competicao WHERE slug='sdn-1'").fetchone()[0] or "") or "contagem" in (db.execute("SELECT observacao FROM competicao WHERE slug='sdn-1'").fetchone()[0] or ""), True)
S = "mli-1"
e = E(S, "1993/94")
ck("MLI1-003", "1993/94 campeão Stade Malien", e["campeao"], "Stade Malien")
ck("MLI1-003", "1993/94 painel campeão", P(S, "1993/94")[0].get("campeao"), "Stade Malien")
e = E(S, "1990/91")
ck("MLI1-003", "1990/91 sem campeão", e["campeao"], None)
ck("MLI1-003", "edições", len(temporadas(S)), 57)

S = "egy-1"
r = R(S, "1977/78", "Factory 36")
ck("EGY1-002", "1977/78 Factory 36", (r[0], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[10]) if r else None, (13, 26, 3, 9, 14, 12, 26, 15, "rebaixado"))
sit("EGY1-002", S, "1977/78", "Belbeis", "rebaixado")
pos("EGY1-002", S, "1977/78", "Belbeis", 14)
r = R(S, "1993/94", "El-Merreikh de Port Said")
ck("EGY1-003", "1993/94 El-Merreikh", (r[0], r[3], r[4], r[5], r[10]) if r else None, (13, 3, 14, 9, "rebaixado"))
pos("EGY1-003", S, "1993/94", "El-Mansoura", 14, 18)

S = "mar-1"
pod("MAR1-001", S, "1972/73", E(S, "1972/73")["campeao"], "MAS Fès", so_vice=True)
ordem("MAR1-001", S, "1972/73", ["MAS Fès", N(S, "1972/73", "Raja Casablanca"), N(S, "1972/73", "El Jadida"), N(S, "1972/73", "TAS"), N(S, "1972/73", "Settat"), "FUS Rabat"], desde=2)
pod("MAR1-002", S, "1973/74", E(S, "1973/74")["campeao"], N(S, "1973/74", "Raja Casablanca") if R(S, "1973/74", "Raja Casablanca") else "Raja Casablanca", so_vice=True)
ck("MAR1-002", "1973/74 clubes", E(S, "1973/74")["n_tab"], 16)

S = "alg-1"
pod("ALG1-001", S, "2019/20", E(S, "2019/20")["campeao"], "MC Alger", so_vice=True)
ordem("ALG1-001", S, "2019/20", [E(S, "2019/20")["campeao"], "MC Alger", "ES Sétif", "JS Kabylie"])
pod("ALG1-002", S, "1999/00", E(S, "1999/00")["campeao"], "MO Constantine", so_vice=True)
pos("ALG1-002", S, "1999/00", "MC Oran", 3)

S = "nga-1"
ck("NGA1-001", "1985 campeão", E(S, "1985")["campeao"], "New Nigerian Bank")
ck("NGA1-001", "1985 painel", (P(S, "1985") or [{}])[0].get("campeao"), "New Nigerian Bank")
r = R(S, "1995", "Shooting Stars")
ck("NGA1-001", "1995 Shooting Stars", (r[0], r[2], r[3], r[4], r[5], r[6], r[7], r[8]) if r else None, (1, 26, 14, 6, 6, 34, 19, 48))
ck("NGA1-001", "1995 clubes", E(S, "1995")["n_tab"], 16)
pod("NGA1-001", S, "1995", "Shooting Stars", "Gombe United")
ck("NGA1-001", "1998 campeão / clubes", (E(S, "1998")["campeao"], E(S, "1998")["n_tab"]), ("Shooting Stars", 18))

S = "gha-1"
pos("GHA1-001", S, "1969", "Asante Kotoko", 1, 30, 22)
pos("GHA1-001", S, "1969", "Susu Biribi", 2, 29)
pos("GHA1-001", S, "1969", "Tano Bofoakwa", 12, 11)
pod("GHA1-001", S, "1969", "Asante Kotoko", "Susu Biribi")
pos("GHA1-001", S, "1970", "Great Olympics", 1, 23)
pos("GHA1-001", S, "1970", "Hearts of Oak", 2, 22)

S = "usa-1"
pod("USA1-001", S, "1926/27", E(S, "1926/27")["campeao"], "Boston Wonder Workers", so_vice=True)
r = R(S, "1926/27", "Boston")
ck("USA1-001", "1926/27 Boston V-E-D pts ajuste", (r[3], r[4], r[5], r[8], r[9]) if r else None, (25, 7, 12, 57, 0))
pos("USA1-001", S, "1926/27", "Fall River", 3, 56)
for t, c, n in (("1921/22", "Harrison", 4), ("1922/23", "Harrison", 7), ("1925/26", "Bethlehem", 4), ("1925/26", "J&P Coats", 8), ("1926/27", "Newark", 10),
                ("1928/29", "Providence", 4), ("1929/30", "Providence", 4), ("1930", "J&P Coats", 9), ("1932/33", "New York Americans", 3)):
    pos("USA1-002", S, t, c, n)

S = "mex-1"
for t in ("1930/31", [x for x in temporadas(S) if x.startswith("2020") and "Clausura" in x][0]):
    e = E(S, t)
    p = P(S, t)
    ck("MEX1-001", f"{t} sem campeão/vice banco", (e["campeao"], e["vice"]), (None, None))
    ck("MEX1-001", f"{t} painel sem vice", (p[0].get("campeao"), p[0].get("vice")), (None, None))
    ck("MEX1-001", f"{t} classificação sem 'vice'", [r[1] for r in C(S, t) if r[10] in ("campeao", "vice")], [])

S = "can-1"
for t, n, v, e_, d, gp, gc, pts in (("1987", 4, 9, 3, 8, 37, 27, 21), ("1988", 1, 21, 6, 1, 84, 30, 48), ("1989", None, 18, 6, 2, 65, 33, 42), ("1990", None, 17, 6, 3, 69, 26, 40), ("1992", 2, 11, 3, 6, 42, 28, 36)):
    r = R(S, t, "Vancouver")
    ck("CAN1-001", f"{t} Vancouver", (r[3], r[4], r[5], r[6], r[7], r[8]) if r else None, (v, e_, d, gp, gc, pts))
    if n:
        ck("CAN1-001", f"{t} Vancouver posição banco/painel", ((r[0] if r else None), Ppos(S, t, r[1] if r else "Vancouver")), (n, n))
r = R(S, "2019", "Inter Toronto") or R(S, "2019", "York")
ck("CAN1-002", "2019 Inter Toronto", (r[0], r[3], r[4], r[5], r[6], r[7], r[8]) if r else None, (3, 9, 7, 12, 39, 37, 34))
r = R(S, "2020", "Inter Toronto") or R(S, "2020", "York")
ck("CAN1-002", "2020 Inter Toronto", (r[0], r[3], r[4], r[5], r[6], r[7], r[8]) if r else None, (5, 2, 4, 1, 8, 7, 10))

S = "jam-1"
r = R(S, "1998/99", "Olympic Gardens")
ck("JAM1-001", "1998/99 Olympic Gardens", (r[0], r[2], r[3], r[4], r[5], r[6], r[7], r[8]) if r else None, (7, 22, 8, 4, 10, 25, 33, 28))
ck("JAM1-001", "1998/99 clubes", E(S, "1998/99")["n_tab"], 12)
ordem("JAM1-003", S, "1997/98", [N(S, "1997/98", c) for c in ("Waterhouse", "Montego Bay", "Arnett", "Tivoli")])
ck("JAM1-003", "1997/98 Waterside fora", [r[1] for r in C(S, "1997/98") if "waterside" in chave(r[1])], [])
ck("JAM1-003", "1997/98 clubes", E(S, "1997/98")["n_tab"], 14)

S = "cuw-1"
n = [t for t in ("2009/10", "2010/11", "2013", "2014", "2015", "2016", "2017", "2018/19", "2025/26") if t in temporadas(S) and not R(S, t, "S.U.B.T.")]
ck("CUW1-001", "edições da lista sem o S.U.B.T. na classificação", n, [])
r = R(S, "2013", "S.U.B.T.")
ck("CUW1-001", "2013 S.U.B.T.", (r[0], r[2], r[3], r[4], r[5], r[6], r[7], r[8]) if r else None, (7, 18, 4, 8, 6, 15, 17, 20))
for t in ("2017", "2025/26"):
    r = R(S, t, "S.U.B.T.")
    ck("CUW1-001", f"{t} S.U.B.T. 10º rebaixado", (r[0], r[10]) if r else None, (10, "rebaixado"))
e = E(S, "2023/24")
p = P(S, "2023/24")
ck("CUW1-002", "2023/24 sem campeão/vice, 10 clubes, sem situação", (e["campeao"], e["vice"], e["n_tab"], [r[10] for r in C(S, "2023/24") if r[10]]), (None, None, 10, []))
ck("CUW1-002", "2023/24 painel sem pódio", (p[0].get("campeao"), p[0].get("vice"), p[1].get("sc")), (None, None, 1))

S = "hai-1"
t = [x for x in temporadas(S) if x.startswith("2025/26") and "Cl" in x]
ck("HAI1-003", "edição 2025/26 Clôture", t, ["2025/26 Clôture"])
if t:
    pod("HAI1-003", S, t[0], "Violette", "Baltimore")

S = "tri-1"
for t, n in (("1999", 3), ("2004", 2), ("2006", 2), ("2007", 3), ("2008", 2), ("2009", 4), ("2010/11", 4)):
    pos("TRI1-001", S, t, "W Connection", n)
for t in ("2004", "2006", "2008"):
    pod("TRI1-001", S, t, E(S, t)["campeao"], "W Connection", so_vice=True)
pod("TRI1-002", S, "2007", E(S, "2007")["campeao"], "Joe Public", so_vice=True)
for t, c, p_, n in (("2007", "Joe Public", 57, 2), ("2007", "W Connection", 55, 3), ("2007", "Caledonia", 55, 4), ("2006", "Joe Public", 65, None), ("2006", "W Connection", 65, None), ("2008", "San Juan", 74, None), ("2008", "W Connection", 72, None)):
    r = R(S, t, c)
    ck("TRI1-002", f"{t} {c} pts", r[8] if r else None, p_)
    if n:
        pos("TRI1-002", S, t, c, n)
ck("TRI1-002", "2006 Big Six com 32 J", sorted({r[2] for r in C(S, "2006") if r[0] <= 6}), [32])
pos("TRI1-003", S, "1999", "Defence Force", 1, 64, 28)
pos("TRI1-003", S, "1999", "Joe Public", 2, 55)
pod("TRI1-003", S, "1999", E(S, "1999")["campeao"], "Joe Public", so_vice=True)
pos("TRI1-003", S, "1999", "Point Fortin", 8)
r = R(S, "1908", "Casuals")
ck("TRI1-004", "1908 Casuals 2º 11j 17", (r[0], r[2], r[8]) if r else None, (2, 11, 17))
r = R(S, "1908", "Local Forces")
ck("TRI1-004", "1908 Local Forces 3º 10j 9, GC vazio, ajuste 0", (r[0], r[2], r[8], r[7], r[9]) if r else None, (3, 10, 9, None, 0))
pod("TRI1-004", S, "1908", E(S, "1908")["campeao"], "Casuals", so_vice=True)
for t, n, p_ in (("2023/24", 6, 27), ("2024/25", 9, 18), ("2025/26", 9, 19)):
    pos("TRI1-005", S, t, "1976 FC Phoenix", n, p_)
for t in ("1982", "1983"):
    e = E(S, t)
    ck("TRI1-008", f"{t} campeão / ASL na obs", (e["campeao"], "ASL" in e["obs"]), ("Defence Force", True))
    ck("TRI1-008", f"{t} vice", chave("Forest Reserve") in chave(e["vice"] or ""), True)

S = "sur-1"
e = E(S, "1966")
ck("SUR1-001", "1966 sem vice (banco e painel)", (e["vice"], P(S, "1966")[0].get("vice")), (None, None))
pos("SUR1-001", S, "1966", "Robinhood", 6)

S = "bra-rj-1"
for t, v in (("1915", "Fluminense"), ("1921", "América-RJ"), ("1922", "Flamengo"), ("1923", "Flamengo"), ("1955", "América-RJ"), ("1972", "Fluminense"), ("1974", "Vasco"),
             ("1975", "Botafogo"), ("1983", "Flamengo"), ("1998", "Flamengo"), ("2013", "Flamengo"), ("2017", "Fluminense"), ("2018", "Vasco"), ("2020", "Fluminense"), ("2025", "Fluminense")):
    pod("BRARJ1-001", S, t, E(S, t)["campeao"], v, so_vice=True)
    ck("BRARJ1-001", f"{t} {v} 2º com 'vice' (banco) e 2º no painel", ([(r[0], r[10]) for r in C(S, t) if r[1] == v], Ppos(S, t, v)), ([(2, "vice")], 2))
for t, a, b in (("1955", "América-RJ", "Vasco"), ("1972", "Fluminense", "Vasco"), ("1974", "Vasco", "América-RJ"), ("1975", "Botafogo", "Vasco"), ("1983", "Flamengo", "Bangu")):
    ordem("BRARJ1-003", S, t, [a, b], desde=2)

# saída
with open(__import__("os").path.join(__import__("os").path.dirname(__file__) or ".", "altos_saida.txt"), "w", encoding="utf-8") as f:
    for i in RES:
        falhas = [x for ok, x in RES[i] if not ok]
        f.write(f"{i}\t{'OK' if not falhas else 'FALHA'}\t{len(RES[i])} conferências\n")
        for ok, x in RES[i]:
            f.write(f"   {'ok ' if ok else 'XX '}{x}\n")
print(len(RES), "ids;", sum(1 for i in RES if all(ok for ok, _ in RES[i])), "OK")
for i in RES:
    for ok, x in RES[i]:
        if not ok:
            print(i, "XX", x)
