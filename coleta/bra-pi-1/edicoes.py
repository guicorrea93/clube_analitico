"""Edições do Campeonato Piauiense (1ª divisão, `bra-pi-1`): temporadas, anos e nomes oficiais.

1916 a 2026, 128 edições (escopo aprovado pelo Guilherme em 22/12/2026, com as recomendações): as 86 da Federação
(1941-2026, sem lacuna) e as 42 das ligas de cidade de 1916-1940, uma edição por liga (19 de Parnaíba e 23 de Teresina; a
regra do ano com dois campeões, como as duas ligas do Paulista de 1913-1926): a temporada leva a sigla da liga ("1918 LSP",
"1918 DPET"), as siglas da lista de campeões da RSSSF. As três fontes contam esses títulos como piauienses (a RSSSF na
contagem de títulos, o Futebol Nacional como "Campeonato Piauiense 1925 (LPET)", a Wikipédia na lista). Ficam de fora os
anos sem campeão conhecido em Parnaíba (1920, 1923, 1932, 1933, 1934 e 1936: o Paysandu de 1936 só a Wikipédia dá,
decisão do Guilherme), 1916-1917 em Teresina (não houve campeonato) e 2027 (ainda não jogado). Título dividido em 1975
(River e Tiradentes). Edições sem jogos em nenhuma fonte entram só com campeão e vice (SEM_JOGOS: as 42 das ligas, 27 da
Federação e 1982, só com 3 jogos, decisão do Guilherme). 1950 (sem página da RSSSF), 1978, 1980 e 2022 (a página tem menos
de 90% dos jogos dele) vêm do Futebol Nacional (FUTEBOL_NACIONAL, D-60); 2025 (sem página no site, 404), do ogol;
2026 pela página da RSSSF (baixada do site em 23/12/2026). Fontes da lista: RSSSF
Brasil (tablesfq/picamp.htm), Futebol Nacional (resumo do Campeonato Piauiense e as listas das ligas) e Wikipédia
("Campeonato Piauiense de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-pi-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# as ligas de cidade (1916-1940), com as siglas da lista de campeões da RSSSF (picamp.htm, notas [1] a [7]): sigla ->
# (nome da liga, cidade)
NOMES_LIGAS: dict[str, tuple[str, str]] = {
    "LSP": ("Liga Sportiva Parnahybana", "Parnaíba"),
    "LPET": ("Liga Piauiense de Esportes Terrestres", "Parnaíba"),
    "DPET": ("Directório Piauhyense de Esportes Terrestres", "Teresina"),
    "LST": ("Liga Sportiva Theresinense", "Teresina"),
    "LPSA": ("Liga Piauhyense de Sports Athléticos", "Teresina"),
    "LPST": ("Liga Piauhyense de Sports Terrestres", "Teresina"),
    "LTET": ("Liga Theresinense de Esportes Terrestres", "Teresina"),
}
# ano -> as ligas com campeão conhecido, a de Parnaíba primeiro. Parnaíba: LSP até 1922 (a lista não marca a de 1922; o
# Futebol Nacional dá a LSP) e LPET de 1924 a 1940; sem campeão conhecido em 1920, 1923, 1932-1934 e 1936. Teresina: DPET
# (1918; "DPST" no Futebol Nacional), LST (1919-1920), LPSA (1921-1923), LPST (1924-1939) e LTET (1940)
LIGAS: dict[int, tuple[str, ...]] = {
    1916: ("LSP",), 1917: ("LSP",), 1918: ("LSP", "DPET"), 1919: ("LSP", "LST"), 1920: ("LST",), 1921: ("LSP", "LPSA"),
    1922: ("LSP", "LPSA"), 1923: ("LPSA",),
    **{a: ("LPET", "LPST") for a in range(1924, 1932)},
    1932: ("LPST",), 1933: ("LPST",), 1934: ("LPST",), 1935: ("LPET", "LPST"), 1936: ("LPST",),
    1937: ("LPET", "LPST"), 1938: ("LPET", "LPST"), 1939: ("LPET", "LPST"), 1940: ("LPET", "LTET"),
}
LIGAS_TEMPORADAS = [f"{a} {lg}" for a, ls in LIGAS.items() for lg in ls]
TEMPORADAS = [*LIGAS_TEMPORADAS, *(str(a) for a in range(1941, 2027))]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem jogos: só campeão e vice (escopo de 22/12/2026): as 42 das ligas (1917 LSP tem 1 jogo no Futebol Nacional;
# 1918 LSP 6 e 1925 LPST 5 com placar: só pódio, decisão do Guilherme); da Federação, os anos sem página da RSSSF e com 0 a
# 2 jogos no Futebol Nacional (1959: a página só traz os participantes e o campeão) e 1982 (3 jogos no Futebol Nacional,
# completude de 55%: só pódio, decisão do Guilherme)
SEM_JOGOS = {*LIGAS_TEMPORADAS,
             *(str(a) for a in (*range(1941, 1950), *range(1951, 1955), *range(1956, 1960), *range(1966, 1970), 1972, 1979,
                                1982, 1985, 1992, 1993, 1994))}
FUTEBOL_NACIONAL: dict[str, str] = {
    "1950": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 13 jogos, só os do River (completude de 58,5%)",
    "1978": "a página da RSSSF tem 15 dos 25 jogos do Futebol Nacional (D-60)",
    "1980": "a página da RSSSF só traz o 1º turno (32 jogos); o Futebol Nacional tem 70 (D-60)",
    "2022": "a página da RSSSF (de 10/03/2022, no meio do campeonato) tem 39 dos 62 jogos do Futebol Nacional (D-60)",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (onde a leitura geral não acerta)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return f"Campeonato Piauiense ({liga_de(temporada)})" if liga_de(temporada) else "Campeonato Piauiense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesfq/) de cada temporada (as ligas de 1916-1940 não têm)."""
    return f"pi{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Piauiense"
