"""Edições do Campeonato Maranhense (1ª divisão, `bra-ma-1`): temporadas, anos e nomes oficiais.

1918 a 2026, 105 edições (escopo aprovado pelo Guilherme em 16/12/2026; a conta da RSSSF Brasil, do Futebol Nacional e da
Wikipédia, que concordam). Ficam de fora 1929, 1936 e 1939 (não disputados), 1931 (suspenso, não concluído) e 2027 (ainda
não jogado). Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional entram só com campeão e vice
(SEM_JOGOS, 36); 1920, 1933, 1935 e 1967 vêm do Futebol Nacional (FUTEBOL_NACIONAL, D-60). Fontes da lista: RSSSF Brasil
(tablesfq/macamp.htm), Futebol Nacional (resumo do Campeonato Maranhense) e Wikipédia ("Campeonato Maranhense de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-ma-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1918, 2027) if a not in (1929, 1931, 1936, 1939)]
NAO_OFICIAIS: dict[str, str] = {}

_SEM_PAGINA = "a RSSSF Brasil não tem a página, o ogol não tem os jogos e o Futebol Nacional não os tem (ou só 1 ou 2)"
# edições sem página da RSSSF e sem jogos no ogol: só campeão e vice (escopo de 16/12/2026)
SEM_JOGOS = {str(a) for a in (1918, 1922, 1923, 1927, 1928, 1930, 1932, 1937, 1938, *range(1940, 1947),
                              *range(1949, 1962), 1963, 1965, 1966, *range(1968, 1972), 1976, 1926)}
# (1976: a lista de campeões da RSSSF liga ma1976.htm, mas a página não existe; 1926: a página só traz a tabela final;
# o Futebol Nacional não tem jogos em nenhum dos dois)
# edições cujos jogos vêm do Futebol Nacional (D-60), sem página da RSSSF: temporada -> motivo. Páginas em
# data/coleta/bra-ma-1/futebolnacional/ (coleta/comum/futebol_nacional.py)
FUTEBOL_NACIONAL: dict[str, str] = {
    "1920": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 17 jogos com placar",
    "1933": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 8 jogos (completude de 55%; com o ok do Guilherme)",
    "1934": "a página da RSSSF tem 1 dos 7 jogos do Futebol Nacional (D-60)",
    "1935": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 22 jogos com placar",
    "1947": "a página da RSSSF tem 26 dos 29 jogos do Futebol Nacional (D-60)",
    "1967": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 33 jogos com placar",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Maranhense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesfq/) de cada temporada."""
    return f"ma{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Maranhense"
