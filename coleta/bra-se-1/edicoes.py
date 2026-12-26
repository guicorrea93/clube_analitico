"""Edições do Campeonato Sergipano (1ª divisão, `bra-se-1`): temporadas, anos e nomes oficiais.

1918 a 2026, 103 edições (escopo aprovado pelo Guilherme em 22/12/2026; a conta da RSSSF Brasil, do Futebol Nacional e da
Wikipédia, que concordam). Ficam de fora 1919, 1925, 1926, 1930, 1931 e 1938 (não disputados) e 2027 (ainda não jogado).
Título dividido em 1982 (Itabaiana e Sergipe). 2000: Sergipe, com nota (a Wikipédia dá o título "sub judice" e conta também
o Confiança). Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional entram só com campeão e vice
(SEM_JOGOS, 24); a final de 1955 e 1968-1971 vêm do Futebol Nacional (FUTEBOL_NACIONAL, D-60). Fontes da lista: RSSSF Brasil
(tablessz/secamp.htm), Futebol Nacional (resumo do Campeonato Sergipano) e Wikipédia ("Campeonato Sergipano de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-se-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1918, 2027) if a not in (1919, 1925, 1926, 1930, 1931, 1938)]
NAO_OFICIAIS: dict[str, str] = {}

_SEM_PAGINA = "a RSSSF Brasil não tem a página, o ogol não tem os jogos e o Futebol Nacional não os tem (ou só 1 ou 2)"
# edições sem página da RSSSF e sem jogos no ogol: só campeão e vice (escopo de 16/12/2026)
SEM_JOGOS = {str(a) for a in (*range(1920, 1925), 1927, 1928, 1929, *range(1932, 1938), *range(1939, 1943),
                              *range(1962, 1968))}
# (1990, 1991 e 1997: as páginas da RSSSF, que não vieram em 22/12/2026 com o site fora do ar, foram baixadas do site
# em 23/12/2026 e entram com os jogos)
FUTEBOL_NACIONAL: dict[str, str] = {
    "1918": "a página da RSSSF tem 6 dos 8 jogos do Futebol Nacional (D-60)",
    # 1955: só a final (BRSE1-011, 26/12/2026); o Futebol Nacional dá a edição como "Finalizado e sem pendências"
    "1955": "a RSSSF Brasil não tem a página; o Futebol Nacional tem os 3 jogos da final",
    "1968": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 92 jogos com placar",
    "1969": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 87 jogos com placar",
    "1970": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 63 jogos com placar",
    "1971": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 131 jogos com placar",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Sergipano"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablessz/) de cada temporada."""
    return f"se{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Sergipano"
