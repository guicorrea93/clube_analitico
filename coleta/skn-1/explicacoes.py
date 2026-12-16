"""Correções e explicações da coleta da 1ª divisão de São Cristóvão e Névis, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2006/07, tabela da fase final: Newtown United com 3 jogos e "2 0 2" (os jogos da página: 2 vitórias e 1 derrota, 5-1)
    ("stkitts07", 187): ("3  2  0  2  5- 1", "3  2  0  1  5- 1", "derrotas da tabela: 2 no lugar de 1 (3 jogos)"),
    # 2010/11: a nota do St Pauls 4-2 St Peters ("abandoned ... result stood") está em quatro linhas, ao lado dos autores
    ("stkitts2011", 228): ("[abandoned at 4-2 in 42'",
                           "[abandoned at 4-2 in 42' as St Peters keeper was sent off but refused to go; result stood]",
                           "nota quebrada em quatro linhas"),
    ("stkitts2011", 229): ("      as St Peters keeper was", "", "pedaço da nota ao lado dos autores"),
    ("stkitts2011", 230): ("      sent off but refused to", "", "pedaço da nota ao lado dos autores"),
    ("stkitts2011", 231): ("go; result stood]", "", "pedaço da nota"),
    # 2008/09: a nota do Newtown United 2-1 Conaree ("abandoned ... result apparently stood") ao lado dos autores e da data
    ("stkitts09", 231): ("[abandoned at 2-1 in 74'",
                         "[abandoned at 2-1 in 74' after attack on referee by Conaree player; result apparently stood]",
                         "nota quebrada em quatro linhas"),
    ("stkitts09", 232): ("      after attack on referee", "", "pedaço da nota ao lado dos autores"),
    ("stkitts09", 233): ("                       by Conaree player;", "", "pedaço da nota ao lado dos autores"),
    ("stkitts09", 234): ("                                          result apparently stood]", "", "pedaço da nota ao lado da data"),
}
# 2019/20: o Super Six e a final foram jogados em novembro e dezembro de 2020 (a temporada parou em março, na pandemia); a
# página dá as datas sem o ano, e o leitor as punha em 2019
for _n in (341, 344, 348, 351, 355, 357, 362, 365, 369, 371, 387, 390):
    CONSERTA_TEXTO[("stkitts2020", _n)] = ("]", ", 2020]", "Super Six e final em 2020 (a data sem o ano ia para 2019)")
CONSERTA_TEXTO[("stkitts2020", 393)] = ("[Dec 19, if necessary]", "[Dec 19, 2020, if necessary]", "final em 2020")
# 2001/02: o turno do Final Four ("Playoffs", "Round 1") vem sem data e herdava a da última rodada da fase de liga
CONSERTA_TEXTO[("stkitts02", 55)] = ("Playoff First Round", "Playoff First Round [date unknown]", "rodada do Final Four sem data")
# 2005/06: a 15ª rodada repete, com a mesma data, os dois jogos da 14ª ("St Paul's United 1-3 St Peter's [inferred; reported
# 0-1]"): a data da 15ª fica desconhecida
CONSERTA_TEXTO[("stkitts06", 156)] = ("[Mar 12]", "[date unknown]", "a 15ª rodada repete a data e os jogos da 14ª")
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1963": ["campeão e vice pela lista da RSSSF; a página (stkitts63) dá também o 3º, Rivals"],
    "1976": ["a classificação é a tabela da página (\"final standings or almost\"; uma tabela com um gol a menos que os "
             "sofridos), sem os jogos; 2 pontos por vitória"],
    "1996": ["a página só tem um jogo da fase final (Newtown 1-1 Cayon); campeão Newtown pela página e pela lista"],
    "1997": ["a página só tem a 1ª rodada (Cayon 5-0 Newtown, \"temporarily awarded to Cayon\"); campeão Newtown"],
    "1999": ["Premier Division interrompida por um furacão; a página só tem alguns resultados da fase de liga (\"only known "
             "results\") e a final em três jogos (St. Paul's United x Garden Hotspurs)"],
    "2000/01": ["2 pontos por vitória; \"Championship Playoff\" é o turno entre os quatro primeiros, e a final é em três jogos; "
                "a Division 1 da página fica de fora"],
    "2001/02": ["os \"Playoffs\" são o turno do Final Four (a 3ª rodada sem placar na página); final em dois jogos",
                f"Cayon Rockets bt Village Superstars e Garden Hotspurs bt Newtown United: {_BT}"],
    "2004/05": [f"1º jogo da final St Peter's bt Village Superstars: {_BT}", "o jogo extra da final (\"Final Playoff\") vem "
                "com \"[0-3?]\" na página: fica o placar de campo (1-2)",
                "St. Paul's United com 13 pontos na tabela (3 V, 6 E: seriam 15) e sem nota na página: o ajuste de -2 fica"],
    "2005/06": ["\"Championship Playoff\" é o turno entre os quatro primeiros; o 3º jogo da final não foi jogado (Village "
                "Superstars já tinha vencido os dois)",
                "a 15ª rodada repete os dois jogos da 14ª com a mesma data (St Paul's x St Peter's \"inferred; reported 0-1\" e "
                "Newtown x Garden Hotspurs): ficam os dois, e a data da 15ª fica desconhecida; a classificação é a tabela"],
    "2006/07": ["a tabela da fase final dá ao Newtown United 3 jogos e \"2 0 2\" (os jogos: 2 vitórias e 1 derrota): consertada",
                "28/03/2007: a página põe o Cayon em dois jogos (St Peters 2-1 Cayon e WAHS x Cayon, abandonado): ficam os dois"],
    "2019/20": ["a temporada parou em março de 2020 (pandemia); o Super Six e a final foram jogados em novembro e dezembro de "
                "2020 (a página dá as datas sem o ano)"],
    "2008/09": ["só a SKNFA Digicel Super League 2009: a Premier League da temporada (sem os clubes rebeldes) foi anulada "
                "depois da eleição da federação, e a \"Continuation of Premier League\" ficou de fora"],
    "2010/11": ["St Pauls 4-2 St Peters, abandonado aos 42' (o goleiro do St Peters, expulso, não quis sair): \"result stood\", "
                "o placar vale"],
    "2011/12": ["a página só tem a tabela da fase de liga, o Final Four e a final: a classificação é a tabela publicada"],
    "2023": ["o playoff de acesso e descenso vem no meio da página (antes do Super Six e da final) e fica de fora"],
    "2025/26": ["pontos tirados na tabela: Village Superstars 2 e St. Paul's United 6 (nota da página)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
