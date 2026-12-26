"""Correções e explicações da coleta do campeonato de Essuatíni, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões). De 2004/05 a 2025/26 (menos a
  2011/12, em que os jogos vêm dele) cada edição traz a conferência com o Soccerway, 2ª fonte da pesquisa de pendências
  de fonte de 25/12/2026 (_SW, SW_DIFERENTE): o placar e o mando ficam os da RSSSF.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2003/04: a nota do Young Buffaloes x Green Mamba continua à direita da linha de baixo (o Hub Sundowns x Manzini
    # Wanderers adiado), e o leitor juntava o "ppd Manzini Wanderers" à nota; a nota volta inteira para a linha dela
    ("swaz04", 235): ("[abandoned at 0-0 early in", "[abandoned at 0-0 early in 2nd half due to rain]",
                      "a nota continuava na linha de baixo, ao lado de outro jogo"),
    ("swaz04", 236): ("     2nd half due to rain]", "", "o fim da nota de cima, que voltou para a linha dela"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2002/03: o play-off do título ("Championship Playoff / Manzini Wanderers 1-0 Mhlambanyatsi Rovers") vem sem data,
    # logo depois da última rodada, e herdava a data (8/3) e a rodada (14) dela; fica sem as duas, e o ogol dá a data
    # (1/4/2003)
    ("2002/03", "swaz03:310"): {"data": None, "rodada": None,
                                "motivo": "o play-off do título vem sem data na página (herdava a data e a rodada da "
                                          "última rodada da liga); a data é a do ogol"},
    # 1999/00, rodada 12: "[played later]" e "Leopards 1-0 Swallows", sem data; o jogo é o "Moved Match [Mar 22] Leopards
    # 1-0 Swallows" (o mesmo placar, o único outro Leopards x Swallows com mando do Leopards): sai a linha sem data
    ("1999/00", "swaz00:161"): {"descartar": True,
                                "motivo": "a linha \"[played later]\" da rodada 12 é o mesmo jogo do \"Moved Match [Mar "
                                          "22]\" (Leopards 1-0 Swallows): fica o de data"},
    # 2006/07: "Mbabane Swallows  awd Manzini Sundowns  [awarded 2-0; originally 1-1; Swallows fielded Zimbabwean signing
    # Stanford Ncube, whose work permit states he is at Highlanders]": o 2-0 é a favor do Sundowns (o Swallows escalou o
    # jogador irregular); a tabela conta a vitória do Sundowns por 2-0 (Swallows 24-19, Sundowns 23-18)
    ("2006/07", "swaz07:248"): {"oficial": (0, 2),
                                "motivo": "o \"awarded 2-0\" é a favor do Manzini Sundowns (o Swallows escalou um jogador "
                                          "irregular); a tabela conta 0-2 (placar em campo 1-1)"},
    # 2016/17: "Young Buffaloes  0-1 Green Mamba  [possibly later awarded 0-3]": a tabela conta o 0-1 (Green Mamba 29 gols
    # pró, Young Buffaloes 17 contra)
    ("2016/17", "swaz2017:273"): {"oficial": None,
                                  "motivo": "a nota diz \"possibly later awarded 0-3\", mas a tabela conta o 0-1 de campo"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
_REPORTADA = ("a \"Reported Final Table\" tem erros que a própria página marca (\"[??]\": o Eleven Men in Flight soma 23 "
              "jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a "
              "tabela da página \"based on known and inferred results\", que fecha")
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2002/03", "swaz03:32"): _REPORTADA,
    ("2002/03", "swaz03:41"): _REPORTADA + " (a parte de baixo, separada pela linha que não se lê)",
    ("2002/03", "swaz03:295"): _REPORTADA + " (repetida no fim da liga)",
    ("2002/03", "swaz03:304"): _REPORTADA + " (repetida no fim da liga, a parte de baixo)",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1977": ["A lista da Wikipédia fr diz \"De 1977 à 1979 : Inconnu\"; a RSSSF, a Wikipédia en e a pt dão o Juventus "
             "(Kwaluseni): fica a RSSSF."],
    "1999/00": ["A tabela final da página \"does not fit results\" (a nota da própria RSSSF): a página traz 125 "
                "resultados e um jogo abandonado, dos 132 jogos, e alguns confrontos aparecem duas vezes com o mesmo "
                "mando enquanto outros faltam. As divergências com a tabela ficam, sem terceira fonte (a tabela da "
                "Wikipédia fr é a mesma da RSSSF); a classificação é a tabela final."],
    "2000/01": ["A tabela final (\"according to African Soccer, in November 2001\") não fecha com os 124 jogos que a "
                "página traz (\"records of Swallows, Leopards, Rovers, Pirates (!), Mhlume, Delta and Nkomazi cannot be "
                "reconciled with reported results\"); faltam 8 jogos, 7 deles listados como adiados (\"ppd\") sem o "
                "resultado depois. A tabela da RSSSF com os jogos conhecidos (\"Table:\", linha 277) fecha. A "
                "classificação é a tabela final."],
    "2002/03": ["O Manzini Wanderers e o Mhlambanyatsi Rovers empataram em 45 pontos na tabela informada e decidiram o "
                "título num play-off (Wanderers 1-0); a tabela da RSSSF com os jogos conhecidos e deduzidos dá 45 e "
                "42. Cinco jogos são \"inferred\" (deduzidos da tabela pela RSSSF: Mhlume United x Mbabane Highlanders, "
                "Mhlambanyatsi Rovers x Mbabane Swallows, Mhlume United x Green Mamba, Mhlume United x Umbelebele e "
                "Manzini Wanderers x Green Mamba) e entram como a página põe."],
    "2008/09": ["O \"Manchester United\" da RSSSF (12º e rebaixado) é o \"Mshingishingini\" do Soccerway (os mesmos "
                "jogos): fica o nome da RSSSF, \"Manchester United (Essuatíni)\", sem localidade (pesquisa de 25/12/2026)."],
    "2011/12": ["Os jogos do Soccerway vêm sem rodada (o feed não a dá); a classificação é a tabela final da RSSSF, que "
                "fecha com eles. Em 6 confrontos o Soccerway põe o mesmo mandante nos dois "
                "jogos (Mbabane Swallows x Malanti Chiefs, x Mbabane Highlanders, x Moneni Pirates e x Masibini Red Lions; "
                "Manzini Sundowns x Manzini Wanderers; Manzini Wanderers x Moneni Pirates): o mando desses 12 jogos é "
                "incerto (um dos dois está errado, sem outra fonte para dizer qual) e vai na observação de cada um; a "
                "tabela não depende do mando."],
    "2006/07": ["Mbabane Swallows x Mbabane Highlanders de 6/5/2007: abandonado aos 70' com 1-0 (\"result allowed to "
                "stand\"); a linha de 12/5 (\"remaining 20'; Highlanders dns\") é o resto do mesmo jogo, que não foi "
                "jogado: fica como não jogado, sem valer na tabela."],
    "2014/15": [_INV.format(n="5 jogos", q=" (Young Buffaloes x Manzini Sundowns, nos dois turnos; Moneni Pirates x "
                                         "Mbabane Highlanders; Manzini Sea Birds x Manzini Wanderers; Malanti Chiefs x "
                                         "Young Buffaloes)"),
                "Mbabane Swallows x Mbabane Highlanders (7/12/2014): a RSSSF dá 4-1 (\"abandoned at 4-1 in 83' due to "
                "crowd trouble; match originally awarded to Swallows\", depois um replay mandado e revogado) e o ogol "
                "3-0 (o placar dado); a tabela da RSSSF conta o 4-1: fica a RSSSF.",
                "Green Mamba x RSSC United (RSSSF 12/12/2014, ogol 3/10) e Moneni Pirates x Manzini Sundowns (RSSSF "
                "25/10/2014, ogol 24/1/2015) ficam sem casar: as datas diferem em mais de 10 dias."],
    "2017/18": ["O ogol põe os 7 jogos da rodada de 23/12/2017 em 23/12/2018 (o ano errado), e o Mbabane Highlanders x "
                "Tambuti em 27/9 (a RSSSF: 25/10): ficam sem casar; os placares são os mesmos."],
    "2018/19": ["Quatro jogos do ogol têm outra data, a mais de 10 dias da RSSSF, e ficam sem casar (Matsapha United x "
                "Young Buffaloes, Matsapha United x Royal Leopards, Young Buffaloes x Tambuti e Mbabane Swallows x "
                "Manzini Sundowns, os mesmos placares); o ogol põe o 0-1 do Malanti Chiefs x Green Mamba no dia do "
                "jogo abandonado (25/4; o replay da RSSSF é de 5/5) e não tem o Tambuti x Vovovo de 24/3/2019."],
    "2022/23": [_INV.format(n="2 jogos", q=" (Young Buffaloes x Royal Leopards, nos dois turnos)")],
    "2023/24": ["Nove placares diferentes no ogol, sete deles na última rodada (4 e 5/5/2024); a tabela da RSSSF fecha "
                "com os placares dela: fica a RSSSF."],
    "2024/25": ["O ogol dá 0-0 em 35 jogos de setembro de 2024 a fevereiro de 2025 que a RSSSF tem com outro placar (o "
                "placar não preenchido do ogol, que tem 54 jogos 0-0 na edição); a tabela da RSSSF fecha com os placares "
                "dela: fica a RSSSF.",
                "O ogol tem um Young Buffaloes 0-0 Mbabane Swallows em 6/11/2024, onde a RSSSF tem Young Buffaloes 1-2 "
                "Mbabane Highlanders, e não tem o Young Buffaloes 2-1 Ezulwini United de 5/2/2025: fica a RSSSF."],
    "2025/26": [_INV.format(n="1 jogo", q=" (Royal Leopards x Amawele)"),
                "Ezulwini United x Mbabane Swallows (12/4/2026): a RSSSF dá 0-1 (vitória do Swallows) e o ogol "
                "\"Mbabane Swallows 0-1 Ezulwini United\" (o mando e o vencedor trocados); a tabela da RSSSF fecha: fica "
                "a RSSSF.",
                "Ezulwini United x Royal Leopards (RSSSF 19/11/2025, ogol 29/10) fica sem casar; o ogol não tem o "
                "Rangers 0-1 Tabankulu Celtics de 11/2/2026."],
}

# Soccerway, 2ª fonte da pesquisa de pendências de fonte de 25/12/2026 (o arquivo
# soccerway.com/eswatini/swazi-mtn-premier-league/archive/, de 2004/05 a 2025/26): quase tudo igual à RSSSF; nada muda
# no pacote (o placar e o mando ficam os da RSSSF: as tabelas fecham com eles, e o mando do Soccerway não é confiável)
_SW = ("Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): {o} Fica a "
       "RSSSF (placar e mando; o mando do Soccerway não é confiável).")
SW_DIFERENTE: dict[str, str] = {
    "2004/05": ("um placar diferente: Mbabane Highlanders x Manzini Sundowns de 30/10/2004, 1-1 na RSSSF e 1-0 no "
                "Soccerway (a tabela da RSSSF fecha com o 1-1)."),
    "2005/06": ("Malanti Chiefs x RSSC United de 15/01/2006: o Soccerway troca o mando e o vencedor (RSSSF: Malanti "
                "Chiefs 0-1 RSSC United)."),
    "2012/13": ("um placar diferente: Young Buffaloes x Masibini Red Lions de 20/04/2013, 4-3 na RSSSF e 3-1 no "
                "Soccerway (a tabela da RSSSF fecha com o 4-3)."),
    "2016/17": ("o Young Buffaloes x Green Mamba (RSSSF 0-1 em 20/05/2017, \"possibly later awarded 0-3\") está 0-3 no "
                "Soccerway, em 25/05: apoia a nota de que o jogo foi dado 0-3 depois; a tabela da RSSSF conta o 0-1 de "
                "campo, que fica."),
    "2019/20": ("um placar diferente: Manzini Sea Birds x Young Buffaloes de 25/01/2020, 0-1 na RSSSF (e no ogol) e 1-3 "
                "no Soccerway."),
}
for _a in range(2004, 2026):
    _t = f"{_a}/{(_a + 1) % 100:02d}"
    if _t != "2011/12":   # (2011/12: os jogos vêm do Soccerway)
        EXPLICACOES.setdefault(_t, []).append(_SW.format(o=SW_DIFERENTE.get(_t, "nenhum placar diferente.")))
