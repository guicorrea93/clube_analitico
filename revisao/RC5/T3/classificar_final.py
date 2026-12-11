"""RC5/T3: classificação final de cada linha das varreduras (datas_repetidas_atual.txt e varredura_atual.txt):
(a) id aberto que cobre | (b) não é erro | (c) achado novo (T3-Nxx). Regras: ver revisao/RC5/T3/tela_T3.md.
Uso: python -I revisao/RC5/T3/classificar_final.py > revisao/RC5/T3/classificacao_linhas.txt"""
import re, sqlite3, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
# ---- (a) ids abertos que cobrem a linha (competição, temporada) ----
A = {}
def cob(slug, anos, id_):
    for t in anos.split(): A[(slug, t)] = id_
cob("bra-al-1", "1997 1999 2001 2003 2006 2013", "BRAL1-005")
cob("bra-ba-1", "1943 1949", "BRABA1-003")
cob("bra-ce-1", "1961 2018", "BRACE1-006")
cob("bra-go-1", "2018", "RC5-011")
cob("bra-mg-1", "1937 1959 1985", "BRAMG1-001"); cob("bra-mg-1", "1973 1982", "BRAMG1-001 + RC5-004")
cob("bra-mt-1", "2018", "RC5-018")
cob("bra-pa-1", "2004 2007 2012 2015", "BRPA1-002 + BRPA1-003"); cob("bra-pa-1", "2006", "BRPA1-002")
cob("bra-pr-1", "1962", "RC5-009 (Operário-PR) + T3-N01 (Comercial-PR)")
cob("bra-pr-1", "1961", "RC5-009 (Operário-PR) + T3-N03 (Guarani-PR) + T3-N01 (Ferroviário-PR)")
cob("bra-rj-1", "1913 1919 1993 2007", "BRARJ1-007"); cob("bra-rj-1", "2000", "BRARJ1-007 + RC5-002")
cob("bra-rs-1", "1977", "BRARS1-007"); cob("bra-rs-1", "1993 1995", "BRARS1-008")
cob("bra-sc-1", "1988", "RC5-010")
cob("bra-serie-a", "1963 1989 1994 1999", "TL-002")
cob("bra-serie-b", "1981 1989", "TL-003 + QA-012"); cob("bra-serie-b", "1991 1998", "RC-001 + SB-017")
A[("bra-serie-c", "1987 Branco")] = "RC4-011"
for t in "1906 1907 1912 1921 1943 1948 1949 1951 1955 1958 1959 1960 1961 1963 1964 1965 1969 1971 1978 1979 1981 1983".split():
    A[("bra-sp-1", t)] = "SP-021"
# ---- (b) não é erro ----
B = {("bra-sp-2", t): "A2-027 (corrigido 03/12: a própria RSSSF dá as duas datas; deixar e anotar)" for t in ("1985", "1986", "1988")}
# ---- (c) novos (o que sobra, por competição) ----
N = {("bra-rs-1", "1979"): "T3-N02", ("bra-pr-1", "1963"): "T3-N03 (Guarani-PR) + BRAPR1-004", ("bra-pr-1", "1964"): "T3-N03"}
q = """with x as (select p.partida_id, p.edicao_id, p.data, p.mandante_id cl from partida p where data is not null
               union all select p.partida_id, p.edicao_id, p.data, p.visitante_id from partida p where data is not null),
     d as (select edicao_id, data, cl from x group by 1,2,3 having count(*)>1)
select co.slug, e.temporada, x.data, x.cl, p.gols_mandante is null, coalesce(p.resultado_especial,'')
from x join d using(edicao_id, data, cl) join edicao e using(edicao_id) join competicao co using(competicao_id) join partida p on p.partida_id=x.partida_id
where co.slug like 'bra-%'"""
semplacar = defaultdict(lambda: defaultdict(list))
for slug, t, data, cl, nulo, esp in c.execute(q):
    semplacar[(slug, t)][(data, cl)].append(bool(nulo) or esp in ("awd", "n/p"))
cont = Counter()
for l in open("revisao/RC5/T3/datas_repetidas_atual.txt", encoding="utf-8", errors="replace"):
    p = l.rstrip("\n").split("\t"); k = (p[0], p[1])
    so_wo = all(any(v) for v in semplacar[k].values())
    if k in A: cl, txt = "a", A[k]
    elif k in B: cl, txt = "b", B[k]
    elif k in N: cl, txt = "c", N[k]
    elif so_wo: cl, txt = "b", "só W.O. de desistência ou jogo não disputado (n/p) na data marcada; nenhum par de jogos jogados"
    else: cl, txt = "c", "T3-N01"
    cont[cl] += 1
    print("datas_repetidas", *p, f"({cl})", txt, sep="\t")
V = [  # varredura.py: (regex da linha, classe, texto)
    (r"'Grupo Grupo'", "c", "T3-N07: no ar 'GRUPO GRUPO A' (Série B 1971 e 2000, aba Jogos, Primeira fase): a regex do painel tem um caractere backspace (0x08) no lugar de 'barra b' (TL-001 não pegou)"),
    (r"bra-serie-a\t1961\tfase fora", "b", "Taça Brasil 1961: Zona Norte e Zona Sul jogadas ao mesmo tempo"),
    (r"bra-serie-a\t1987\t", "b", "Módulo Amarelo entrou (SA-031/D-12): fases dos dois módulos em paralelo; semifinalistas da Copa União em 5º-6º porque Sport e Guarani (Final CBF) ficam em 1º-2º, como a decisão"),
    (r"bra-serie-a\t(1963|1989|1994|1999)\tclube 2", "a", "TL-002"),
    (r"bra-serie-b\t(1981|1989)\tclube 2", "a", "TL-003 + QA-012"),
    (r"bra-serie-b\t(1991|1998)\tclube 2", "a", "RC-001 + SB-017"),
    (r"bra-serie-b\t2001\tfase fora", "b", "Repescagem do rebaixamento (ordem 2) antes das Quartas: ordem por nível de fase, a classificação está certa (SB-003 corrigido); ver tela"),
    (r"bra-serie-b\t2026\tfase em ingl", "b", "'Playoff de acesso' é o nome usado em português pela CBF para o mata-mata de acesso da Série B 2026"),
    (r"bra-serie-c\t1987 Branco", "a", "RC4-011"),
    (r"bra-serie-c\t1988\tclube 2", "c", "T3-N01"),
    (r"bra-serie-d\t2026\tfase fora", "b", "Repescagem (perdedores das quartas) e Semifinal jogadas nas mesmas semanas"),
]
for l in open("revisao/RC5/T3/varredura_atual.txt", encoding="utf-8", errors="replace"):
    l = l.rstrip("\n")
    for rx, cl, txt in V:
        if re.search(rx, l): break
    else: cl, txt = "?", "sem regra"
    cont["v" + cl] += 1
    print("varredura", l, f"({cl})", txt, sep="\t")
print(cont, file=sys.stderr)
