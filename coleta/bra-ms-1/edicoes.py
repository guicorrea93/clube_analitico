"""Edições do Campeonato Sul-Mato-Grossense (1ª divisão, `bra-ms-1`): temporadas, anos e nomes oficiais.

1979 a 2026, 48 edições (escopo aprovado pelo Guilherme em 22/12/2026; a conta da RSSSF Brasil, do Futebol Nacional, da
Wikipédia e do ogol, que concordam: o campeonato começa com a divisão do estado, em 1º/1/1979; antes, os clubes de Mato
Grosso do Sul jogavam o Mato-Grossense, `bra-mt-1`). Fica de fora 2027 (ainda não jogado). Nenhum título dividido.
Edições sem jogos em nenhuma fonte entram só com campeão e vice (SEM_JOGOS, 7: 1986 e 1989-1991 sem página da RSSSF;
1992 e 1993 com a página só com a classificação final; 1984 com a página só com a campanha do campeão, sem mando nem
data). 1998, 2020 e 2023 (a página tem menos de 90% dos jogos, D-60) e 2025-2026 (sem página) vêm do Futebol Nacional
(FUTEBOL_NACIONAL). Fontes da lista: RSSSF Brasil (tablesfq/mscamp.htm), Futebol Nacional (resumo do Campeonato
Sul-Mato-Grossense) e Wikipédia ("Campeonato Sul-Mato-Grossense de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-ms-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1979, 2027)]
NAO_OFICIAIS: dict[str, str] = {}

_SEM_PAGINA = "a RSSSF Brasil não tem a página, o ogol não tem os jogos e o Futebol Nacional não os tem"
# edições sem jogos: só campeão e vice (escopo de 22/12/2026): 1986 e 1989-1991 sem página da RSSSF; 1992 e 1993 com a
# página só com a classificação final; 1984 com a página só com a campanha do campeão (24 placares sem mando nem data) e
# as 2 finais jogadas de novo em 1985 (decisão do Guilherme: só o pódio, com nota)
SEM_JOGOS = {str(a) for a in (1984, 1986, 1989, 1990, 1991, 1992, 1993)}
FUTEBOL_NACIONAL: dict[str, str] = {
    "1998": "a página da RSSSF tem 144 dos 165 jogos do Futebol Nacional (D-60; dois jogos como \"draw\", sem placar)",
    "2020": "a página da RSSSF tem 45 dos 55 jogos do Futebol Nacional (D-60; atualizada em 15/3/2020, antes da parada pela pandemia)",
    "2023": "a página da RSSSF tem 40 dos 54 jogos do Futebol Nacional (D-60; só a 1ª fase, atualizada em 20/3/2023)",
    "2025": "a RSSSF Brasil não tem a página (o site estava fora do ar e o Internet Archive não tem cópia); o Futebol Nacional tem 55 jogos com placar",
    "2026": "a RSSSF Brasil não tem a página (o site estava fora do ar e o Internet Archive não tem cópia); o Futebol Nacional tem 55 jogos com placar",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Sul-Mato-Grossense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesfq/) de cada temporada."""
    return f"ms{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Sul-Mato-Grossense"
