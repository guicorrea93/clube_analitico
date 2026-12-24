"""Correções e explicações da coleta da 1ª divisão de Botswana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # rodada 28 da 2013/14 entre a 27 (05/04) e a 29 (18/04): o mês está errado na página; o Soccerway dá os 8 jogos da
    # "Round 28" em 11 e 12/04/2014, com os mesmos placares (BOT1-005)
    ("bots2014", 401): ("[Mar 11]", "[Apr 11]", "rodada 28 em abril (Soccerway: 11/04/2014), não em março"),
    ("bots2014", 403): ("[Mar 12]", "[Apr 12]", "rodada 28 em abril (Soccerway: 12/04/2014), não em março"),
    # cabeçalhos de data com texto que o leitor comum lia como o 1º dia ou herdava a data de cima (BOT1-006, RC5-083):
    # escritos no formato que ele já lê como "dia desconhecido", com o texto da página na nota dos jogos
    ("bots99", 99): ("[May 16-29;", "[May 16-May 29;", "intervalo de datas (16 a 29/05): o dia de cada jogo não é conhecido"),
    ("bots99", 120): ("[ppd]", "[postponed]", "jogo adiado: a data não é a de cima (e o \"ppd\" não é autor de gol do jogo "
                                              "de cima)"),
    ("bots01", 170): ("[between Feb 26 and Mar 9]", "[between Feb 26-Mar 9]", "intervalo de datas: o dia não é conhecido"),
    ("bots05", 353): ("[inferred, before Jun 28]", "[played before Jun 28; inferred]",
                      "antes de 28/06: o dia não é conhecido (o texto não é autor de gol do jogo de cima)"),
}
# jogos de "Other Matches" (sem data) que repetem um jogo da rodada, com o mesmo resultado: o confronto ficava com 3 jogos
# num turno e returno e o clube com 23 jogos (a tabela dá 22) (BOT1-004)
_REPETE = "jogo de \"Other Matches\" (sem data) que repete o da rodada {r} ({x}): fica o da rodada"
CORRIGE: dict[tuple[str, str], dict] = {
    ("1999/00", "bots00:67"): {"descartar": True, "motivo": _REPETE.format(r=7, x="Comets 0-0 Rollers")},
    ("1999/00", "bots00:68"): {"descartar": True, "motivo": _REPETE.format(r=9, x="Gunners 1-2 Comets [inferred]; o Comets "
                                                                               "manda o 2º jogo em 15/03")},
    ("1999/00", "bots00:56"): {"descartar": True, "motivo": _REPETE.format(r=9, x="BDF XI 1-2 Fighters; a página diz só "
                                                                               "\"Fighters bt BDF [?]\"")},
    # 2011/12 (jogos do ogol): o Soccerway dá os dois jogos da rodada 29 em 03/07/2012; o ogol punha o Mogoditshane x GU
    # em 07/07, o mesmo dia do Mogoditshane x Union Flamengo Santos (BOT1-008)
    ("2011/12", "ogol:2132528"): {"data": "2012-07-03", "motivo": "data do Soccerway (03/07/2012; o ogol dá 07/07, o mesmo "
                                                                  "dia de outro jogo do Mogoditshane)"},
    ("2011/12", "ogol:2132523"): {"data": "2012-07-03", "motivo": "data do Soccerway (03/07/2012; o ogol dá 04/07)"},
    # 2015/16, desempate do título: "[Aug 11, Lobatse Sports Complex]", campo neutro (BOT1-008)
    ("2015/16", "bots2016:477"): {"nota": "campo neutro: Lobatse Sports Complex (Lobatse)",
                                  "motivo": "desempate em campo neutro (bots2016: \"[Aug 11, Lobatse Sports Complex]\")"},
}
# jogos que podem ser repetidos (o confronto tem 3 jogos num turno e returno e nada diz qual sobra): ficam, com a nota
# (BOT1-004). (temporada, "página:linha") -> nota
POSSIVEL_REPETIDO: dict[tuple[str, str], str] = {
    **{("1999/00", f"bots00:{n}"): "jogo possivelmente repetido (a página lista três Mogoditshane Fighters x Extension "
                                   "Gunners)" for n in (53, 239, 259)},
    **{("1999/00", f"bots00:{n}"): "jogo possivelmente repetido (a página lista três FC Satmos x Mochudi Centre Chiefs)"
       for n in (48, 110, 219)},
    ("2001/02", "bots02:161"): "jogo possivelmente repetido (a página lista três Jwaneng Comets x TAFIC)",
    ("2001/02", "bots02:164"): "jogo possivelmente repetido (a página lista três TASC x Township Rollers)",
    ("2004/05", "bots05:295"): "jogo possivelmente repetido (a página lista três Orapa Wanderers x Prisons XI)",
    ("2004/05", "bots05:354"): "jogo possivelmente repetido (a página lista três Township Rollers x Mochudi Centre Chiefs)",
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2011/12": ["os jogos vêm do ogol (a página da RSSSF só traz a tabela final); seis clubes não fecham com a tabela da "
                "RSSSF por 1 a 4 gols (Mochudi Centre Chiefs, BDF XI, Mogoditshane Fighters, Union Flamengo Santos, Great "
                "North Tigers, FC Satmos): placares diferentes entre as duas fontes, sem terceira fonte para dizer qual"],
    "2003": ["\"Tafic lost 2-3\" (rodada 4): a página não diz o adversário, o jogo fica de fora"],
    "2023/24": ["as rodadas 13 e 14 foram boicotadas pela maioria dos clubes: 12 jogos com derrota por 0-0 para os dois "
                "(\"awarded 0-0 loss to both\"), que a tabela conta"],
}
