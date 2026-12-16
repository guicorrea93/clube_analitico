"""Edições do Campeonato Gaúcho (1ª divisão, `bra-rs-1`): temporadas, anos e nomes oficiais.

1918 a 2026 (escopo aprovado pelo Guilherme em 25/11/2026). Ficam fora 1923 e 1924, que não foram disputados (a
Revolução de 1923; o ogol marca 1923 e 1924 como "Não Disputada"). 1918 foi suspenso pela gripe espanhola; a FGF
reconheceu em 2021 três campeões honoríficos e a edição entra sem jogos, só com eles (SEM_JOGOS; decisão do Guilherme em
25/11/2026, a mesma das edições sem jogos do Cearense); desde 04/12/2026 é edição não oficial, sem contar título (D-27:
a FGF diz que "não se aplica aos mesmos o título oficial de campeão estadual"; BRARS1-012). Até 1960 o campeonato era por regiões: os campeões das
cidades disputavam os regionais, e os campeões regionais, a fase estadual; entram a fase estadual e as decisões de zona e
região que a página da RSSSF traz, não os campeonatos das cidades. 1930 foi organizado pela FAGET, no lugar da FRGD.
Fontes da lista: RSSSF Brasil (tablesr/rscamp.htm) e ogol (competição "campeonato-gaucho").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-rs-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

NAO_DISPUTADOS = {1923, 1924}
TEMPORADAS = [str(a) for a in range(1918, 2027) if a not in NAO_DISPUTADOS]
# edições sem jogos (entram só com o pódio, importar.PODIO_SEM_JOGOS)
SEM_JOGOS = {"1918"}
# edições não oficiais (coluna oficial = "não" em edicoes.csv: entram com aviso, sem contar título): temporada -> motivo
NAO_OFICIAIS = {"1918": "campeões honoríficos, reconhecidos pela FGF em dez/2021; não é título oficial (D-27, decisão do "
                        "Guilherme em 04/12/2026; BRARS1-012)"}

# edições cujos jogos vêm do Futebol Nacional (D-67, recomendação aceita em 10/12/2026 e o recorte do Guilherme em
# 16/12: só onde faltam fases do próprio campeonato), no lugar da página da RSSSF: temporada -> motivo. Páginas em
# data/coleta/bra-rs-1/futebolnacional/ (coleta/comum/futebol_nacional.py)
FUTEBOL_NACIONAL: dict[str, str] = {
    "1970": "a página da RSSSF tem 190 dos 234 jogos do Futebol Nacional",
    "1978": "a página da RSSSF tem 245 dos 417 jogos do Futebol Nacional (faltam as etapas da 1ª fase)",
    "1979": "a página da RSSSF tem 437 dos 499 jogos do Futebol Nacional (falta o Torneio de Descenso)",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (a leitura geral basta aqui)
FASES_FN: dict[str, dict[str, str]] = {
    "1978": {"Torneio de Descenso": "Torneio de rebaixamento"},
    "1979": {"Torneio Descenso - 1ª Fase": "Torneio de rebaixamento", "Torneio Descenso - Desempate": "Torneio de rebaixamento",
             "Jogo Desempate": "Desempate da vaga"},
}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Gaúcho"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablesr/) de cada temporada."""
    return f"rs{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão (nenhuma por ora: uma edição por ano)
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Gaúcho"
