"""Edições do Campeonato Paraense (1ª divisão, `bra-pa-1`): temporadas, anos e nomes oficiais.

1908 a 2026, 114 edições (escopo aprovado pelo Guilherme em 02/12/2026; a conta da RSSSF e da Wikipédia). Ficam de fora
1906 (torneio não oficial, sem campeão), 1907, 1909, 1911, 1912, 1935 e 1946 (não disputados) e 2027 (começa em janeiro de
2027). Nenhum título dividido. Edições sem página da RSSSF e sem jogos no ogol entram só com campeão e vice (SEM_JOGOS).
Fontes da lista: RSSSF Brasil (tablesfq/pacamp.htm, com campeão e vice) e Wikipédia ("Campeonato Paraense de Futebol
Masculino").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-pa-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1908, 2027) if a not in (1909, 1911, 1912, 1935, 1946)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem página da RSSSF (404 no site) e sem jogos no ogol (que só tem jogos dos anos 2000): entram só com campeão e
# vice (decisão do Guilherme, 25/11/2026)
# 1971: a página pa1971.htm da RSSSF traz o campeonato de 1970 ("TUNA LUSO are Pará 1970 champions"; BRPA1-001)
SEM_JOGOS = {str(a) for a in [1910, 1915, 1916, 1918, 1919, *range(1925, 1929), *range(1930, 1935), 1936, 1940, 1941,
                               *range(1943, 1946), *range(1948, 1952), 1954, 1955, *range(1957, 1968), 1971]}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Paraense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesfq/) de cada temporada."""
    return f"pa{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Paraense"
