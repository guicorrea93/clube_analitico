"""Edições do Campeonato Catarinense (1ª divisão, `bra-sc-1`): temporadas, anos e nomes oficiais.

1924 a 2026, 102 edições (escopo aprovado pelo Guilherme em 27/11/2026). Fica fora 1946, que não foi disputado (a
federação estava suspensa pela CBD). 1924, 1925, 1926, 1934, 1935 e 1936 eram os campeonatos da capital, homologados como
estaduais pela FCF (RSSSF, página de 1935). 1933 não terminou: entra com os jogos e sem campeão. Em 1935 só entra o
campeonato da FCD (o da ACD, de Joinville, a FCF não reconhece). Fontes da lista: RSSSF Brasil (tablessz/sccamp.htm) e
Wikipédia ("Campeonato Catarinense de Futebol Masculino").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-sc-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

NAO_DISPUTADOS = {1946}
TEMPORADAS = [str(a) for a in range(1924, 2027) if a not in NAO_DISPUTADOS]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem jogos: entram só com campeão e vice (decisão do Guilherme, 25/11/2026). A página só traz participantes,
# campeão e um ou outro jogo solto (que daria uma tabela errada); 1933 (não terminou) fica sem campeão e sem jogos
SEM_JOGOS = {"1925", "1926", "1928", "1933", "1934", "1943", "1945"}
# edições cujos jogos vêm do Futebol Nacional (D-60, decisão do Guilherme em 09/12/2026), no lugar da página da RSSSF:
# temporada -> motivo. Páginas em data/coleta/bra-sc-1/futebolnacional/ (coleta/comum/futebol_nacional.py). Critério: a
# RSSSF tem menos de 90% dos jogos do Futebol Nacional (onde tem quase todos, fica a RSSSF, que traz as tabelas)
FUTEBOL_NACIONAL: dict[str, str] = {
    # 16/12 (CL4-022): os jogos da página nesses anos eram quase todos amistosos ou do Torneio Início
    "1924": "a página da RSSSF tem 2 dos 10 jogos com placar do Futebol Nacional (os outros 9 do pacote eram amistosos)",
    "1935": "a página da RSSSF dá 1 dos 8 jogos do Futebol Nacional (turno e returno em duas colunas; o resto do pacote era "
            "amistoso e a final do Torneio Início)",
    "1954": "a página da RSSSF tem 10 dos 19 jogos do Futebol Nacional (fora os 4 amistosos que entravam)",
    "1964": "a página da RSSSF tem 24 dos 186 jogos do Futebol Nacional",
    "1965": "a página da RSSSF tem 161 dos 218 jogos do Futebol Nacional",
    "1966": "a página da RSSSF tem 54 dos 63 jogos do Futebol Nacional",
    "1967": "a página da RSSSF tem 9 dos 65 jogos do Futebol Nacional",
    "1968": "a página da RSSSF tem 18 dos 24 jogos do Futebol Nacional",
    "1969": "a página da RSSSF tem 23 dos 39 jogos do Futebol Nacional",
    "1970": "a página da RSSSF tem 120 dos 210 jogos do Futebol Nacional",
    "1974": "a página da RSSSF tem 17 dos 95 jogos do Futebol Nacional",
    "1976": "a página da RSSSF tem 152 dos 210 jogos do Futebol Nacional",
    "1979": "a página da RSSSF tem 47 dos 298 jogos do Futebol Nacional",
    "1980": "a página da RSSSF tem 51 dos 365 jogos do Futebol Nacional",
    "1981": "a página da RSSSF tem 125 dos 237 jogos do Futebol Nacional",
    "1983": "a página da RSSSF tem 188 dos 301 jogos do Futebol Nacional",
    "1984": "a página da RSSSF tem 217 dos 293 jogos do Futebol Nacional",
    "1989": "a página da RSSSF tem 206 dos 258 jogos do Futebol Nacional",
    "1990": "a página da RSSSF tem 117 dos 206 jogos do Futebol Nacional",
    "1993": "a página da RSSSF tem 185 dos 251 jogos do Futebol Nacional",
}
# título da fase na página do Futebol Nacional -> nome da fase, nos anos em que a leitura geral não basta (os mesmos nomes
# que a RSSSF dava a essas fases no pacote anterior)
FASES_FN: dict[str, dict[str, str]] = {
    "1924": {"Fase Única": "Fase única"}, "1935": {"Fase Única": "Fase única"},
    # 1954: as duas eliminatórias (a 2ª com Figueirense e Lages, que entram nela), a semifinal e a final
    "1954": {"1ª Eliminatória": "Primeira fase", "2ª Eliminatória": "Segunda fase", "3ª Fase - Semifinal": "Semifinal",
             "4ª Fase - Final": "Final"},
    "1968": {"3ª Fase - Final": "Final"},
    "1981": {"1ª Fase - Quadrangular": "Primeira fase - Final"},
    # 1983: três fases que são turnos, cada uma com o seu mata-mata, a decisão da 4ª vaga e o quadrangular decisivo
    "1983": {"1ª Fase - 1ª Etapa": "1º Turno", "1ª Fase - 2ª Etapa": "1º Turno - Segunda fase",
             "1ª Fase - Semifinal": "1º Turno - Semifinal", "1ª Fase - Final": "1º Turno - Final",
             "2ª Fase - 1ª Etapa": "2º Turno", "2° Fase - Quartas de Final": "2º Turno - Quartas de final",
             "2° Fase - Semifinal": "2º Turno - Semifinal", "2° Fase - Final": "2º Turno - Final",
             "3ª Fase - 1ª Etapa": "3º Turno", "3ª Fase - Quartas de Final": "3º Turno - Quartas de final",
             "3ª Fase - Semifinal": "3º Turno - Semifinal", "3ª Fase - Final": "3º Turno - Final"},
    "1989": {"Quadrangular Principal": "Segunda fase", "Quadrangular Repescagem": "Repescagem",
             "Quadrangular Descenso": "Torneio de rebaixamento"},
    "1990": {"Hexagonal principal": "Segunda fase", "Hexagonal secundário": "Torneio extra"},
    "1993": {"3ª Fase - Quartas de final": "Quartas de final", "4ª Fase - Semifinal": "Semifinal", "5ª Fase - Final": "Final"},
}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Catarinense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablessz/) de cada temporada."""
    return f"sc{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Catarinense"
