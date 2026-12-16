"""Edições do Campeonato Potiguar (1ª divisão, `bra-rn-1`): temporadas, anos e nomes oficiais.

1919 a 2026, 107 edições (escopo aprovado pelo Guilherme em 16/12/2026; a conta da RSSSF Brasil, do Futebol Nacional e da
Wikipédia). Ficam de fora 1918 (não terminou), 1942 (cancelado pela Segunda Guerra) e 2027 (ainda não jogado). Título
dividido: 1925 (Alecrim e ABC; o Alecrim ganhou em campo e o ABC no tribunal, e a liga não oficializou). Edições sem página
da RSSSF e sem jogos no ogol entram só com campeão e vice (SEM_JOGOS); 1941 e 1945 vêm do Futebol Nacional
(FUTEBOL_NACIONAL, D-60). Fontes da lista: RSSSF Brasil (tablesr/rncamp.htm), Futebol Nacional (resumo do Campeonato
Potiguar) e Wikipédia ("Campeonato Potiguar de Futebol Masculino").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-rn-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1919, 2027) if a != 1942]
NAO_OFICIAIS: dict[str, str] = {}

_SEM_PAGINA = "a RSSSF Brasil não tem a página, o ogol não tem os jogos e o Futebol Nacional não os tem (ou só 1 ou 2)"
# edições sem página da RSSSF e sem jogos no ogol: só campeão e vice (escopo de 16/12/2026)
SEM_JOGOS = {str(a) for a in (*range(1921, 1927), *range(1935, 1939), 1940, 1946)}
# edições cujos jogos vêm do Futebol Nacional (D-60), sem página da RSSSF: temporada -> motivo. Páginas em
# data/coleta/bra-rn-1/futebolnacional/ (coleta/comum/futebol_nacional.py)
FUTEBOL_NACIONAL: dict[str, str] = {
    "1941": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 45 jogos (42 com placar)",
    "1945": "a RSSSF Brasil não tem a página; o Futebol Nacional tem 20 jogos (19 com placar)",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Potiguar"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesr/) de cada temporada."""
    return f"rn{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Potiguar"
