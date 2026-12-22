"""Edições do Campeonato Roraimense (1ª divisão, `bra-rr-1`): temporadas, anos e nomes oficiais.

1946 a 2026, 73 edições (escopo aprovado pelo Guilherme em 22/12/2026, com as recomendações): 1946, 1948-1956, 1960-1965,
1967-1970 e 1974-2026. Ficam de fora o campeonato da cidade de Boa Vista (1924-1942, quando ela era do Amazonas), 1943-1945,
1947, 1959, 1966 e 1973 (campeão desconhecido ou não disputado nas três fontes), 1957 e 1958 (não concluído e não
realizado pela Wikipédia e pelo Futebol Nacional; a RSSSF dá o Baré), 1971 (cancelado pelo TJD), 1972 (campeão incerto), o
campeonato amador de 1995 (River, paralelo ao 1º profissional) e 2027 (ainda não jogado). 1946 entra com nota (organizado
pelos clubes, antes da federação). Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional (ou com uns poucos
jogos soltos: 1989 e 1994) entram só com campeão e vice (SEM_JOGOS, 29); 1954, 1983, 1984, 2021 e 2023-2026 vêm do
Futebol Nacional (FUTEBOL_NACIONAL, D-60). Fontes da lista: RSSSF Brasil (tablesr/rrcamp.htm), Futebol Nacional (resumo do
Campeonato Roraimense) e Wikipédia ("Campeonato Roraimense de Futebol", seção "O Estadual").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-rr-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in (1946, *range(1948, 1957), *range(1960, 1966), *range(1967, 1971), *range(1974, 2027))]
NAO_OFICIAIS: dict[str, str] = {}

_SEM_PAGINA = "a RSSSF Brasil não tem a página, o ogol não tem os jogos e o Futebol Nacional não os tem (ou só 1 ou 2)"
# edições sem página da RSSSF e sem jogos no ogol: só campeão e vice (escopo de 22/12/2026: 0 a 2 jogos em todas as
# fontes; 1989 e 1994, com 5 e 3 jogos soltos de campeonatos com completude baixa, também, decisão 5 do escopo)
SEM_JOGOS = {str(a) for a in (1946, *range(1948, 1953), 1955, 1956, 1960, *range(1962, 1966), 1967, 1968, 1969, 1975,
                              1976, 1979, 1980, 1982, 1987, 1988, 1989, *range(1990, 1995))}
FUTEBOL_NACIONAL: dict[str, str] = {
    "1954": "a página da RSSSF tem 4 jogos com placar; o Futebol Nacional tem 6",
    "1983": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 11 jogos com placar (de 15)",
    "1984": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 14 jogos com placar (de 31)",
    "2021": "a página da RSSSF para em 23/05/2021, no meio do campeonato (19 jogos); o Futebol Nacional tem 23",
    "2023": "a RSSSF Brasil não tem a página (a lista liga a de 2023, que não existe); o Futebol Nacional tem 42 jogos",
    "2024": "a página da RSSSF só tem o calendário, sem placares; o Futebol Nacional tem 43 jogos",
    "2025": "a RSSSF Brasil não tem a página (ou não estava no ar em 22/12/2026); o Futebol Nacional tem 31 jogos",
    "2026": "a RSSSF Brasil não tem a página (ou não estava no ar em 22/12/2026); o Futebol Nacional tem 39 jogos",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (onde a leitura geral não acerta)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Roraimense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesr/) de cada temporada: 1995 e 1996 estão juntas na rr199597.htm (que também traz 1997; para
    1997 vale a rr1997.htm, mais completa)."""
    return "rr199597.htm" if ano_de(temporada) in (1995, 1996) else f"rr{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {"2012": 44520}   # 2012: 44520 é o estadual; 45860 é a "Seletiva Serie D Roraima"

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Roraimense"
