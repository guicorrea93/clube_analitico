"""Edições do Campeonato Cearense (1ª divisão, `bra-ce-1`): temporadas, anos e nomes oficiais.

1915 a 2026, 112 edições (escopo aprovado pelo Guilherme em 25/11/2026; a conta da FCF e da Wikipédia). Ficam fora 1913
(campeão desconhecido) e 1914 (Rio Branco: a FCF não reconhece e a RSSSF duvida que tenha existido). 1915-1919 são os
torneios da Liga Metropolitana, reconhecidos pela FCF em 2008 (Ato nº 11/2008). Edições sem jogos em nenhuma fonte entram
só com campeão e vice (SEM_JOGOS). 1992: título dividido entre quatro clubes. Fontes da lista: RSSSF Brasil
(tablesae/cecamp.htm) e Wikipédia ("Campeonato Cearense de Futebol Masculino").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-ce-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1915, 2027)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem jogos em nenhuma fonte (a página da RSSSF só traz participantes e campeão, ou não existe; o ogol e a
# Wikipédia não têm os jogos): entram só com campeão e vice (decisão do Guilherme, 25/11/2026)
SEM_JOGOS = {"1916", "1917", "1918", "1919", "1924", "1925", "1926", "1927", "1929", "1930", "1931", "1932", "1934", "1935",
             "1936", "1937", "1938"}
# edições cujos jogos vêm do Futebol Nacional (D-60, decisão do Guilherme em 09/12/2026), no lugar da página da RSSSF:
# temporada -> motivo. Páginas em data/coleta/bra-ce-1/futebolnacional/ (coleta/comum/futebol_nacional.py). Critério: a
# RSSSF tem menos de 90% dos jogos do Futebol Nacional (onde tem quase todos, fica a RSSSF, que traz as tabelas)
FUTEBOL_NACIONAL: dict[str, str] = {
    "1974": "a página da RSSSF tem 94 dos 132 jogos do Futebol Nacional",
    "1995": "a página da RSSSF tem 133 dos 193 jogos do Futebol Nacional",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}
# temporada que começou no ano anterior: temporada -> ano de início (edicoes.csv). 1991: o Futebol Nacional dá o Cearense de
# 12/08/1990 a 15/12/1991, e 75 jogos do pacote são de 1990 (RC5-015)
ANO_INICIO: dict[str, int] = {"1991": 1990}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Torneio da Liga Metropolitana Cearense" if ano_de(temporada) <= 1919 else "Campeonato Cearense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesae/) de cada temporada."""
    return f"ce{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Cearense"
