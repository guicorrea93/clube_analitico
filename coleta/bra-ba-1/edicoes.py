"""Edições do Campeonato Baiano (1ª divisão, `bra-ba-1`): temporadas, anos e nomes oficiais.

1905 a 2026, 122 edições (escopo aprovado pelo Guilherme em 27/11/2026; a conta da FBF, da RSSSF e da Wikipédia). Em 1915 e
1916 só entra o campeonato oficial (o da liga rival, a LSB, ninguém reconhece). Títulos divididos: 1938 (o cisma; Bahia e
Botafogo) e 1999 (Bahia e Vitória). Edições sem página da RSSSF e sem jogos no ogol entram só com campeão e vice
(SEM_JOGOS); as que o Futebol Nacional tem, e 1991, vêm de lá (FUTEBOL_NACIONAL, D-60). Fontes da lista: RSSSF Brasil (tablesae/bacamp.htm) e Wikipédia ("Campeonato Baiano de Futebol Masculino").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-ba-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1905, 2027)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem página da RSSSF e sem jogos no ogol: entram só com campeão e vice (decisão do Guilherme, 25/11/2026)
SEM_JOGOS = {"1938", "1971", "1974", "1982"}
# 1922-1935, 1970 e 1982: a lista da RSSSF Brasil tem o link, mas a página nunca foi criada (404 no site e nas cópias do
# Internet Archive, 27/11/2026); 1938: "ba1938c1"/"ba1938c2", também sem jogos ("o arquivo ainda não foi criado").
# Desde 09/12/2026 (D-60) as que o Futebol Nacional tem vêm de lá (FUTEBOL_NACIONAL); ficam só com o pódio 1971 e 1974
# (o Futebol Nacional não tem jogos), 1982 (só 6 jogos soltos de dois turnos) e 1938 (o Futebol Nacional tem os jogos de
# um dos dois campeonatos do cisma; o título dividido da D-07 continua sem jogos)
_SEM_PAGINA = "a RSSSF Brasil não tem a página e o ogol não tem os jogos"
# edições cujos jogos vêm do Futebol Nacional (D-60, decisão do Guilherme em 09/12/2026), no lugar da página da RSSSF:
# temporada -> motivo. Páginas em data/coleta/bra-ba-1/futebolnacional/ (coleta/comum/futebol_nacional.py)
FUTEBOL_NACIONAL: dict[str, str] = {
    **{str(a): _SEM_PAGINA for a in (*range(1922, 1936), 1961, 1962, 1963, 1969, 1970)},
    "1991": "a página da RSSSF tem só 1 jogo",
    # abaixo do critério de 90% da coleta (BRABA1-004, D-60): a RSSSF e o ogol juntos têm 7 dos 34 jogos (1954) e 99 dos
    # 140 (1996)
    "1954": "a página da RSSSF tem 7 dos 34 jogos (o Futebol Nacional tem todos)",
    "1996": "a RSSSF e o ogol têm 99 dos 140 jogos (o Futebol Nacional tem todos)",
    # RC5-016: 1987 e 1990 abaixo de 90% (1990 com a fase final de datas e placares trocados). 1917 fica: os 4 jogos a
    # mais do Futebol Nacional não têm placar, e os 26 com placar são os do pacote
    "1987": "a RSSSF e o ogol têm 139 dos 158 jogos, 47 sem data (o Futebol Nacional tem todos)",
    "1990": "a RSSSF e o ogol têm 59 dos 69 jogos, 15 sem data, e a fase final com datas e placares trocados",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Baiano"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesae/) de cada temporada."""
    return f"ba{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Baiano"
