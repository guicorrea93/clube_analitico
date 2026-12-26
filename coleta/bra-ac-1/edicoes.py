"""Edições do Campeonato Acreano (1ª divisão, `bra-ac-1`): temporadas, anos e nomes oficiais.

1919 a 2026, 98 edições em 96 anos (escopo aprovado pelo Guilherme em 22/12/2026, com as recomendações). 1919-1988 é a era
amadora (1919 e 1920, o "Campeonato Riobranquense"; 1921-1946, a Liga Acriana de Esportes Terrestres; 1947-1988, a
Federação Acriana de Desportos); profissional desde 1989. 1962 tem duas edições: o último campeonato do Território
("1962 Territorial", Rio Branco) e o primeiro do Estado ("1962 Estadual", Atlético Acreano), como nas três fontes. Ficam de
fora 1922-1927 e 1931-1934 (não disputados: as três fontes concordam), 1929 (só a Wikipédia dá um campeão; a RSSSF e o
Futebol Nacional dizem que não houve) e 2027 (ainda não jogado). 1919 e 1920 entram com nota (o Futebol Nacional diz que
não são considerados competição oficial; a RSSSF e a Wikipédia os contam, pela revista da federação). Nenhum título
dividido. Edições sem jogos em nenhuma fonte entram só com campeão e vice (SEM_JOGOS, 42). 1919, 1920, 1950 e 1958 (sem
página da RSSSF) vêm do Futebol Nacional (FUTEBOL_NACIONAL, D-60), e também 1978, 1993, 2009, 2016, 2022 e 2024 (a
página tem menos de 90% dos jogos dele) e 2025 (sem página). Fontes da lista: RSSSF Brasil (tablesae/accamp.htm), Futebol Nacional
(resumo do Campeonato Acreano) e Wikipédia ("Campeonato Acriano de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-ac-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# 1962: duas edições (o último campeonato do Território e o primeiro do Estado)
DOIS_EM_1962 = ("1962 Territorial", "1962 Estadual")
TEMPORADAS = [x for a in (1919, 1920, 1921, 1928, 1930, *range(1935, 2027))
              for x in (DOIS_EM_1962 if a == 1962 else (str(a),))]
# 1919-1946, antes da Federação Acreana de Desportos (1947): edições não oficiais, com jogos e participações e sem título
# (D-178 B, decisão do Guilherme de 23/12, como a D-10; BRAC1-001): a federação conta os títulos desde 1947 ("Futebol
# Acreano em Revista", FFAC 2011, pelo Campeões do Futebol); a RSSSF e a Wikipédia contam desde 1919
NAO_OFICIAIS: dict[str, str] = {t: "antes da Federação Acreana de Desportos (1947); a federação conta os títulos desde "
                                   "1947 (D-178)" for t in TEMPORADAS if int(t[:4]) <= 1946}
AMADORA = range(1919, 1989)   # era amadora (o último campeonato amador é o de 1988, pelo Futebol Nacional)

# edições sem jogos: só campeão e vice (escopo de 22/12/2026): sem página da RSSSF e com 0 a 2 jogos em todas as fontes
SEM_JOGOS = {*(str(a) for a in (1928, *range(1935, 1946), *range(1952, 1957), *range(1959, 1973), 1974, 1975, 1977, 1979,
                                 *range(1981, 1984), *range(1985, 1988)) if a != 1962), *DOIS_EM_1962}
FUTEBOL_NACIONAL: dict[str, str] = {
    "1919": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 4 jogos (completude de 56,5%; decisão do Guilherme: "
            "entram os 4, é um torneio de três clubes)",
    "1920": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 6 jogos (completude de 58,2%; decisão do Guilherme: "
            "entram os 6)",
    "1950": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 25 jogos com placar, de 30 registrados (completude de "
            "75,5%)",
    "1958": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 4 jogos (completude de 58,8%; decisão do Guilherme: "
            "entram os 4)",
    "1978": "a página da RSSSF só traz 1 jogo (Juventus 5-1 Rio Branco, a decisão do 2º turno); o Futebol Nacional tem 2 "
            "(D-60)",
    "1993": "a página da RSSSF só traz a campanha do Independência (14 jogos); o Futebol Nacional tem 33 (D-60)",
    "2009": "a página da RSSSF tem 23 dos 51 jogos do Futebol Nacional (D-60)",
    "2016": "a página da RSSSF para na 1ª rodada (6 jogos); o Futebol Nacional tem 45 (D-60)",
    "2022": "a página da RSSSF tem 25 dos 40 jogos do Futebol Nacional (D-60)",
    "2024": "a página da RSSSF só traz o regulamento e 2 jogos; o Futebol Nacional tem 41 (D-60)",
    "2025": "a RSSSF Brasil não tem a página (o site responde 404; a lista de campeões vai até 2024); o Futebol Nacional "
            "tem 31 jogos",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (onde a leitura geral não acerta)
FASES_FN: dict[str, dict[str, str]] = {
    # 2022 e 2024: a 1ª fase em dois grupos e o hexagonal final, que dá o campeão (Wikipédia; o Futebol Nacional chama de
    # "1º Turno" e "2º Turno": BRAC1-013)
    "2022": {"1º Turno": "Primeira fase", "2º Turno": "Fase final"},
    "2024": {"1º Turno": "Primeira fase", "2º Turno": "Fase final", "Decisão do Rebaixamento": "Torneio de rebaixamento"},
    "2025": {"2ª Fase - Semifinal": "Semifinal", "3ª Fase - Final": "Final"},
}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    # 1919 e 1920: o "Campeonato Riobranquense de Futebol" (Wikipédia), o campeonato da cidade, antes da liga
    return "Campeonato Riobranquense" if temporada in ("1919", "1920") else "Campeonato Acreano"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesae/) de cada temporada."""
    return f"ac{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão (1962: o ogol tem uma edição só, 135767, sem jogos)
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Acreano"
