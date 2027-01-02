"""Correções e casos especiais da liga chinesa, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência. Quando a data muda, a hora do ogol sai (era a do jogo na data errada).
- NOTA_RSSSF: observação em jogos que vêm da RSSSF: chave (temporada, data, mandante, visitante) -> texto.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- TABELA_CORRIGE: números da classificação que mudam por um placar corrigido: chave (temporada, clube) -> {"gp", "gc",
  "motivo"}; o tabelas_publicadas.csv continua com os números da RSSSF.
- Revisão de 16/12/2026 (docs/revisao/chn-1.md), na classificação: PUNICAO (motivo de cada ajuste de pontos), REBAIXADO
  (queda que a tabela final não marca), READMITIDO (caiu em campo e ficou na liga pela desistência,
  dissolução ou exclusão de outro: COM a marca e a nota; D-319, 02/01/2027, no lugar da D-18 d),
  SAIDA (saiu da liga sem ser pelo rebaixamento), CASSADO (resultados cassados pela CFA em 2013; D-157 A),
  CIDADE_EPOCA (cidade de cada época; D-29 a 1), ORDEM_CORRIGE (empatados fora da ordem do confronto direto).
- ARTILHEIROS: a lista publicada no lugar da soma dos gols com autor, onde duas fontes se conferem (D-75 A; 2023 e 2026
  com a nota da pendência de fonte de 25/12/2026);
  NOME_JOGADOR: duas grafias do mesmo jogador nos autores da RSSSF.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    # revisão de 16/12/2026 (CHN1-010): com a vírgula o leitor não acha o nome e perde o jogo
    ("2002", 1): ("Shanghai Zhongyuan H,    0-1", "Shanghai Zhongyuan H.    0-1",
                  "a RSSSF (china02, rodada 22) escreve \"Shanghai Zhongyuan H,\" com vírgula; sem o conserto falta o "
                  "Shanghai Zhongyuan Huili 0-1 Dalian Shide (15/09/2002), que o Soccerway confirma (Round 22, Beijing "
                  "Renhe 0-1 Dalian Shide) e que a tabela da RSSSF já conta (CHN1-010)"),
}
OGOL_CORRIGE = {
    ("2004", "Beijing Hongdeng"): {"clube": "Beijing Guoan",
                                   "motivo": "o ogol põe o \"Beijing Hongdeng\" na Super League de 2004; quem jogou foi o "
                                             "Beijing Guoan (\"Beijing Hyundai Cars\" na tabela da RSSSF, china04), que falta "
                                             "na edição do ogol"},
}
# revisão de 16/12/2026 (CHN1-015): os dois jogos de 2004 que o ogol já dá com o placar dado (3-0 e 0-3); o placar de
# campo é o do abandono
AWD: dict = {
    ("2004", "Guangzhou City", "Beijing Guoan"): {
        "gm": 3, "gv": 0, "campo": (1, 1),
        "motivo": "abandonado com 1-1 aos 80': o Beijing saiu de campo em protesto contra a arbitragem (RSSSF china04: "
                  "\"Beijing walked off at 1-1 in 80'\"; Wikipédia en 2004 Chinese Super League) (CHN1-015)"},
    ("2004", "Dalian Shide", "Guangzhou City"): {
        "gm": 0, "gv": 3, "campo": (2, 2),
        "motivo": "abandonado com 2-2 aos 85': o Dalian saiu de campo em protesto contra a arbitragem (RSSSF china04: "
                  "\"Dalian walked off at 2-2 in 85'\"; Wikipédia en 2004 Chinese Super League) (CHN1-015)"},
}
# clube excluído com todos os jogos dados contra ele: temporada -> (clube, placar dado a favor do adversário, motivo)
AWD_CLUBE = {
    "2008": ("Wuhan Optics Valley", 3,
             "o Wuhan Guanggu foi excluído da liga depois de brigar com a federação por uma suspensão de 8 jogos do Li "
             "Weifeng; todos os jogos dele, os jogados e os que faltavam, foram dados por 0-3 (RSSSF, china08: \"all their "
             "matches (both those played and those till scheduled) are awarded 0-3 against them\"; tabela 0-0-30, 0-90)"),
}
JOGO_CORRIGE = {
    ("2022", "2022-12-23", "Shanghai Shenhua", "Cangzhou Mighty Lions"): {
        "mandante": "Cangzhou Mighty Lions", "visitante": "Shanghai Shenhua", "gm": 0, "gv": 3,
        "motivo": "o ogol inverte o mando (Shanghai Shenhua 3-0 Cangzhou); a RSSSF (china2022) e a matriz da Wikipédia dão "
                  "Cangzhou 0-3 Shanghai Shenhua, e o Shenhua 1-2 Cangzhou é o outro jogo do par"},
    # revisão de 16/12/2026 (CHN1-011): a RSSSF dá 3-1; o ogol, o transfermarkt e a tabela da Wikipédia zh dão 2-0
    ("1997", "1997-11-30", "Yanbian Funde", "Bayi"): {
        "gm": 2, "gv": 0,
        "motivo": "fica o 2-0 do ogol: o transfermarkt (gesamtspielplan CSL 1996, 30/11/1997 Yanbian 2:0 Bayi) e a tabela "
                  "de 1997 da Wikipédia zh (中国足球甲级A组联赛: Yanbian 22-22, Bayi 21-33) fecham com ele; a RSSSF (china97) "
                  "dá 3-1, e a tabela dela conta o 3-1 (CHN1-011)"},
}
# revisão de 16/12/2026 (CHN1-008): mando invertido no ogol (mesma data e mesmo placar com os lados trocados); a RSSSF
# e o transfermarkt (ou o Soccerway) dão o mando contrário. Regra: com duas fontes contra uma, vale o mando das duas.
_TM = "https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/{}"
for _tp, _d, _m, _v, _g, _h, _nd, _prova in (
        ("2005", "2005-04-30", "Beijing Chengfeng", "Wuhan Optics Valley", 3, 2, None,
         "a RSSSF (china05, rodada 6: Wuhan Huanghelou 3-2 Shanghai International) dá o Wuhan em casa, e o returno "
         "(31/08) o Soccerway confirma com o Shanghai International em casa"),
        ("2005", "2005-08-31", "Wuhan Optics Valley", "Beijing Chengfeng", 0, 0, None,
         "a RSSSF (china05, rodada 19: Shanghai International 0-0 Wuhan) e o Soccerway (31/08/2005 Beijing Renhe 0-0 "
         "Wuhan FC) dão o Shanghai International em casa"),
        ("2005", "2005-05-14", "Sichuan First City", "Beijing Chengfeng", 1, 1, None,
         "a RSSSF (china05, rodada 9: Shanghai International 1-1 Sichuan Guancheng) dá o Shanghai International em casa; o "
         "ogol põe o Sichuan em casa nos dois jogos do par, e o returno (17/09, Sichuan 1-3) o Soccerway confirma com o "
         "Sichuan em casa"),
        ("2007", "2007-03-11", "Shandong Taishan", "Shanghai Shenhua", 1, 0, None,
         "a RSSSF (china07, rodada 2: Shanghai Shenhua 1-0 Shandong Luneng) e o transfermarkt (" + _TM.format(2006) +
         ") dão o Shenhua em casa"),
        ("2007", "2007-03-11", "Zhejiang FC", "Guangzhou City", 3, 2, None,
         "a RSSSF (china07, rodada 2: Changsha Ginde 3-2 Zhejiang) e o transfermarkt (" + _TM.format(2006) +
         ") dão o Changsha Ginde em casa"),
        ("2007", "2007-06-16", "Zhejiang FC", "Dalian Shide", 1, 3, None,
         "a RSSSF (china07, rodada 13: Dalian Shide 1-3 Zhejiang) e o transfermarkt (" + _TM.format(2006) +
         ") dão o Dalian em casa"),
        ("2007", "2007-04-11", "Dalian Shide", "Zhejiang FC", 1, 1, "2007-11-04",
         "a RSSSF (china07, rodada 28 [Nov 4]: Zhejiang 1-1 Dalian) e o transfermarkt (" + _TM.format(2006) +
         ") dão o Zhejiang em casa em 04/11/2007; o ogol troca o dia e o mês (11/04)"),
        ("2009", "2009-06-28", "Guangzhou City", "Shandong Taishan", 1, 1, "2009-06-27",
         "a RSSSF (china09, rodada 13 [Jun 27]: Shandong 1-1 Changsha Ginde) e o transfermarkt (" + _TM.format(2008) +
         ") dão o Shandong em casa em 27/06/2009"),
        ("2009", "2009-10-17", "Shandong Taishan", "Guangzhou City", 1, 1, None,
         "a RSSSF (china09, rodada 28: Changsha 1-1 Shandong) e o transfermarkt (" + _TM.format(2008) +
         ") dão o Changsha Ginde em casa"),
        ("2011", "2011-04-02", "Changchun Yatai", "Henan FC", 0, 1, None,
         "o transfermarkt (" + _TM.format(2010) + ": 02/04/2011 Henan Jianye 0:1 Changchun) dá o Henan em casa, e a "
         "matriz de resultados da Wikipédia en (2011 Chinese Super League) dá Changchun 0-0 Henan, que é o jogo de "
         "10/07; o ogol põe o Changchun em casa nos dois")):
    _c = {"mandante": _v, "visitante": _m, "gm": _g, "gv": _h,
          "motivo": f"mando invertido no ogol ({_m} x {_v}): {_prova} (CHN1-008)"}
    if _nd:
        _c["data"] = _nd
    JOGO_CORRIGE[(_tp, _d, _m, _v)] = _c
# revisão de 16/12/2026 (CHN1-009): data do ogol contra duas fontes que concordam entre si
for _tp, _d, _m, _v, _nd, _prova in (
        ("1996", "1996-09-08", "Shenzhen FC", "Shanghai Shenhua", "1996-09-10",
         "a RSSSF (china96) e o transfermarkt (" + _TM.format(1995) + ") dão 10/09/1996"),
        ("2005", "2005-09-11", "Shenzhen FC", "Dalian Shide", "2005-09-09",
         "a RSSSF (china05, rodada 21) e o Soccerway (Round 21, 09/09/2005) dão 09/09/2005"),
        ("2008", "2008-09-07", "Beijing Guoan", "Dalian Shide", "2008-10-26",
         "a RSSSF (china08, rodada 24) e o transfermarkt (" + _TM.format(2007) + ") dão 26/10/2008; com a data do ogol "
         "o par jogava em dias seguidos (06 e 07/09)"),
        ("2008", "2008-10-19", "Changchun Yatai", "Guangzhou FC", "2008-10-11",
         "a RSSSF (china08, rodada 21) e o transfermarkt (" + _TM.format(2007) + ") dão 11/10/2008; com a data do ogol "
         "os dois clubes jogavam em dias seguidos (18 e 19/10)"),
        ("2008", "2008-10-19", "Chengdu Tiancheng", "Tianjin Jinmen Tiger", "2008-10-11",
         "a RSSSF (china08, rodada 21) e o transfermarkt (" + _TM.format(2007) + ") dão 11/10/2008; com a data do ogol "
         "os dois clubes jogavam em dias seguidos (18 e 19/10)"),
        ("2018", "2018-08-26", "Tianjin Tianhai", "Guizhou FC", "2018-08-24",
         "a RSSSF (china2018, rodada 20) e o transfermarkt (" + _TM.format(2017) + ") dão 24/08/2018"),
        ("2022", "2022-11-09", "Tianjin Jinmen Tiger", "Guangzhou City", "2022-11-30",
         "a RSSSF (china2022, rodada 28) e o transfermarkt (" + _TM.format(2021) + ") dão 30/11/2022; com a data do ogol o "
         "Guangzhou City jogava em dias seguidos (08 e 09/11)"),
        ("2024", "2024-08-25", "Wuhan Three Towns", "Chengdu Rongcheng", "2024-07-20",
         "a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (" + _TM.format(2023) + ") dão 20/07/2024"),
        ("2024", "2024-08-24", "Henan FC", "Zhejiang FC", "2024-07-21",
         "a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (" + _TM.format(2023) + ") dão 21/07/2024"),
        ("2024", "2024-08-24", "Nantong Zhiyun", "Shandong Taishan", "2024-07-21",
         "a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (" + _TM.format(2023) + ") dão 21/07/2024"),
        ("2024", "2024-08-24", "Shenzhen Peng City", "Changchun Yatai", "2024-07-21",
         "a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (" + _TM.format(2023) + ") dão 21/07/2024"),
        ("2024", "2024-08-25", "Beijing Guoan", "Tianjin Jinmen Tiger", "2024-07-21",
         "a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (" + _TM.format(2023) + ") dão 21/07/2024"),
        ("2024", "2024-08-25", "Qingdao West Coast", "Meizhou Hakka", "2024-07-21",
         "a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (" + _TM.format(2023) + ") dão 21/07/2024"),
        ("2024", "2024-07-27", "Shanghai Port", "Qingdao Hainiu", "2024-07-21",
         "a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (" + _TM.format(2023) + ") dão 21/07/2024; com a data "
         "do ogol os dois clubes jogavam em dias seguidos"),
        ("2025", "2025-08-30", "Dalian Yingbo", "Qingdao West Coast", "2025-10-04",
         "o transfermarkt (" + _TM.format(2024) + ") e o Soccerway (Round 23) dão 04/10/2025 (a RSSSF não tem os jogos de "
         "2025)")):
    JOGO_CORRIGE[(_tp, _d, _m, _v)] = {"data": _nd, "motivo": f"data do ogol ({_d}) errada: {_prova} (CHN1-009)"}
# revisão de 16/12/2026 (CHN1-014): 1998 e 1999 o ogol vem sem as datas; nestes 10 a RSSSF tem outro jogo na rodada (a
# lista dela troca clubes: "Chongqing" no lugar do Wuhan nas rodadas 13 e 26, e a rodada 14 repete outros jogos), e a
# data não entrava. O transfermarkt dá a data do jogo, e a RSSSF dá a mesma data para a rodada (o número da rodada é o
# do ogol).
for _m, _v, _rod, _nd in (("Wuhan Optics Valley", "Shandong Taishan", 13, "1999-07-04"),
                          ("Sichuan First City", "Guangzhou City", 14, "1999-07-18"),
                          ("Liaoning Whowin", "Dalian Shide", 14, "1999-07-18"),
                          ("Yanbian Funde", "Guangzhou Matsunichi", 14, "1999-07-18"),
                          ("Shandong Taishan", "Qingdao Hainiu", 14, "1999-07-18"),
                          ("Wuhan Optics Valley", "Chongqing Liangjiang Athletic", 14, "1999-07-18"),
                          ("Beijing Guoan", "Shenzhen FC", 14, "1999-07-18"),
                          ("Tianjin Jinmen Tiger", "Shanghai Shenhua", 14, "1999-07-18"),
                          ("Chongqing Liangjiang Athletic", "Shandong Taishan", 20, "1999-08-29"),
                          ("Shandong Taishan", "Wuhan Optics Valley", 26, "1999-12-05")):
    JOGO_CORRIGE[("1999", None, _m, _v)] = {
        "data": _nd, "motivo": f"o ogol não tem a data; o transfermarkt ({_TM.format(1998)}) dá {_nd[8:]}/{_nd[5:7]}/1999, "
                               f"e a RSSSF (china99) dá a rodada {_rod} na mesma data (CHN1-014)"}
# pendência de fonte de 25/12/2026: o "Chongqing 0-1 Shandong" da rodada 13 da RSSSF é o Wuhan 0-1 Shandong (nome trocado);
# a 3ª fonte, as rodadas do transfermarkt (spieltag CSL 1998, rodadas 13 e 20), dá Wuhan Hongtao 0-1 Shandong em 04/07 e
# Vanguard Huandao (Chongqing) 0-0 Shandong em 29/08, como o ogol e a rodada 20 da RSSSF
JOGO_CORRIGE[("1999", None, "Chongqing Liangjiang Athletic", "Shandong Taishan")]["motivo"] += (
    "; o placar fica 0-0 (ogol, RSSSF rodada 20 e transfermarkt, rodada 20: Vanguard Huandao 0:0 Shandong Luneng); o "
    "Chongqing 0-1 Shandong da rodada 13 da RSSSF é o Wuhan 0-1 Shandong (o transfermarkt dá Wuhan Hongtao 0:1 Shandong "
    "em 04/07/1999)")

NOTA_RSSSF = {
    # revisão de 16/12/2026 (CHN1-010): o revisor sugeriu trocar o mando deste jogo (o par fica com o mesmo mandante duas
    # vezes); a própria RSSSF explica: o Shaanxi não podia jogar em casa
    ("2002", "2002-04-07", "Beijing Chengfeng", "Harbin Guoli"):
        "o Shanghai Zhongyuan Huili (Beijing Chengfeng) jogou em casa os dois jogos do par: a RSSSF (china02) diz "
        "\"Shaanxi banned from staging home matches after round 3\"; fica o mando da RSSSF, o do estádio",
    ("2002", "2002-09-15", "Beijing Chengfeng", "Dalian Shide"):
        "jogo que faltava (a RSSSF escreve \"Shanghai Zhongyuan H,\" com vírgula; explicacoes.CONSERTA_TEXTO); o Soccerway "
        "confirma (Round 22, 15/09/2002, Beijing Renhe 0-1 Dalian Shide) (CHN1-010)",
}

# temporadas em que a tabela da RSSSF conta os jogos dados sem os gols (a conferência conta esses jogos sem gols)
AWD_SEM_GOLS: set = set()
TABELA_RSSSF: dict = {
    "1997": "a tabela da RSSSF conta o Yanbian Funde 3-1 Bayi (Yanbian 23-23, Bayi 22-34); fica o 2-0 do ogol, do "
            "transfermarkt e da tabela da Wikipédia zh, e a classificação usa os gols dela (Yanbian 22-22, Bayi 21-33; "
            "CHN1-011)",
}
TABELA_CORRIGE = {
    ("1997", "Yanbian Funde"): {"gp": 22, "gc": 22,
                                "motivo": "gols com o 2-0 contra o Bayi (a RSSSF conta 3-1 e dá 23-23; Wikipédia zh 22-22; "
                                          "CHN1-011)"},
    ("1997", "Bayi"): {"gp": 21, "gc": 33,
                       "motivo": "gols com o 0-2 contra o Yanbian Funde (a RSSSF conta 1-3 e dá 22-34; Wikipédia zh 21-33; "
                                 "CHN1-011)"},
}

# ---- classificação (revisão de 16/12/2026) ----
_CFA_2026 = ("punição da CFA de 29/01/2026 por manipulação de resultados (\"violation of sports ethics ... improper "
             "transactions\"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; "
             "https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)")
_SALARIO = "salários atrasados (RSSSF china2022: \"points deducted due to unpaid salaries\"; Wikipédia en 2022)"
PUNICAO = {   # (temporada, clube) -> motivo do ajuste de pontos (CHN1-005; 2026: CHN1-001)
    ("2004", "Beijing Guoan"): "punição por sair de campo em protesto contra a arbitragem (Wikipédia en 2004: \"deducted 3 "
                               "points for walking off to protest the refereeing\")",
    ("2004", "Dalian Shide"): "punição por sair de campo em protesto contra a arbitragem (Wikipédia en 2004: \"deducted 6 "
                              "points for walking off to protest the refereeing\")",
    ("2009", "Shenzhen FC"): "punição por jogar com o uniforme errado em casa contra o Shanghai Shenhua, com uma hora de "
                             "atraso, em 30/08/2009 (Wikipédia en 2009)",
    ("2013", "Shanghai Shenhua"): "punição pela manipulação de resultados de 2003 (Wikipédia en 2013: \"deducted 6 points "
                                  "each because of match-fixing scandal in 2003\")",
    ("2013", "Tianjin Jinmen Tiger"): "punição pela manipulação de resultados de 2003 (Wikipédia en 2013: \"deducted 6 "
                                      "points each because of match-fixing scandal in 2003\")",
    ("2022", "Shanghai Shenhua"): "punição de 6 pontos (23/11/2022) por " + _SALARIO,
    ("2022", "Wuhan Yangtze River"): "punições de 3 (05/11/2022) e 6 pontos (23/11/2022) por " + _SALARIO,
    ("2022", "Hebei FC"): "punições de 3 (05/11/2022) e 6 pontos (23/11/2022) por " + _SALARIO,
}
for _c in ("Beijing Guoan", "Henan FC", "Qingdao Hainiu", "Shandong Taishan", "Shanghai Port", "Shanghai Shenhua",
           "Tianjin Jinmen Tiger", "Wuhan Three Towns", "Zhejiang FC"):
    PUNICAO[("2026", _c)] = _CFA_2026

_ZH = "Wikipédia zh 中国足球超级联赛, \"歷屆降級或取消資格的球隊\""
REBAIXADO = {   # (temporada, clube) -> nota; a tabela final da RSSSF não marca a queda (CHN1-002)
    ("2000", "Xiamen Blue Lions"): "rebaixado (RSSSF china00: linha tracejada depois do 12º; Wikipédia zh 2001: "
                                   "\"降级球队: 厦门厦新\")",
    ("2000", "Yanbian Funde"): "rebaixado (RSSSF china00: linha tracejada depois do 12º; Wikipédia zh 2001: \"降级球队: "
                               "吉林敖东\")",
    ("2003", "Bayi"): "rebaixado pela classificação combinada de 2002 e 2003 (RSSSF china03: \"Army August 1st Xiangtan "
                      "... Relegated\"; \"3 teams are relegated to form a 12-team Chinese Super League 2004\")",
    ("2003", "Harbin Guoli"): "rebaixado pela classificação combinada de 2002 e 2003 (RSSSF china03: \"Shaanxi Lijun Guoli "
                              "... Relegated\")",
    ("2021", "Qingdao FC"): "rebaixado: perdeu a repescagem para o Zhejiang (0-1 e 0-0; Wikipédia en 2021, \"Relegation "
                            "play-offs\", status RD) e foi desfeito depois (" + _ZH + ")",
    # achado novo, mesmo caso: as duas quedas de 2009 já estavam marcadas ("Demoted"), sem o motivo
    ("2009", "Chengdu Tiancheng"): "rebaixado pela CFA por manipulação de resultados, não pela posição (7º; RSSSF china09: "
                                   "\"Demoted\"; " + _ZH + ", nota 4: \"被处罚降级\")",
    ("2009", "Guangzhou FC"): "rebaixado pela CFA por manipulação de resultados, não pela posição (9º; RSSSF china09: "
                              "\"Demoted\"; " + _ZH + ", nota 4: \"被处罚降级\")",
}
READMITIDO = {   # (temporada, clube) -> nota; com a marca de rebaixado (D-319; antes sem a marca pela D-18 d, CHN1-003)
    ("2003", "Chongqing Liangjiang Athletic"): "rebaixado em campo (13º da classificação combinada de 2002 e 2003; RSSSF "
                                               "china03), readmitido: comprou o registro do Yunnan Hongta e ficou na Super "
                                               "League de 2004 (RSSSF china04: \"Chongqing Lifan bought out Yunnan Hongta "
                                               "to preserve their place\")",
    ("2009", "Zhejiang FC"): "rebaixado em campo (15º), readmitido: o Chengdu e o Guangzhou foram rebaixados por "
                             "manipulação de resultados (RSSSF china09: \"Hangzhou and Chongqing escaped relegation due to "
                             "the forced demotions of Chengdu and Guangzhou\")",
    ("2009", "Chongqing Liangjiang Athletic"): "rebaixado em campo (16º), readmitido: o Chengdu e o Guangzhou foram "
                                               "rebaixados por manipulação de resultados (RSSSF china09)",
    ("2012", "Shanghai Shenxin"): "rebaixado em campo (15º), readmitido: o Dalian Shide foi desfeito (RSSSF china2012: "
                                  "\"Dalian Shide were disbanded; because of this, Shanghai Shenxin were not relegated\")",
    ("2019", "Shenzhen FC"): "rebaixado em campo (15º), readmitido: o Tianjin Tianhai foi desfeito em maio de 2020 (RSSSF "
                             "china2019: \"saving Shenzhen FC from relegation\")",
    ("2020", "Cangzhou Mighty Lions"): "rebaixado em campo (16º, como Shijiazhuang Ever Bright), readmitido: o Jiangsu "
                                       "Suning foi desfeito em fevereiro de 2021 (RSSSF china2020; Wikipédia en 2021: "
                                       "\"reprieved from relegation ... due to the dissolution of Jiangsu\")",
    ("2021", "Dalian Professional"): "rebaixado em campo (perdeu a repescagem para o Chengdu Rongcheng, 1-1 e 0-1), "
                                     "readmitido: o Chongqing Liangjiang e o Qingdao foram desfeitos (Wikipédia en 2022: "
                                     "\"Dalian Pro were reprieved from relegation after losing the relegation play-off "
                                     "ties\")",
    ("2024", "Meizhou Hakka"): "rebaixado em campo (15º), readmitido: o Cangzhou Mighty Lions foi desfeito (RSSSF "
                               "china2024: \"Meizhou Hakka were reprieved from relegation\")",
}
SAIDA = {   # (temporada, clube) -> nota; saiu da liga sem ser pelo rebaixamento (CHN1-004, CHN1-016)
    ("2003", "Yunnan Hongta"): "saiu da liga: o Chongqing comprou o registro dele para ficar na Super League de 2004 "
                               "(RSSSF china04)",
    ("2005", "Sichuan First City"): "desfeito antes da temporada de 2006 (" + _ZH + ", nota 1: \"因赛季初解散而取消资格\")",
    ("2006", "Shanghai United"): "fundido ao Shanghai Shenhua antes da temporada de 2007 (" + _ZH + ", nota 2: "
                                 "\"因赛季初并入上海申花而取消资格\")",
    ("2007", "Xiamen Blue Lions"): "desfeito depois da temporada (Wikipédia zh 中国足球超级联赛: \"2007赛季降级后解散\")",
    ("2008", "Wuhan Optics Valley"): "excluído da liga no começo de outubro de 2008 (antes da rodada 19), depois de brigar "
                                     "com a federação pela suspensão do Li Weifeng; todos os 30 jogos dados por 0-3 (em "
                                     "campo: 18 jogos, 2-6-10, 10-21; RSSSF china08); não pôde jogar a 2ª divisão ("
                                     + _ZH + ", nota 3)",
    ("2012", "Dalian Shide"): "desfeito depois da temporada (RSSSF china2012: \"Disbanded\"; " + _ZH + ", nota 5)",
    ("2019", "Tianjin Tianhai"): "desfeito em maio de 2020 (RSSSF china2019: \"Dissolved\")",
    ("2020", "Jiangsu FC"): "campeão, desfeito em fevereiro de 2021 (RSSSF china2020; " + _ZH + ", nota 5)",
    ("2021", "Chongqing Liangjiang Athletic"): "desfeito depois da temporada (Wikipédia en 2021: \"Dissolved after "
                                               "season\"; " + _ZH + ", nota 5)",
    ("2022", "Guangzhou City"): "desfeito depois da temporada (RSSSF china2022: \"Dissolved\"; " + _ZH + ", nota 5)",
    ("2022", "Wuhan Yangtze River"): "desfeito depois da temporada (" + _ZH + ", nota 5)",
    ("2022", "Hebei FC"): "desfeito depois da temporada (" + _ZH + ", nota 5)",
    ("2023", "Dalian Professional"): "desfeito depois da temporada (" + _ZH + ", nota 5)",
    ("2023", "Shenzhen FC"): "desfeito depois da temporada (" + _ZH + ", nota 5)",
    ("2024", "Cangzhou Mighty Lions"): "desfeito depois da temporada (RSSSF china2024: \"Cangzhou Mighty Lions were "
                                       "dissolved after the season\"; " + _ZH + ", nota 5)",
}
# D-157 A: posições mantidas, com a nota (CHN1-007)
_CASSA = ("resultados da temporada cassados pela CFA em 18/02/2013 (manipulação de resultados; Wikipédia zh {}: "
          "\"中国足协2013年2月18日收回...全部奖项\"); a posição fica, como na RSSSF e na Wikipédia en")
CASSADO = {
    ("1999", "Guangzhou City"): _CASSA.format("1999年中国足球甲A联赛, o jogo Chongqing x Shenyang \"渝沈之战\""),
    ("1999", "Guangzhou Matsunichi"): _CASSA.format("1999年中国足球甲A联赛, o jogo Chongqing x Shenyang \"渝沈之战\""),
    ("2003", "Sichuan First City"): _CASSA.format("2003年中国足球甲A联赛"),
    ("2003", "Tianjin Jinmen Tiger"): _CASSA.format("2003年中国足球甲A联赛"),
    ("2003", "Harbin Guoli"): _CASSA.format("2003年中国足球甲A联赛"),
}
# D-29 a 1: cidade de cada época (o clubes.csv tem a cidade atual ou a última): clube -> [(de, até, cidade, prova)]
# (CHN1-017)
CIDADE_EPOCA = {
    "Beijing Chengfeng": [(1994, 2005, "Shanghai", "Wikipédia en Beijing_Chengfeng_F.C."),
                          (2006, 2011, "Xi'an", "Wikipédia en Beijing_Chengfeng_F.C.: \"relocate the team to Shaanxi\""),
                          (2012, 2015, "Guiyang", "Wikipédia en Beijing_Chengfeng_F.C.: \"relocated this time to Guizhou\"")],
    "Guangzhou City": [(1986, 2006, "Shenyang", "Wikipédia en Guangzhou_City_F.C."),
                       (2007, 2010, "Changsha", "Wikipédia en Guangzhou_City_F.C.: \"moved to Changsha, Hunan in 2007\"")],
    "Harbin Guoli": [(1996, 2004, "Xi'an", "Wikipédia en Harbin_Guoli_F.C.: \"Founded ... as Shaanxi National Power "
                                           "F.C. in Xi'an\"; RSSSF: \"Shaanxi Guoli\"")],
    "Cangzhou Mighty Lions": [(2014, 2020, "Shijiazhuang", "Wikipédia en Cangzhou_Mighty_Lions_F.C.: \"moved to ... "
                                                           "Shijiazhuang\"; RSSSF: \"Shijiazhuang Yongchang/Ever Bright\"")],
    "Shanghai Shenxin": [(2004, 2011, "Nanchang", "Wikipédia en Shanghai_Shenxin_F.C.: \"After almost eight years in "
                                                  "Nanchang the club would decide to move back to Shanghai at the "
                                                  "beginning of 2012\"")],
    "Hebei FC": [(2016, 2020, "Qinhuangdao", "RSSSF china2016 a china2020: \"Hebei China Fortune (Qinhuangdao)\"")],
}
ORDEM_CORRIGE = {   # temporada -> [(clube que sobe, clube que desce, motivo)] (CHN1-006)
    "2014": [("Zhejiang FC", "Changchun Yatai",
              "empatados com 32 pontos; pelo confronto direto (1º critério da Super League) o Zhejiang fica na frente: "
              "Changchun 2-3 Zhejiang (20/07) e Zhejiang 1-1 Changchun (02/11), 4 pontos a 1; a Wikipédia en (2014 Chinese "
              "Super League) e o transfermarkt também põem o Zhejiang em 12º; a RSSSF inverte")],
}

# ---- artilheiros (D-75 A: só com duas fontes que se conferem; CHN1-012) ----
# temporada -> (lista [(jogador, clube, gols)], fonte); no lugar da soma dos gols com autor (a RSSSF não tem o autor de
# todos os gols e, em 2002, escreve o Tiago de dois jeitos)
ARTILHEIROS = {
    "2001": ([("Hao Haidong", "Dalian Shide", 16)],
             "Wikipédia en 2001 Chinese Jia-A League e Wikipédia zh 2001年中国足球甲级A组联赛 (金靴奖: 郝海东 16); a soma dos "
             "gols com autor da RSSSF dá 15"),
    "2002": ([("Li Jinyu", "Liaoning Whowin", 16)],
             "Wikipédia en 2002 Chinese Jia-A League e Wikipédia zh 2002年中国足球甲级A组联赛 (金靴奖: 李金羽 16); a en dá também "
             "o Tiago (Shenzhen) com 16, mas a zh dá 11 a ele, e os autores da RSSSF (china02) também dão 11 (10 nos "
             "jogos lidos e 1 no Shanghai Shenhua 1-5 Shenzhen de 18/07): com duas fontes, o Tiago tem 11 e fica fora "
             "(pendência de fonte de 25/12/2026; D-75)"),
    "2005": ([("Jelic", "Beijing Guoan", 21)],
             "RSSSF china05 (\"Topscorers: 21 Branko Jelic\") e Wikipédia en 2005 Chinese Super League (21); a soma dos gols "
             "com autor dá 20"),
    "2009": ([("Barcos", "Shenzhen FC", 17), ("Ramirez", "Guangzhou FC", 17)],
             "RSSSF china09 (\"Topscorers: 17 Hernan Barcos, Shenzhen; Luis Ramirez, Guangzhou Pharmaceutical\") e Wikipédia "
             "en 2009 Chinese Super League (17); o Barcos marcou pelos dois clubes, 3 pelo Shanghai Shenhua e 14 pelo "
             "Shenzhen (Wikipédia en e zh: \"Shanghai Shenhua & Shenzhen\")"),
}
# pendência de fonte de 25/12/2026: com os autores do transfermarkt, a soma dá o artilheiro de 2011 a 2026 (menos 2020);
# confere com a caixa da Wikipédia en em todos, menos nestes dois, que ficam com a nota
ARTILHEIROS.update({
    "2023": ([("Léo Souza", "Changchun Yatai", 19)],
             "soma dos gols com autor do transfermarkt (19: 10 pelo Changchun Yatai e 9 pelo Zhejiang FC) e Wikipédia en "
             "2023 Chinese Super League (Leonardo, 19, \"Changchun Yatai / Zhejiang\"): o mesmo jogador, que mudou de "
             "clube no meio da temporada; o clube é o dos 10 gols"),
    "2026": ([("Oscar Taty Maritu", "Yunnan Yukun", 23)],
             "soma dos gols com autor do transfermarkt (23) e Wikipédia zh 2026年中国足球超级联赛 (league topscorer: "
             "奥斯卡·马里图, 23球, 云南玉昆); a caixa da Wikipédia en dá 20 (desatualizada)"),
})
NOME_JOGADOR = {   # (temporada, clube, nome nos autores da RSSSF) -> nome único (CHN1-012)
    ("2002", "Shenzhen FC", "Tiago Jorge Honorio"): "Tiago",
}
