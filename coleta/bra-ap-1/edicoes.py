"""Edições do Campeonato Amapaense (1ª divisão, `bra-ap-1`): temporadas, anos e nomes oficiais.

1944 a 2026, 81 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2, com a RSSSF, com as recomendações).
1944-1990 é a era amadora (46 edições); profissional desde 1991 (35 edições). Ficam de fora 1949 (a Wikipédia, pelo site
da Federação Amapaense de Futebol, diz "Não disputado"; a RSSSF e o Futebol Nacional dão o Macapá, o Futebol Nacional
com status "Desconhecido"; decisão do Guilherme: fora), 1996 (não disputado nas três fontes) e 2027 (ainda não jogado).
1972: Santana campeão e São José vice (Wikipédia e Futebol Nacional; a RSSSF dá título dividido; decisão do Guilherme),
com nota. Edições sem jogos em nenhuma fonte entram só com campeão e vice (SEM_JOGOS), e também as de 3 a 9 jogos sem a
final entre eles (1963, 1972, 1977, 1988 e 1989). 1962, 1964, 1965, 1974, 2010, 2012, 2021, 2024 e 2025 vêm do Futebol
Nacional (FUTEBOL_NACIONAL: sem página da RSSSF, ou com menos de 90% dos jogos dele, D-60). Fontes da lista: RSSSF Brasil
(tablesae/apcamp.htm), Futebol Nacional (resumo do Campeonato Amapaense) e Wikipédia ("Campeonato Amapaense de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-ap-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1944, 2027) if a not in (1949, 1996)]
NAO_OFICIAIS: dict[str, str] = {}
AMADORA = range(1944, 1991)   # era amadora (o profissionalismo começa em 1991, pela Wikipédia e pelo Futebol Nacional)

# edições sem jogos: só campeão e vice (escopo de 22/12/2026): sem página útil da RSSSF e com 0 a 2 jogos no Futebol
# Nacional (32), e as de 3 a 9 jogos no Futebol Nacional sem a final entre eles (decisão do Guilherme: 1963, 1972, 1977,
# 1988 e 1989)
SO_PODIO = (*range(1945, 1949), *range(1950, 1962), *range(1966, 1972), *range(1978, 1985), 1986, 1987, 1990)
TRES_A_NOVE = (1963, 1972, 1977, 1988, 1989)
SEM_JOGOS = {str(a) for a in (*SO_PODIO, *TRES_A_NOVE)}
FUTEBOL_NACIONAL: dict[str, str] = {
    "1962": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 15 jogos",
    "1964": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 17 jogos com placar, de 20 registrados",
    "1965": "a RSSSF Brasil só traz 2 jogos na página; o Futebol Nacional tem 16 com placar, de 23 registrados (D-60)",
    "1974": "a RSSSF Brasil não traz jogos na página (só os participantes e o campeão); o Futebol Nacional tem 15 (D-60)",
    "2010": "a RSSSF Brasil parou a página no começo do campeonato (1 jogo com placar); o Futebol Nacional tem 20 (D-60)",
    "2012": "a RSSSF Brasil parou a página em julho (35 jogos com placar); o Futebol Nacional tem 44 (80%; D-60)",
    "2021": "a RSSSF Brasil só traz a tabela na página, sem resultados; o Futebol Nacional tem 29 jogos com placar, 2 "
            "deles cancelados (entram 27; D-60)",
    "2024": "a RSSSF Brasil parou a página em março (17 jogos com placar); o Futebol Nacional tem 36 (47%), 3 deles "
            "cancelados (entram 33 e um W.O.; D-60)",
    "2025": "a RSSSF Brasil não tem a página (o site responde 404; a lista de campeões vai até 2024); o Futebol Nacional "
            "tem 34 jogos",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (onde a leitura geral não acerta)
FASES_FN: dict[str, dict[str, str]] = {
    # 1974: os 2 primeiros jogos sem data nem título (o Futebol Nacional escreve "__/__/____"), antes do 2º turno
    "1974": {"": "1º Turno"},
    "1965": {"Fase Desconhecida": "Primeira fase"},
    **{a: {"2ª Fase - Semifinal": "Semifinal", "3ª Fase - Final": "Final"} for a in ("2021", "2024", "2025")},
}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Amapaense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesae/) de cada temporada."""
    return f"ap{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Amapaense"
