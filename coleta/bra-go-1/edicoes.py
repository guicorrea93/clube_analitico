"""Edições do Campeonato Goiano (1ª divisão, `bra-go-1`): temporadas, anos e nomes oficiais.

1944 a 2026, 83 edições (escopo aprovado pelo Guilherme em 25/11/2026; a conta da FGF e da RSSSF). 1944-1962 é a era amadora
(o campeonato de Goiânia, que a FGF conta como Goiano); profissional desde 1963. Ficam fora os campeonatos de Goiânia de 1940
e 1943 e o "Campeonato Estadual de Goiás" amador (capital x interior), que a FGF não reconhece. Edições sem página da RSSSF e
sem jogos no ogol entram só com campeão e vice (SEM_JOGOS). Fontes da lista: RSSSF Brasil (tablesfq/gocamp.htm) e Wikipédia
("Campeonato Goiano de Futebol Masculino").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-go-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1944, 2027)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem página da RSSSF e sem jogos no ogol: entram só com campeão e vice (decisão do Guilherme, 25/11/2026); 1945 tem
# página, mas só com a tabela final, sem os jogos
SEM_JOGOS = {"1946", "1950", "1951", "1960", "1963", "1965", "1966"}   # 1945 saiu em 09/12/2026 (D-60)
# edições cujos jogos vêm do Futebol Nacional (D-60, decisão do Guilherme em 09/12/2026), no lugar da página da RSSSF:
# temporada -> motivo. Páginas em data/coleta/bra-go-1/futebolnacional/ (coleta/comum/futebol_nacional.py). Critério: a
# RSSSF tem menos de 90% dos jogos do Futebol Nacional (onde tem quase todos, fica a RSSSF, que traz as tabelas)
FUTEBOL_NACIONAL: dict[str, str] = {
    "1945": "a RSSSF Brasil não tem os jogos (a página só traz a tabela); o Futebol Nacional tem 14",
    "1995": "a página da RSSSF tem 212 dos 256 jogos do Futebol Nacional",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Goiano"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesfq/) de cada temporada."""
    return f"go{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Goiano"
