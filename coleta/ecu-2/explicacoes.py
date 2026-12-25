"""Correções e explicações da coleta da 2ª divisão equatoriana (ecu-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_WIKI = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado)"
EXPLICACOES: dict[str, list[str]] = {
    "1971": [f"4 linhas: {_WIKI}; única fonte com os jogos."],
    "1982 1ª etapa": [f"3 linhas: {_WIKI}; única fonte com os jogos."],
    "1982 2ª etapa": ["A Wikipédia traz 20 jogos da Segunda Etapa (parcial); Manta Sport: 1 gol a mais nos jogos que na tabela."],
    "2000": ["Clausura: a página da RSSSF lista os 90 confrontos, mas 30 sem placar (\"X vs. Y\"): entram os 60 com resultado; "
             "a tabela do Clausura (ecua00:654) conta os 18 jogos de cada clube. A tabela da página dá a cidade entre "
             "colchetes (\"Deportivo [Quevedo]\", \"LDU [Portoviejo]\"): os nomes se resolvem por ela."],
    "2002": ["Universidad Católica e Deportivo Saquisilí: a página tem 37 e 35 jogos (a tabela, 36 e 36): um jogo atribuído ao "
             "clube errado na página; Técnico Universitario e UD Juvenil: um resultado diferente da tabela."],
    "2005 Clausura": ["Delfín e Santa Rita: um resultado (vitória x empate) diferente entre os jogos e a tabela da página."],
    "2009": [f"{_WIKI}; o Atlético Audaz tem \"237\" gols sofridos na tabela da 2ª etapa (erro de digitação de 27). A tabela "
             "da RSSSF fecha com os jogos.",
             "Deportivo Azogues 0-0 Imbabura (28/06/2009, rodada 18, ECU2-005): fica o 0-0 da RSSSF. A lista da Fecha 18 da "
             "Wikipédia em espanhol dá 2-0, mas a matriz de resultados da mesma página dá 0-0, e as duas tabelas publicadas da "
             "primeira etapa (RSSSF e Wikipédia em espanhol: Deportivo Azogues 18 8-3-7 26-21; Imbabura 18 7-6-5 23-22) só fecham "
             "com o 0-0 (com 2-0 seriam 9-2-7 28-21 e 7-5-6 23-24). Conferido 23/12/2026; jornal da época não achado."],
    "2012": [f"Espoli, na tabela da 2ª etapa: {_WIKI}; a outra tabela da página fecha."],
    "2013": [f"UT Cotopaxi x Espoli (um resultado invertido) e Grecia (1 gol): {_WIKI}."],
    "2014": [f"Aucas e UT Cotopaxi, na tabela da 2ª etapa: {_WIKI}; a outra tabela da página fecha."],
    "2015": [f"Tabela da 2ª etapa: {_WIKI} (falta um jogo de Gualaceo e Manta FC); a outra tabela da página fecha."],
    "2017": [f"América de Quito: {_WIKI}."],
    "2018": [f"LDU de Portoviejo e Clan Juvenil: {_WIKI}."],
    "2025": [f"Gualaceo: {_WIKI}."],
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "7. Deportivo Quevedo      36 14  0 24 72-66 42 [*]":
        "ecua05:1383: V+E+D (14+0+24 = 38) diferente de J (36) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}
