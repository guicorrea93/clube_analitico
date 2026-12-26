"""Correções e explicações da coleta da 1ª divisão da Zâmbia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- OBS_SOCCERWAY: jogo em que o Soccerway traz outra data ou outro mando (fica o da RSSSF, cujas tabelas fecham; a outra
  versão vai na observação do jogo, ZAM1-022): (temporada, "página:linha") -> texto.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # o leitor fica com a 1ª data do cabeçalho; a rodada foi jogada na data nova
    ("zamb00", 35): ("[Mar 11, ppd to Apr 21]", "[Apr 21, ppd from Mar 11]", "rodada 1 adiada de 11/03 para 21/04"),
    ("zamb00", 52): ("[Mar 13, ppd to May 6]", "[May 6, ppd from Mar 13]", "rodada 2 adiada de 13/03 para 06/05"),
    # 1997: "Final Round" (Power 7-0 Indeni) é a última rodada da liga de 16 clubes (30 jogos cada), não uma fase; sem data
    # na página (o jogo herdava 08/11 da rodada 26; ZAM1-009)
    ("zamb97", 62): ("Final Round", "Round 30", "a rodada final (\"Final Round\") da liga de 16 clubes é a 30ª"),
}
_SEM_DATA_FINAL_81 = {"data": None, "nota": "rodada final (\"Final Round\"), sem data na página",
                      "motivo": "jogo da rodada final (\"Final Round\"), sem data na página: não herda o 02/08 do jogo de cima "
                                "(ZAM1-009)"}
_SW_2017 = {"data": "2017-12-02", "nota": "data do Soccerway (a RSSSF não dá a data da rodada 38)",
            "motivo": "rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)"}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1972 (RC5-234): "[Aug 12?]" e o Mufulira Wanderers já joga em 12/08 (1-5 Kabwe Warriors, l.214): sem data
    ("1972", "zamb72:218"): {"data": None,
                             "nota": "data incerta: a página dá \"[Aug 12?]\", e o Mufulira Wanderers já joga em 12/08 "
                                     "(1-5 Kabwe Warriors)",
                             "motivo": "\"[Aug 12?]\" faria o Mufulira Wanderers jogar duas vezes no dia: sem data "
                                       "(RC5-234)"},
    ("1981", "zamb81:18"): _SEM_DATA_FINAL_81,
    ("1981", "zamb81:19"): _SEM_DATA_FINAL_81,
    # 2000, Week 5: o mesmo jogo duas vezes na rodada (9 jogos), o 2º com a grafia "Nchanga Ranches" (ZAM1-011)
    ("2000", "zamb00:104"): {"descartar": True,
                             "motivo": "linha repetida na rodada 5 (\"Green Buffaloes 1-0 Nchanga Ranches\", o mesmo jogo da "
                                       "linha 101): fica de fora (ZAM1-011)"},
    **{("2017", f"zamb2017:{n}"): _SW_2017 for n in (913, 915, 917, 919, 921, 924, 926, 928, 930, 932)},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1999", "zamb99:103"): "tabela do meio da temporada (depois da rodada 18)",
    # (a continuação, zamb99:236, era uma tabela à parte porque a linha que não soma partia a tabela; com o
    # ler_rsssf.FROUXA ela é a mesma tabela da linha 233)
    ("1999", "zamb99:233"): "tabela do meio da temporada (\"Table around this stage\")",
}
# Soccerway x RSSSF (revisão de 16/12, revisao/ZAM1/sw_x_pacote.txt): 42 datas e 3 mandos diferentes
OBS_SOCCERWAY: dict[tuple[str, str], str] = {
    ("2006", "zamb06:337"): "data no Soccerway: 20/07/2006 (fica a da RSSSF)",
    ("2007", "zamb07:536"): "data no Soccerway: 14/10/2007 (fica a da RSSSF)",
    ("2007", "zamb07:542"): "data no Soccerway: 14/10/2007 (fica a da RSSSF)",
    ("2007", "zamb07:544"): "data no Soccerway: 14/10/2007 (fica a da RSSSF)",
    ("2007", "zamb07:539"): "data no Soccerway: 14/10/2007 (fica a da RSSSF)",
    ("2007", "zamb07:531"): "data no Soccerway: 06/10/2007 (fica a da RSSSF)",
    ("2007", "zamb07:464"): "data no Soccerway: 05/09/2007 (fica a da RSSSF)",
    ("2007", "zamb07:462"): "data no Soccerway: 05/09/2007 (fica a da RSSSF)",
    ("2007", "zamb07:467"): "data no Soccerway: 05/09/2007 (fica a da RSSSF)",
    ("2007", "zamb07:466"): "data no Soccerway: 05/09/2007 (fica a da RSSSF)",
    ("2007", "zamb07:465"): "data no Soccerway: 05/09/2007 (fica a da RSSSF)",
    ("2008", "zamb08:437"): "no Soccerway o mandante é o Konkola Blades (fica o mando da RSSSF)",
    ("2008", "zamb08:387"): "data no Soccerway: 13/09/2008 (fica a da RSSSF)",
    ("2009", "zamb09:561"): "data no Soccerway: 15/11/2009 (fica a da RSSSF)",
    ("2009", "zamb09:565"): "data no Soccerway: 15/11/2009 (fica a da RSSSF)",
    ("2009", "zamb09:558"): "data no Soccerway: 15/11/2009 (fica a da RSSSF)",
    ("2009", "zamb09:567"): "data no Soccerway: 15/11/2009 (fica a da RSSSF)",
    ("2009", "zamb09:563"): "data no Soccerway: 15/11/2009 (fica a da RSSSF)",
    ("2009", "zamb09:525"): "data no Soccerway: 18/10/2009 (fica a da RSSSF)",
    ("2009", "zamb09:532"): "data no Soccerway: 18/10/2009 (fica a da RSSSF)",
    ("2009", "zamb09:530"): "data no Soccerway: 18/10/2009 (fica a da RSSSF)",
    ("2009", "zamb09:519"): "data no Soccerway: 18/10/2009 (fica a da RSSSF)",
    ("2009", "zamb09:521"): "data no Soccerway: 18/10/2009 (fica a da RSSSF)",
    ("2009", "zamb09:527"): "data no Soccerway: 18/10/2009 (fica a da RSSSF)",
    ("2009", "zamb09:523"): "data no Soccerway: 18/10/2009 (fica a da RSSSF)",
    ("2009", "zamb09:528"): "data no Soccerway: 18/10/2009 (fica a da RSSSF)",
    ("2010", "zamb2010:581"): "data no Soccerway: 25/10/2010 (fica a da RSSSF)",
    ("2010", "zamb2010:549"): "data no Soccerway: 02/10/2010 (fica a da RSSSF)",
    ("2010", "zamb2010:540"): "data no Soccerway: 02/10/2010 (fica a da RSSSF)",
    ("2010", "zamb2010:419"): "data no Soccerway: 19/08/2010 (fica a da RSSSF)",
    ("2010", "zamb2010:438"): "data no Soccerway: 19/08/2010 (fica a da RSSSF)",
    ("2011", "zamb2011:591"): "data no Soccerway: 05/11/2011 (fica a da RSSSF)",
    ("2011", "zamb2011:506"): "data no Soccerway: 02/10/2011 (fica a da RSSSF)",
    ("2012", "zamb2012:259"): "data no Soccerway: 05/08/2012 (fica a da RSSSF)",
    ("2014", "zamb2014:412"): "data no Soccerway: 11/09/2014 (fica a da RSSSF)",
    ("2014", "zamb2014:393"): "no Soccerway o mandante é o Nakambala Leopards (fica o mando da RSSSF)",
    ("2016", "zamb2016:655"): "data no Soccerway: 02/10/2016 (fica a da RSSSF)",
    ("2016", "zamb2016:654"): "data no Soccerway: 30/09/2016 (fica a da RSSSF)",
    ("2016", "zamb2016:652"): "data no Soccerway: 30/09/2016 (fica a da RSSSF)",
    ("2017", "zamb2017:863"): "data no Soccerway: 18/11/2017 (fica a da RSSSF)",
    ("2017", "zamb2017:824"): "data no Soccerway: 12/11/2017 (fica a da RSSSF)",
    ("2017", "zamb2017:649"): "data no Soccerway: 28/10/2017 (fica a da RSSSF)",
    ("2018", "zamb2018:715"): "data no Soccerway: 05/09/2018 (fica a da RSSSF)",
    ("2019", "zamb2019:487"): "data no Soccerway: 14/04/2019 (fica a da RSSSF)",
    ("2020/21", "zamb2021:797"): "no Soccerway o mandante é o Zesco United (fica o mando da RSSSF)",
}
# observação de uma linha da classificação final: (temporada, clube) -> nota
NOTA_CLASS: dict[tuple[str, str], str] = {
    ("2013", "Red Arrows"): "ordem da RSSSF: 4º com 47 pontos, acima do Zanaco (49), sem nota que explique (ZAM1-025)",
    ("2013", "Zanaco"): "ordem da RSSSF: 5º com 49 pontos, abaixo do Red Arrows (47), sem nota que explique (ZAM1-025)",
}
EXPLICACOES: dict[str, list[str]] = {
    "2006": ["Nkwazi não fecha com a tabela por um gol (27-36 x 28-37); sem terceira fonte (o ogol não tem a liga), os "
             "placares ficam os da página"],
    "2000": ["a tabela final é conferida com os jogos (ZAM1-028): faltam 2 jogos na página (Roan United, Railway Express, "
             "Indeni e Lusaka Tigers com 29) e os outros clubes não fecham por placares; a própria página nota \"[1 more "
             "goal scored than conceded]\" na tabela. Sem terceira fonte (o ogol não tem a liga; o Soccerway começa em "
             "2006), ficam os jogos e a tabela da página; a classificação é a tabela"],
    "2001": ["a tabela final é conferida com os jogos (ZAM1-028): faltam 3 jogos na página (Nkana, Nchanga Rangers, Power "
             "Dynamos, Konkola Blades, Zamsure e Ndola United com 29) e os outros clubes não fecham por placares; a própria "
             "página nota \"1 more loss than win; odd number of draws; 5 more goals scored than conceded\" e que os pontos "
             "dados e tirados não estão claros. Sem terceira fonte, ficam os jogos e a tabela da página; a classificação é "
             "a tabela"],
    "2013": ["a tabela da RSSSF põe o Red Arrows (47 pontos) em 4º e o Zanaco (49) em 5º, sem nota que explique; sem "
             "terceira fonte (a classificação do Soccerway é montada no navegador), fica a ordem da página (ZAM1-025)"],
}
