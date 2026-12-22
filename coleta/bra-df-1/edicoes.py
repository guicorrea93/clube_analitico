"""Edições do Campeonato Brasiliense (1ª divisão do Distrito Federal, `bra-df-1`): temporadas, anos e nomes oficiais.

1959 a 2026, 68 anos e 71 edições (escopo aprovado pelo Guilherme em 22/12/2026; a conta da RSSSF Brasil, do Futebol
Nacional e da Wikipédia, que concordam). 1964, 1965 e 1966 tiveram dois campeonatos, um amador e um profissional: o amador
é a edição "<ano> Amador", só com campeão e vice (decisão do Guilherme, como as duas ligas do Paulista de 1913-1926). Fica de
fora 2027 (ainda não jogado). Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional entram só com campeão
e vice (SEM_JOGOS); 1959, 2013, 2016 e 2022 vêm do Futebol Nacional (FUTEBOL_NACIONAL, D-60). Fontes da lista: RSSSF
Brasil (tablesae/dfcamp.htm), Futebol Nacional (resumo do Campeonato Brasiliense) e Wikipédia ("Campeonato Brasiliense de
Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-df-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

AMADORES = (1964, 1965, 1966)   # o campeonato amador desses anos, à parte do profissional
TEMPORADAS = [x for a in range(1959, 2027) for x in ((str(a), f"{a} Amador") if a in AMADORES else (str(a),))]
NAO_OFICIAIS: dict[str, str] = {}

_SEM_PAGINA = "a RSSSF Brasil não tem a página, o ogol não tem os jogos e o Futebol Nacional não os tem (ou só 1 ou 2)"
# edições sem página da RSSSF e sem jogos no ogol: só campeão e vice (escopo de 22/12/2026; 1969: o Futebol Nacional só
# tem 2 jogos); os três campeonatos amadores não têm jogos em fonte nenhuma
SEM_JOGOS = {*(str(a) for a in (1964, 1965, 1968, 1969, 1983, 1985, 1990, 1991, 1992, 1993)),
             *(f"{a} Amador" for a in AMADORES)}
FUTEBOL_NACIONAL: dict[str, str] = {
    "1959": "a página da RSSSF só traz a campanha do Grêmio Brasiliense (15 jogos); o Futebol Nacional tem 22",
    "2013": "a página da RSSSF para na 6ª rodada da 1ª fase (38 jogos); o Futebol Nacional tem 76",
    "2016": "a página da RSSSF só tem a 1ª rodada (8 jogos); o Futebol Nacional tem 80",
    "2022": "a página da RSSSF para na 1ª rodada da 2ª fase, sem a final (48 jogos); o Futebol Nacional tem 59",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (onde a leitura geral não acerta)
FASES_FN: dict[str, dict[str, str]] = {
    "1959": {"2ª Fase - Final": "Final"},   # Grêmio Brasiliense x Planalto, três jogos
    "2016": {"2ª Fase - Quartas-de-Final": "Quartas de final", "3ª Fase - Semifinal": "Semifinal", "4ª Fase - Final": "Final"},
    "2022": {"3ª Fase - Final": "Final"},
}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Brasiliense (Amador)" if liga_de(temporada) == "Amador" else "Campeonato Brasiliense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesae/) de cada temporada."""
    return f"df{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Brasiliense"
