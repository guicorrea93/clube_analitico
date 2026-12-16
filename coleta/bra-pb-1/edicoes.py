"""Edições do Campeonato Paraibano (1ª divisão, `bra-pb-1`): temporadas, anos e nomes oficiais.

1919 a 2026, 104 edições (escopo aprovado pelo Guilherme em 16/12/2026; a conta da RSSSF Brasil, do Futebol Nacional e da
Wikipédia). Ficam de fora 1908-1918 (não oficiais pela RSSSF), 1922 (Torneio Centenário da Independência, vencido pelo
Pytaguares: a RSSSF diz que não houve campeonato e a Wikipédia diz que não há consenso), 1930 (abandonado pela Revolução
de 1930), 1951 (não realizado), 1985 (não concluído) e 2027 (ainda não jogado). Título dividido: 1975 (Treze, Campinense e
Botafogo; RSSSF e Futebol Nacional). Edições sem página da RSSSF e sem jogos no ogol entram só com campeão e vice
(SEM_JOGOS); 1929 vem do Futebol Nacional (FUTEBOL_NACIONAL, D-60). Fontes da lista: RSSSF Brasil (tablesfq/pbcamp.htm),
Futebol Nacional (resumo do Campeonato Paraibano) e Wikipédia ("Campeonato Paraibano de Futebol Masculino").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-pb-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1919, 2027) if a not in (1922, 1930, 1951, 1985)]
NAO_OFICIAIS: dict[str, str] = {}

_SEM_PAGINA = "a RSSSF Brasil não tem a página, o ogol não tem os jogos e o Futebol Nacional não os tem (ou só 1 ou 2)"
# edições sem página da RSSSF e sem jogos no ogol: só campeão e vice (escopo de 16/12/2026)
SEM_JOGOS = {str(a) for a in (1920, 1921, 1924, 1925, 1926, 1927)}
# edições cujos jogos vêm do Futebol Nacional (D-60), sem página da RSSSF: temporada -> motivo. Páginas em
# data/coleta/bra-pb-1/futebolnacional/ (coleta/comum/futebol_nacional.py)
FUTEBOL_NACIONAL: dict[str, str] = {
    "1929": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 25 jogos (24 com placar)",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Paraibano"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesfq/) de cada temporada."""
    return f"pb{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Paraibano"
