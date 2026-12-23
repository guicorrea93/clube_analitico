"""Edições do Campeonato Tocantinense (1ª divisão, `bra-to-1`): temporadas, anos e nomes oficiais.

1993 a 2026, 34 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2, refeita com a RSSSF, com as
recomendações; a conta da Federação Tocantinense, citada pela Wikipédia: "34 profissional (oficial)"; a RSSSF chama de
"Official Championships" de 1993 em diante). Nenhum ano sem campeonato no meio. Ficam de fora as 4 edições amadoras de
1989-1992 (as três fontes dizem que a federação não as reconhece), o "Torneio da Integração do Norte" (anos 1970, ainda
Goiás), a "Tocantins Cup" de 1997 (outro torneio, na mesma página da RSSSF) e 2027 (ainda não jogado). Nenhum título
dividido. Nenhuma edição só com o pódio. 2009, 2024 e 2025 vêm do Futebol Nacional (FUTEBOL_NACIONAL, D-60). Fontes da
lista: RSSSF Brasil (tablessz/tocamp.htm), Futebol Nacional (resumo do Campeonato Tocantinense) e Wikipédia
("Predefinição:Campeões do Campeonato Tocantinense de Futebol").
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "bra-to-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

TEMPORADAS = [str(a) for a in range(1993, 2027)]
NAO_OFICIAIS: dict[str, str] = {}

# edições sem jogos: só campeão e vice (nenhuma no Tocantinense: a RSSSF tem os jogos de 31 edições e o Futebol Nacional
# das outras 3)
SEM_JOGOS: set[str] = set()
FUTEBOL_NACIONAL: dict[str, str] = {
    "2009": "a RSSSF para no fim da 1ª fase (81 placares, 18 deles os 0-3 dados contra o Ipiranga, sem a 2ª fase, as "
            "semifinais e a final); o Futebol Nacional tem 84 jogos e 18 W.O. (D-60)",
    "2024": "a RSSSF só tem a tabela da 1ª fase, sem placares (página atualizada em 14/01/2024, antes do campeonato); o "
            "Futebol Nacional tem 34 jogos (D-60)",
    "2025": "a RSSSF Brasil não tem a página (o site responde 404; a lista de campeões vai até 2024); o Futebol Nacional "
            "tem 34 jogos com placar, de 38 registrados",
}
# título da fase na página do Futebol Nacional -> nome da fase, por temporada (onde a leitura geral não acerta)
FASES_FN: dict[str, dict[str, str]] = {}


def ano_de(temporada: str) -> int:
    return int(temporada[:4])


def liga_de(temporada: str) -> str:
    return temporada[5:] if len(temporada) > 4 else ""


def nome_oficial(temporada: str) -> str:
    return "Campeonato Tocantinense"


def pagina_rsssf(temporada: str) -> str:
    """Página da RSSSF (tablessz/) de cada temporada."""
    return f"to{ano_de(temporada)}.htm"


# edição do ogol escolhida à mão
EDICAO_OGOL: dict[str, int] = {}

# nomes que o importador comum espera
ANOS = TEMPORADAS
NOME_OFICIAL = {t: nome_oficial(t) for t in TEMPORADAS}
NOME_PADRAO = "Campeonato Tocantinense"
