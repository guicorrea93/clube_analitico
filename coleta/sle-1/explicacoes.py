"""Correções e explicações da coleta do campeonato nacional de Serra Leoa, edição a edição (entram no relatório).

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
    # 2009/10: "Bo  Rangers  1-1 Gem Stars" (dois espaços no nome): o leitor partia o nome e o mandante virava "Rangers"
    ("sier2010", 235): ("Bo  Rangers", "Bo Rangers", "dois espaços no meio do nome (\"Bo  Rangers\")"),
    # 2019: "[Mar 11|" e "[Mar 12|": a barra no lugar do colchete; a data não era lida e os jogos herdavam a de cima
    ("sier2019", 142): ("[Mar 11|", "[Mar 11]", "\"|\" no lugar do \"]\" no cabeçalho de data"),
    ("sier2019", 144): ("[Mar 12|", "[Mar 12]", "\"|\" no lugar do \"]\" no cabeçalho de data"),
    # 2005: "Championship Final [Aug 7 or 14]": o leitor pegava o dia 7 (sem o colchete, a data do jogo de cima); a final
    # fica sem data, com o texto na nota
    ("sier05", 31): ("Championship Final [Aug 7 or 14]", "Championship Final",
                     "a data da final não é certa (\"[Aug 7 or 14]\"): o jogo fica sem data (CORRIGE)"),
    # 2000/01: a nota do jogo abandonado continua na linha de baixo ("[abandoned at 1-2 at half-time due" e "  to
    # waterlogged pitch]"): a continuação, recuada, não era juntada
    ("sier01", 165): ("[abandoned at 1-2 at half-time due", "[abandoned at 1-2 at half-time due to waterlogged pitch]",
                      "a nota do jogo continua na linha de baixo"),
    ("sier01", 166): ("  to waterlogged pitch]", "", "a continuação da nota vai para a linha de cima"),
    # 2009/10: "[Mohamed Kabia (pen=]": o "=" no lugar do ")" (o autor saía como "Mohamed Kabia (pen=")
    ("sier2010", 126): ("(pen=]", "(pen)]", "\"=\" no lugar do \")\" na marca de pênalti"),
    # 2007/08: "Golden Dragons  lt  Kallon  FC" (dois espaços no nome): o "FC" ia para a nota
    ("sier07", 138): ("Kallon  FC", "Kallon FC", "dois espaços no meio do nome (\"Kallon  FC\")"),
}
_REPETIDO = ("o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, {}); fica o primeiro ({}), numa "
             "liga de turno e returno em que cada clube recebe o outro uma vez")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2005: a final sem data (a página: "[Aug 7 or 14]"); sem o CORRIGE ela herdava a data do jogo de cima (18 de julho)
    ("2005", "sier05:32"): {"data": None, "nota": "data: 7 ou 14 de agosto",
                            "motivo": "a final foi em 7 ou 14 de agosto (\"[Aug 7 or 14]\"): fica sem data"},
    # 2009/10: quatro jogos repetidos, com o mesmo placar, poucos dias depois ou sem data (a página, que só tem parte dos
    # jogos, junta notícias de datas diferentes)
    ("2010", "sier2010:214"): {"descartar": True, "motivo": _REPETIDO.format("1-2, sem data", "linha 116, dezembro de 2009")},
    ("2010", "sier2010:208"): {"descartar": True, "motivo": _REPETIDO.format("1-0, em 17 de março como Kakua Rangers",
                                                                           "linha 196, 12 de março, como Bo Rangers")},
    ("2010", "sier2010:309"): {"descartar": True, "motivo": _REPETIDO.format("0-0, em 16 de maio", "linha 296, 9 de maio")},
    ("2010", "sier2010:313"): {"descartar": True, "motivo": _REPETIDO.format("0-1, em 17 de maio", "linha 303, 14 de maio")},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_ZERO = ("O ogol tem 0-0 em {n} jogos em que a RSSSF tem outro placar (jogos sem o resultado no ogol); a tabela da RSSSF "
         "fecha com os placares da RSSSF: ficam eles.")
EXPLICACOES: dict[str, list[str]] = {
    "1986": ["Campeão divergente: a lista da RSSSF dá o Old Edwardians; a Wikipédia (en, fr e pt) e o ogol dão o Sierra "
             "Fisheries (FC Kallon). Não há página da temporada para desempatar; fica a RSSSF (decisão do Guilherme, "
             "23/12, opção A), que conta 37 títulos com o Old Edwardians."],
    "1995": ["Campeão divergente: a RSSSF e o ogol dão o Ports Authority; a Wikipédia (en, fr e pt) dá o Mighty Blackpool "
             "(que levou a 1995/96, rotulada 1996). Fica a RSSSF (decisão do Guilherme, 23/12, opção A)."],
    "1998": ["A lista da RSSSF (e a Wikipédia e o ogol) dá o Mighty Blackpool; a página da temporada diz \"Champions: East "
             "End Lions (?)\", com a interrogação: fica a lista."],
    "2008": ["A página põe o mesmo mandante nos dois turnos em quatro pares (Mighty Blackpool x FC Kallon, Diamond Stars x "
             "East End Lions, Old Edwardians x Golf Leopards e East End Lions x Mighty Blackpool) e em Wilberforce "
             "Strikers x East End Tigers; sem outra fonte (o ogol não tem a temporada), fica o mando da página."],
    "2010": ["A página (só com parte dos jogos, de notícias) põe o mesmo mandante duas vezes em oito pares, com placares "
             "diferentes (Wilberforce Strikers x Golden Dragons, Ports Authority x East End Lions, Ports Authority x "
             "Wilberforce Strikers, Old Edwardians x Wilberforce Strikers, East End Lions x FC Kallon, Bo Rangers x Old "
             "Edwardians, Bo Rangers x Ports Authority, Kamboi Eagles x East End Lions); sem outra fonte, ficam os dois. "
             "Quatro jogos escritos duas vezes com o mesmo placar saem (CORRIGE)."],
    "2013": ["A tabela da página é a de 22 de setembro: os três jogos de depois (Diamond Stars 1-1 FC Johansen \"[?!]\" e "
             "RSLAF 3-0 FC Kallon em 25 de setembro e Diamond Stars 2-1 RSLAF em 20 de outubro, o jogo do título) não "
             "estão nela; por isso as linhas do RSLAF, do Diamond Stars, do FC Johansen e do FC Kallon têm 1 ou 2 jogos a "
             "menos que a soma. A classificação é a tabela da página, com o campeão em cima e sem vice.",
             "O Diamond Stars x FC Johansen aparece duas vezes com o mesmo mando (0-0 em 22/09 e 1-1 em 25/09, este com "
             "\"[?!]\" na página): ficam os dois."],
    "2019": ["O ogol põe a temporada um ano depois (janeiro a julho de 2020; a RSSSF e a Wikipédia: 2019): as datas do ogol "
             "são lidas com o ano corrigido (outras_fontes.DESLOCA_ANO).",
             "O ogol tem Mighty Blackpool 0-0 RSLAF em 21 de julho; a RSSSF diz que o jogo não foi jogado (\"RSLAF dns\", 26 "
             "de junho, \"apparently not refixtured\") e a tabela conta 23 jogos do Mighty Blackpool: fica a RSSSF.",
             "A página e o ogol põem o East End Lions como mandante nos dois jogos com o Freetown City (0-0 em 21/03 e 4-0 "
             "em 06/07); a tabela fecha com os dois: fica o mando da página."],
    "2021/22": ["O ogol põe o turno (de abril a dezembro de 2021, antes e depois da parada pela Covid-19) em 2022: 75 jogos "
                "com o mesmo dia e mês e o ano 2022; a RSSSF lista os jogos em ordem, de 23 de abril de 2021 a 29 de maio "
                "de 2022 (a liga de 2021 começou depois da Division One de março de 2021, que dava o acesso a ela): fica a "
                "data da RSSSF (ler_rsssf.ANO_SEQUENCIAL). As rodadas \"R1\" e \"R2\" do ogol nesses jogos não valem "
                "(importar.OGOL_SEM_RODADA).",
                "Dois jogos do ogol ficam sem par: Bai Bureh Warriors 3-0 East End Lions e Kallon FC 3-0 Bo Rangers, os "
                "placares dados fora de campo (a RSSSF: abandonados em 0-1 e 2-0, \"awarded 3-0\"), com o ano 2022 no "
                "lugar de 2021.",
                "A página e o ogol põem o mesmo mandante nos dois jogos de Sierra Leone Police x Old Edwardians e de RSLAF "
                "x Sierra Leone Police; a tabela fecha com eles: fica o mando da página."],
    "2023/24": [_ZERO.format(n=4) + " No Diamond Stars x Bhantal (12/11/2023) a RSSSF tem 0-0 e o ogol 1-1; a tabela fecha "
                "com o 0-0."],
    "2024/25": [_ZERO.format(n=11),
                "Seis jogos de abril de 2025 têm no ogol a data marcada antes do adiamento (13 dias antes; em um, 26 dias): "
                "fica a da RSSSF.",
                "O ogol tem Old Edwardians 0-0 Abacha City em 1º de março: é o jogo abandonado com 1-0 aos 77 minutos e "
                "completado no dia seguinte (1-0, \"[remaining 13']\"), que a RSSSF traz nas duas linhas."],
    "2025/26": ["Seis jogos do ogol ficam sem par: os adiados (\"ADI\", sem placar) de 4 e 6 de julho de 2026, que a RSSSF "
                "traz jogados nas datas novas.",
                "Bai Bureh Warriors x Kamboi Eagles (22/11/2025): a RSSSF tem 2-0 e o ogol 2-1; a tabela da RSSSF fecha com o "
                "2-0. O East End Lions x Bullom Stars tem no ogol a data de 4 de julho (adiado) e na RSSSF a de 16 de "
                "julho."],
}
