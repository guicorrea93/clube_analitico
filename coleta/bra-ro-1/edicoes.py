"""Edições do Campeonato Rondoniense (1ª divisão, `bra-ro-1`): temporadas, anos e nomes oficiais.

1945 a 2026, 82 edições (escopo aprovado pelo Guilherme em 22/12/2026, com as recomendações). 1945-1990 é a era amadora:
até 1981, o campeonato da liga de Porto Velho, a "lista mais usada" de campeões rondonienses (RSSSF Brasil, que dá as
páginas como "Rondônia State League"; a Wikipédia e o ogol também contam esses anos; o Futebol Nacional não); de 1982 a
1990, o estadual amador (com 1988 e 1990, que a Wikipédia e o Futebol Nacional dão e a RSSSF diz "not disputed"). A era
profissional começa em 1991. Ficam de fora os títulos de 1923-1926 (Porto Velho ainda no Amazonas), o Torneio
Territorial (1962, 1965, 1967 e 1974 no Futebol Nacional: outro torneio) e 2027 (ainda não jogado). Nenhum título
dividido; 1987 só com o Ferroviário (decisão do Guilherme; a RSSSF lista também o São Paulo de Ji-Paraná).
Edições sem jogos em nenhuma fonte entram só com campeão e vice (SEM_JOGOS, 33). 1982, 1983, 1984 e 1987 (sem página da
RSSSF) vêm do Futebol Nacional (FUTEBOL_NACIONAL, D-60), e também 2023 (a página tem menos de 90% dos jogos dele) e
2025 (sem página). Fontes da lista: RSSSF Brasil (tablesr/rocamp.htm), Futebol Nacional (resumo do Campeonato
Rondoniense) e Wikipédia ("Campeonato Rondoniense de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-ro-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1945, 2027)]
NAO_OFICIAIS: dict[str, str] = {}
AMADORA = range(1945, 1991)   # era amadora (a liga de Porto Velho até 1981; o estadual amador de 1982 a 1990)

# edições sem jogos: só campeão e vice (escopo de 22/12/2026): sem página da RSSSF e sem jogos no ogol e no Futebol Nacional
# (1978 e 1988: o Futebol Nacional só tem a final, um jogo)
SEM_JOGOS = {str(a) for a in (1945, *range(1947, 1951), 1952, 1953, *range(1956, 1973), 1974, *range(1977, 1982), 1988,
                              1989, 1990)}
FUTEBOL_NACIONAL: dict[str, str] = {
    "1982": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 15 jogos com placar (completude de 65%)",
    "1983": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 14 jogos com placar (completude de 52%)",
    "1984": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 26 jogos com placar (completude de 51%)",
    "1987": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 9 jogos com placar, de 12 registrados (completude de "
            "66%; decisão do Guilherme: entram os 9)",
    "2023": "a página da RSSSF (atualizada em 13/03/2023, só a 1ª fase até a 4ª rodada) tem 12 dos 36 jogos do Futebol "
            "Nacional (D-60)",
    "2025": "a RSSSF Brasil não tem a página (o site responde 404; a lista de campeões vai até 2024); o Futebol Nacional "
            "tem 48 jogos",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {
    # as semifinais e a final ("2ª Fase - Semifinal", "3ª Fase - Final")
    **{a: {"2ª Fase - Semifinal": "Semifinal", "3ª Fase - Final": "Final"} for a in ("1982", "2025")},
    # 2023: o turno único, as semifinais e a final do turno e a final do campeonato (como a página de 2022)
    "2023": {"1ª Fase": "1º Turno", "2ª Fase - Semifinal": "1º Turno - Semifinal", "2ª Fase - Final": "1º Turno - Final",
             "3ª Fase - Final": "Final"},
}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Rondoniense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesr/) de cada temporada."""
    return f"ro{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Rondoniense"
