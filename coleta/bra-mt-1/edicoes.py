"""Edições do Campeonato Mato-Grossense (1ª divisão, `bra-mt-1`): temporadas, anos e nomes oficiais.

1936 a 2026, 88 edições (escopo aprovado pelo Guilherme em 02/12/2026; a conta da RSSSF Brasil, que segue o livro
"História do Campeonato Matogrossense 1936-2018"). De 1936 a 1978 o estado ainda não estava dividido: os clubes de Campo
Grande (Operário, Comercial) jogam aqui; o Sul-Mato-Grossense (`bra-ms-1`) começa em 1979. Ficam de fora 1929 (não
oficial), 1939, 1940 e 1946 (não disputados pela RSSSF Brasil; a Wikipédia dá o Atlético campeão de 1946) e 2027 (começa
em janeiro de 2027). 1944 entra com os jogos e sem campeão (o jogo decisivo foi abandonado e ninguém foi proclamado
campeão). Edições sem página da RSSSF (ou com uns poucos jogos soltos) e sem jogos no ogol entram só com campeão e vice
(SEM_JOGOS). Fontes da lista: RSSSF Brasil (tablesfq/mtcamp.htm, só o campeão) e Wikipédia ("Campeonato Mato-Grossense de
Futebol", campeão e vice de 1943 em diante).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-mt-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1936, 2027) if a not in (1939, 1940, 1946)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem jogos, só com campeão e vice (decisão do Guilherme, 25/11/2026): sem página da RSSSF (404 no site; o ogol só
# tem jogos de 2003 em diante) e as páginas que só trazem a tabela, a final ou uns poucos jogos soltos (dariam uma tabela
# errada): 1954 (5 jogos de 20), 1958 (só a tabela), 1959 (só o campeão), 1963 (só a final), 1968 (11 jogos de 30), 1969
# (só o campeão), 1973 (1 jogo), 1975 ("Others results unknown": 20 jogos, quase só os do União), 1989 (11 jogos)
# e 1992 (6 jogos, só os do União)
SEM_JOGOS = {str(a) for a in [1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968,
                               1969, 1970, 1971, 1972, 1973, 1975, 1981, 1982, 1989, 1992, 1993]}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Mato-Grossense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesfq/) de cada temporada."""
    return f"mt{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Mato-Grossense"
