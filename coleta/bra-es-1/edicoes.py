"""Edições do Campeonato Capixaba (1ª divisão, `bra-es-1`): temporadas, anos e nomes oficiais.

1917 a 2026, 110 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2, com as recomendações). 1917-1929 é a
Taça Cidade de Vitória (só clubes da capital), que a federação (FES) reconhece como estadual (RSSSF, Futebol Nacional e
Wikipédia contam os anos); 1930-1961, o campeão da capital (e, em 1930, 1936, 1944 e 1950-1953, a Taça Estadual, campeão
da capital x campeão do Sul); campeonato único de 1962 em diante. Fica de fora só 2027 (ainda não jogado). Nenhum título
dividido. Edições sem jogos (ou com 1-2 jogos) em todas as fontes entram só com campeão e vice (SEM_JOGOS, 27). Vêm do
Futebol Nacional (FUTEBOL_NACIONAL, D-60): 1921, 1926, 1955 e 1964 (sem página da RSSSF, 10 ou mais jogos); 1917, 1919,
1927, 1929, 1951, 1956, 1969 e 1971 (3 a 9 jogos; decisão do Guilherme: entram os jogos do Futebol Nacional); 1957 e 1990
(a página tem menos de 90% dos jogos dele). Fontes da lista: RSSSF Brasil (tablesae/escamp.htm), Futebol Nacional (resumo
do Campeonato Capixaba) e Wikipédia ("Campeonato Capixaba de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-es-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1917, 2027)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem jogos: só campeão e vice (escopo de 22/12/2026): 0 a 2 jogos em todas as fontes (1930: os 2 jogos da final
# no Futebol Nacional, página 404; 1920 e 1967: 1 jogo) ou a página só com a classificação final (1943 e 1966)
SEM_JOGOS = {str(a) for a in (1918, 1920, 1922, 1923, 1924, 1925, 1928, 1930, 1931, 1933, 1934, 1935, 1937, 1938, 1939,
                              1941, 1943, 1946, 1949, 1952, 1961, 1962, 1963, 1965, 1966, 1967, 1968)}
_POUCOS = "decisão do Guilherme (22/12/2026): entram os jogos do Futebol Nacional"
FUTEBOL_NACIONAL: dict[str, str] = {
    "1917": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 11 jogos com placar de 12, 5 deles cancelados (o "
            "Vitória e o Moscoso saíram da liga): 6 válidos (completude de 73,9%; " + _POUCOS + ")",
    "1919": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 8 jogos com placar de 32, 2 deles anulados: 6 válidos "
            "(completude de 44,2%; " + _POUCOS + ")",
    "1921": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 17 jogos válidos com placar",
    "1926": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 19 jogos com placar",
    "1927": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 5 jogos com placar de 13, um deles W.O. (completude "
            "de 52,2%; " + _POUCOS + ")",
    "1929": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 6 jogos com placar de 12 (completude de 48,2%; "
            + _POUCOS + ")",
    "1951": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 8 jogos com placar de 10, 2 deles W.O. do Cachoeiro "
            "(completude de 50,5%; " + _POUCOS + ")",
    "1955": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 12 jogos com placar",
    "1956": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 4 jogos com placar de 5 (completude de 56,9%; "
            + _POUCOS + ")",
    "1957": "a RSSSF Brasil só traz os 6 jogos do Vitória no 1º turno; o Futebol Nacional tem 10, esses 6 inclusive "
            "(D-60)",
    "1964": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 22 jogos com placar",
    "1969": "a RSSSF Brasil só traz a classificação final; o Futebol Nacional tem 3 jogos com placar de 5 (completude "
            "de 53,1%; " + _POUCOS + ")",
    "1971": "a RSSSF Brasil não tem a página (o site responde 404, e a lista de campeões a liga); o Futebol Nacional tem "
            "3 jogos com placar (\"Turno Desconhecido\", completude de 59,7%; " + _POUCOS + ")",
    "1990": "a RSSSF Brasil tem 79 jogos com placar; o Futebol Nacional tem 88 (89,8%; D-60)",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (onde a leitura geral não acerta)
FASES_FN: dict[str, dict[str, str]] = {
    "1956": {"Fase Desconhecida": "Primeira fase"}, "1971": {"Turno Desconhecido": "Primeira fase"},
}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    # 1917-1929 (a Taça Cidade de Vitória) também com o nome do estadual: a federação reconhece esses anos como estaduais
    # e as três fontes os contam (a Taça fica na observação da edição)
    return "Campeonato Capixaba"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesae/) de cada temporada."""
    return f"es{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Capixaba"
