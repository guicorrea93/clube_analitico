"""Edições do Campeonato Amazonense (1ª divisão, `bra-am-1`): temporadas, anos e nomes oficiais.

1914 a 2026, 110 edições (escopo aprovado pelo Guilherme em 02/12/2026; a conta da RSSSF Brasil e da Federação
Amazonense, pela Wikipédia). Ficam de fora 1924, 1925 e 1926 (não disputados; o torneio que o Rio Negro venceu em 1926 era
secundário e não conta como título) e 2027 (começa em janeiro de 2027). Edições sem página da RSSSF e sem jogos no ogol
entram só com campeão (lista da RSSSF) e vice (Wikipédia) (SEM_JOGOS). Fontes da lista: RSSSF Brasil (tablesae/amcamp.htm,
só o campeão) e Wikipédia ("Campeonato Amazonense de Futebol", campeão e vice de cada ano).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-am-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1914, 2027) if a not in (1924, 1925, 1926)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem jogos, só com campeão e vice (decisão do Guilherme, 25/11/2026): sem página da RSSSF (1916-1962, fora 1958)
# e sem jogos no ogol (que tem 1914 e de 1965 em diante)
SEM_JOGOS = {str(a) for a in [*range(1916, 1924), *range(1927, 1958), *range(1959, 1963)]}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Amazonense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesae/) de cada temporada."""
    return f"am{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Amazonense"
