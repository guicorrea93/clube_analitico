"""Edições do Campeonato Pernambucano (1ª divisão, `bra-pe-1`): temporadas, anos e nomes oficiais.

1915 a 2026, 112 edições (escopo aprovado pelo Guilherme em 27/11/2026; a conta da FPF, da RSSSF e da Wikipédia). Nenhum
título dividido. A edição 2026/27 (Turno Forró em 2026, Turno Frevo em 2027) fica de fora até terminar. Edições sem página
da RSSSF e sem jogos no ogol entram só com campeão e vice (SEM_JOGOS); 1990-1993 vêm do Futebol Nacional
(FUTEBOL_NACIONAL, D-60). Fontes da lista: RSSSF Brasil (tablesfq/pecamp.htm)
e Wikipédia ("Campeonato Pernambucano de Futebol Masculino").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-pe-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1915, 2027)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem página da RSSSF e sem jogos no ogol: entram só com campeão e vice (decisão do Guilherme, 25/11/2026).
# 1992-1993 estavam aqui até 09/12/2026: agora vêm do Futebol Nacional (FUTEBOL_NACIONAL)
SEM_JOGOS: set[str] = set()
# edições cujos jogos vêm do Futebol Nacional (D-60, decisão do Guilherme em 09/12/2026), no lugar da página da RSSSF:
# temporada -> motivo. Páginas em data/coleta/bra-pe-1/futebolnacional/ (coleta/comum/futebol_nacional.py)
FUTEBOL_NACIONAL: dict[str, str] = {
    "1990": "a página da RSSSF tem só 37 dos 139 jogos (o 1º turno pela metade, sem o 2º turno)",
    "1991": "a RSSSF Brasil não tem a página; o ogol só tem a final",
    "1992": "a RSSSF Brasil não tem a página (404 no site e no Internet Archive) e o ogol não tem os jogos",
    "1993": "a RSSSF Brasil não tem a página (404 no site e no Internet Archive) e o ogol não tem os jogos",
    # abaixo do critério de 90% da coleta (BRAPE1-007, D-60)
    "1984": "a RSSSF e o ogol têm 66 dos 155 jogos (o Futebol Nacional tem todos)",
    "1987": "a RSSSF e o ogol têm 83 dos 160 jogos (o Futebol Nacional tem todos)",
    # RC5-017: 1997 e 1998 abaixo de 90%. 1924, 1941 e 1946 ficam: os jogos a mais do Futebol Nacional não têm placar (11,
    # 8 e 4), e os que têm são os do pacote
    "1997": "a RSSSF e o ogol têm 96 dos 112 jogos, 27 sem data (o Futebol Nacional tem todos)",
    "1998": "a RSSSF e o ogol têm 114 dos 137 jogos (o Futebol Nacional tem todos)",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Pernambucano"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesfq/) de cada temporada."""
    return f"pe{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão: em 2026 o ogol tem duas com o rótulo "2026"; a 225812 é a 2026/27 (Turno Forró)
EDICAO_OGOL: dict[str, int] = {"2026": 210257}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Pernambucano"
