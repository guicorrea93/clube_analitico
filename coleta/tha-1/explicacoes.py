"""Correções e casos especiais da liga tailandesa, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos com placar, mando, data ou rodada errados: chave (temporada, data na fonte, mandante e visitante
  na fonte) -> {"mandante", "visitante", "gm", "gv", "data", "rodada" (os que mudam), "motivo"}; sem campo a mudar, só a
  observação com a divergência. Vale para os jogos do ogol; com "fonte": "RSSSF", para os da RSSSF.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- TABELA_CORRIGE: números da classificação final que não são os da tabela da RSSSF (o tabelas_publicadas.csv continua
  com a da RSSSF): chave temporada -> {clube: {"gp", "gc", "motivo"}}.
- REBAIXADOS: rebaixados que a tabela da RSSSF não marca: chave temporada -> {clube: motivo}.
- SAIDAS: clubes que saíram da liga sem rebaixamento: chave (temporada, clube) -> nota na classificação.
- SALVOS: salvos pela ampliação da liga, sem a marca de rebaixado (D-319): chave (temporada, clube) -> nota.
- PUNICOES: motivo dos pontos tirados ou dados na tabela: chave (temporada, clube) -> motivo.
- ARTILHEIROS: temporadas em que o artilheiro da lista de campeões da Wikipédia en (campeoes.py) confere com uma 2ª
  fonte (regra D-75): chave temporada -> a 2ª fonte.
- ARTILHEIROS_SEM_EN: temporadas que a lista da en ainda não tem, com duas outras fontes iguais: chave temporada ->
  (lista de {"jogador", "clube", "gols"}, as fontes).
- JOGO_NOVO: jogos que a fonte da temporada não tem, de outra fonte, que fecham a tabela da RSSSF: chave temporada ->
  lista de {"mandante", "visitante", "gm", "gv", "data", "fonte", "fonte_id", "motivo"}.
- TABELA_WIKI: as diferenças de 1 gol entre a tabela da RSSSF e a da Wikipédia en, explicadas: chave temporada -> texto.

Revisão de 16/12/2026 (docs/revisao/tha-1.md): os ids THA1-0xx estão em cada entrada. As fontes novas que a revisão usou
(transfermarkt, Soccerway e Wikipédia th) estão no cache dela (data/cache/revisao/THA1/); as provas citam a página.

Pendências de fonte (25/12/2026), fontes novas (cache fora do git):
- a federação (FAT), site antigo pelo archive.org: fat.or.th/web/tpl1996.php a tpl2007.php (tabela oficial e, em alguns
  anos, o artilheiro; sem os jogos), em data/cache/fat-tha-1/;
- o Soccerway pelo feed da página de resultados ("show more"; feed tr_1_186_hOlyBdW0_<seasonId>_<n>_7_en_1 do
  2020.flashscore.ninja, com o cabeçalho x-fsign da página), com todos os jogos de 2000 em diante, em data/cache/sw-tha-1/;
- o transfermarkt (páginas de rodada, tm_rodadas.py) e o site oficial da Thai League (site_oficial.py).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    # THA1-011: o título "Round 1 [postponed from Feb 26-28]" tem "26-28", que o leitor toma por placar: a linha não vira
    # seção e os 9 jogos da rodada 1 (16/03 e 15/04/2016) ficavam na rodada 4
    ("2016", 1): ("Round 1 [postponed from Feb 26-28]", "Round 1 [postponed]",
                  "a RSSSF (thai2016) dá a rodada 1 adiada de 26-28/02 para 16/03; o leitor lia \"26-28\" como placar"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}

# --- THA1-006: mando invertido nos jogos da RSSSF (o par fica com o mesmo mandante nos dois turnos); o Soccerway
# (int.soccerway.com/thailand/thai-league-1-<temporada>/results/) dá o outro mando na mesma data e com o mesmo placar
_SW = "o Soccerway (thai-league-1-{t}) dá {m} {gm}-{gv} {v} na mesma data; a RSSSF repete o mandante do outro jogo do par (THA1-006)"


def _rsssf_mando(tp: str, data: str, m: str, v: str, gm: int, gv: int, t: str) -> tuple:
    """Entrada de JOGO_CORRIGE para o jogo da RSSSF `m x v` (a RSSSF dá v x m com o placar `gv-gm`)."""
    return (tp, data, v, m), {"fonte": "RSSSF", "mandante": m, "visitante": v, "gm": gm, "gv": gv,
                              "motivo": _SW.format(t=t, m=m, v=v, gm=gm, gv=gv)}


# --- THA1-007 e THA1-008: mando invertido no ogol
_TM = ("o ogol dá o mando trocado (o par fica com o mesmo mandante nos dois turnos); o transfermarkt (gesamtspielplan "
       "THA1, saison_id {s}) dá {m} {gm}-{gv} {v} na mesma data{extra} (THA1-007)")
_SW11 = ("o ogol dá o mando trocado; o Soccerway (thai-league-1-2011) e a matriz de resultados da Wikipédia en (2011 Thai "
         "Premier League) dão {m} {gm}-{gv} {v}{extra} ({id_})")

JOGO_CORRIGE = dict([
    _rsssf_mando("2002/03", "2002-11-12", "Krung Thai Bank", "Port", 1, 1, "2002-2003"),
    _rsssf_mando("2002/03", "2002-11-29", "Bangkok Christian College", "Super Power Samut Prakan", 1, 1, "2002-2003"),
    _rsssf_mando("2002/03", "2003-01-19", "Bangkok Christian College", "Krung Thai Bank", 0, 1, "2002-2003"),
    _rsssf_mando("2002/03", "2003-03-16", "Bangkok Christian College", "Bangkok Bank", 0, 1, "2002-2003"),
    _rsssf_mando("2002/03", "2003-03-22", "Port", "Air Force United", 1, 3, "2002-2003"),
    _rsssf_mando("2002/03", "2003-03-23", "TOT", "BBCU", 2, 2, "2002-2003"),
    _rsssf_mando("2002/03", "2003-05-17", "Thailand Tobacco Monopoly", "Bangkok Christian College", 2, 0, "2002-2003"),
    _rsssf_mando("2003/04", "2004-02-27", "Bangkok United", "Air Force United", 3, 0, "2003-2004"),
    _rsssf_mando("2004/05", "2004-12-03", "Port", "Buriram United", 1, 1, "2004-2005"),
    _rsssf_mando("2006", "2006-06-03", "Thailand Tobacco Monopoly", "Super Power Samut Prakan", 0, 0, "2006"),
    _rsssf_mando("2006", "2006-06-17", "Krung Thai Bank", "Thailand Tobacco Monopoly", 2, 2, "2006"),
])
JOGO_CORRIGE.update({
    ("2020/21", "2020-02-15", "Suphanburi", "Sukhothai"): {
        "mandante": "Sukhothai", "visitante": "Suphanburi", "gm": 1, "gv": 0,
        "motivo": "o ogol dá o Suphanburi mandante nos dois jogos do par (15/02/2020 e 28/03/2021); a RSSSF (thai2020) dá "
                  "Sukhothai 1-0 Suphanburi em 15/02/2020"},
    # 2011 (THA1-007 e THA1-008)
    ("2011", "2011-12-03", "Muangthong United", "Police United"): {
        "mandante": "Police United", "visitante": "Muangthong United", "gm": 0, "gv": 2,
        "motivo": _SW11.format(m="Police United", v="Muangthong United", gm=0, gv=2, extra="", id_="THA1-007")},
    ("2011", "2011-12-17", "Thailand Tobacco Monopoly", "TOT"): {
        "mandante": "TOT", "visitante": "Thailand Tobacco Monopoly", "gm": 2, "gv": 3,
        "motivo": _SW11.format(m="TOT", v="Thailand Tobacco Monopoly", gm=2, gv=3, extra="", id_="THA1-007")},
    ("2011", "2011-12-31", "Muangthong United", "Buriram United"): {
        "mandante": "Buriram United", "visitante": "Muangthong United", "gm": 1, "gv": 0,
        "motivo": _SW11.format(m="Buriram United", v="Muangthong United", gm=1, gv=0, extra="", id_="THA1-007")},
    ("2011", "2011-12-24", "Army United", "Samut Prakan City"): {
        "mandante": "Samut Prakan City", "visitante": "Army United", "gm": 1, "gv": 0,
        "motivo": _SW11.format(m="Samut Prakan City", v="Army United", gm=1, gv=0, extra="", id_="THA1-007")},
    ("2011", "2011-06-04", "Samut Prakan City", "Army United"): {
        "mandante": "Army United", "visitante": "Samut Prakan City", "gm": 3, "gv": 3,
        "motivo": "o ogol dá o mando trocado nos dois jogos do par; a matriz de resultados da Wikipédia en (2011 Thai "
                  "Premier League) dá Army United 3-3 Samut Prakan City, e o Soccerway dá o returno (24/12) com o Samut "
                  "Prakan City mandante (THA1-008)"},
    ("2011", "2011-12-10", "Sisaket", "TOT"): {
        "mandante": "TOT", "visitante": "Sisaket", "gm": 0, "gv": 0,
        "motivo": "o ogol dá Esan United 0-0 TOT (o mando trocado nos dois jogos do par, não o placar); o Soccerway "
                  "(thai-league-1-2011) dá TOT 0-0 Esan United em 10/12 e a matriz da Wikipédia en, TOT 0-0 Esan United; "
                  "antes, a troca de placar pela matriz punha o 2-0 neste jogo (THA1-008)"},
    ("2011", "2011-05-28", "TOT", "Sisaket"): {
        "mandante": "Sisaket", "visitante": "TOT", "gm": 2, "gv": 0,
        "motivo": "o ogol dá TOT 2-0 Esan United (o mando trocado nos dois jogos do par); a matriz de resultados da "
                  "Wikipédia en dá Esan United 2-0 TOT, e o Soccerway dá o returno (10/12) com o TOT mandante; antes, a "
                  "troca de placar pela matriz punha o 0-0 neste jogo (THA1-008)"},
    ("2011", "2012-01-22", "Samut Songkhram", "TOT"): {
        "mandante": "TOT", "visitante": "Samut Songkhram", "gm": 1, "gv": 0, "data": "2012-01-04",
        "motivo": "o ogol dá Samut Songkhram 0-1 TOT em 22/01/2012 (o Samut Songkhram mandante nos dois jogos do par); o "
                  "Soccerway (thai-league-1-2011, rodada 30) dá TOT 1-0 Samut Songkhram em 04/01/2012 e a matriz da "
                  "Wikipédia en, TOT 1-0 Samut Songkhram (o Samut Songkhram 3-1 TOT é o jogo de 15/05); a data é a do "
                  "Soccerway, a única fonte com o mando certo (THA1-008)"},
    ("2012", "2012-10-10", "Police United", "BG Pathum United"): {
        "motivo": "o Soccerway (thai-league-1-2012) dá BG Pathum United 1-3 Police United nesta data, mas dá o BG mandante "
                  "também no 2-0 de 07/04 (feed completo da temporada, os dois jogos do par com o mesmo mandante); o ogol, "
                  "a matriz de resultados da Wikipédia en e a da th (ไทยพรีเมียร์ลีก ฤดูกาล 2555: \"match_POL_BKG=3–1\", "
                  "\"match_BKG_POL=2–0\") dão o Police United mandante neste: fica o do ogol (THA1-007)"},
    # 2014, 2018 e 2019 (THA1-007)
    ("2014", "2014-03-15", "Buriram United", "Police Tero"): {
        "mandante": "Police Tero", "visitante": "Buriram United", "gm": 3, "gv": 2,
        "motivo": _TM.format(s=2013, m="Police Tero", v="Buriram United", gm=3, gv=2, extra=" (a RSSSF também)")},
    ("2014", "2014-03-15", "Sisaket", "Chainat Hornbill"): {
        "mandante": "Chainat Hornbill", "visitante": "Sisaket", "gm": 1, "gv": 1,
        "motivo": _TM.format(s=2013, m="Chainat Hornbill", v="Sisaket", gm=1, gv=1, extra=" (a RSSSF também)")},
    ("2014", "2014-05-31", "Samut Songkhram", "TOT"): {
        "mandante": "TOT", "visitante": "Samut Songkhram", "gm": 1, "gv": 2,
        "motivo": _TM.format(s=2013, m="TOT", v="Samut Songkhram", gm=1, gv=2, extra=" (a RSSSF também)")},
    ("2014", "2014-06-08", "Super Power Samut Prakan", "Air Force United"): {
        "mandante": "Air Force United", "visitante": "Super Power Samut Prakan", "gm": 0, "gv": 0,
        "motivo": _TM.format(s=2013, m="Air Force Central", v="Super Power Samut Prakan", gm=0, gv=0,
                             extra=" (a RSSSF também)")},
    ("2018", "2018-04-08", "Navy", "Muangthong United"): {
        "mandante": "Muangthong United", "visitante": "Navy", "gm": 4, "gv": 0,
        "motivo": _TM.format(s=2017, m="Muangthong United", v="Navy", gm=4, gv=0, extra=" (a RSSSF também)")},
    ("2019", "2019-04-03", "Chiangrai United", "Buriram United"): {
        "mandante": "Buriram United", "visitante": "Chiangrai United", "gm": 0, "gv": 0,
        "motivo": _TM.format(s=2018, m="Buriram United", v="Chiangrai United", gm=0, gv=0,
                             extra=" e o returno (31/07, Chiangrai 4-0 Buriram) com o outro mando; a RSSSF repete o mando do "
                                   "ogol")},
    ("2019", "2019-04-03", "Muangthong United", "Chainat Hornbill"): {
        "mandante": "Chainat Hornbill", "visitante": "Muangthong United", "gm": 3, "gv": 0,
        "motivo": _TM.format(s=2018, m="Chainat Hornbill", v="Muangthong United", gm=3, gv=0,
                             extra=" e o returno (31/07, Muangthong 3-0 Chainat) com o outro mando; a RSSSF repete o mando do "
                                   "ogol")},
    # THA1-009: datas do ogol contra RSSSF + transfermarkt + Soccerway (as três iguais)
    ("2014", "2014-08-30", "PTT Rayong", "Chainat Hornbill"): {
        "data": "2014-08-23",
        "motivo": "o ogol dá 30/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 23/08/2014 "
                  "(THA1-009)"},
    ("2014", "2014-08-31", "Samut Songkhram", "Super Power Samut Prakan"): {
        "data": "2014-08-24",
        "motivo": "o ogol dá 31/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 24/08/2014 "
                  "(THA1-009)"},
    ("2014", "2014-08-31", "Suphanburi", "Sisaket"): {
        "data": "2014-08-24",
        "motivo": "o ogol dá 31/08/2014; a RSSSF (thai2014), o transfermarkt (saison_id 2013) e o Soccerway dão 24/08/2014 "
                  "(THA1-009)"},
    ("2018", "2018-08-08", "Chiangrai United", "Air Force United"): {
        "data": "2018-08-04",
        "motivo": "o ogol dá 08/08/2018 (dia das quartas da FA Cup entre os dois); a RSSSF (thai2018), o transfermarkt "
                  "(saison_id 2017) e o Soccerway dão 04/08/2018 (THA1-009)"},
    ("2020/21", "2020-07-05", "Nakhon Ratchasima", "Ratchaburi Mitr Phol"): {
        "data": "2021-02-10",
        "motivo": "o ogol dá 05/07/2020, no meio da parada da covid (rodada 18); a RSSSF (thai2020), o transfermarkt "
                  "(saison_id 2020) e o Soccerway dão 10/02/2021 (THA1-009)"},
    # THA1-011: rodada do ogol contra a RSSSF e o transfermarkt (as duas iguais)
    ("2019", "2019-06-01", "Sukhothai", "Buriram United"): {
        "rodada": 11, "motivo": "o ogol dá a rodada 13; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 11 (THA1-011)"},
    ("2019", "2019-05-25", "Nakhon Ratchasima", "Port"): {
        "rodada": 12, "motivo": "o ogol dá a rodada 11; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 12 (THA1-011)"},
    ("2019", "2019-05-29", "Muangthong United", "Sukhothai"): {
        "rodada": 13, "motivo": "o ogol dá a rodada 12; a RSSSF (thai2019) e o transfermarkt (saison_id 2018) dão a 13 (THA1-011)"},
})

# THA1-013: 1996/97, só a RSSSF tem os jogos ("known results"); nada muda, fica a nota. Desde a D-228 (25/12/2026) os
# jogos do bloco "23/25- 1-97" ficam sem data no pacote; a chave usa o 1º dia, que só serve por dentro
_JAN97 = ("a RSSSF dá os dois jogos do par em dias seguidos (TOT 1-1 Bangkok Bank em 08/01 e Bangkok Bank 0-0 TOT em "
          "09/01/1997), e o par ainda se encontra na semifinal; um dos dois pode ser de outra competição; nenhuma outra fonte "
          "tem os jogos da fase de liga de 1996/97 (THA1-013)")
_BLOCO = ("a RSSSF dá os jogos de 23 e 25/01/1997 num bloco só (\"23/25- 1-97\"); o {c} tem dois jogos no bloco, um "
          "deles deve ser de 25/01 (THA1-013)")
for _k, _c in ((("1996/97", "1997-01-08", "TOT", "Bangkok Bank"), None), (("1996/97", "1997-01-09", "Bangkok Bank", "TOT"), None),
               (("1996/97", "1997-01-23", "Port", "Rajvithi"), "Port"), (("1996/97", "1997-01-23", "TOT", "Port"), "Port"),
               (("1996/97", "1997-01-23", "Navy", "Police United"), "Navy"),
               (("1996/97", "1997-01-23", "Thai Farmers Bank", "Navy"), "Navy")):
    JOGO_CORRIGE[_k] = {"fonte": "RSSSF", "motivo": _JAN97 if _c is None else _BLOCO.format(c=_c)}

# D-228 (25/12/2026): a RSSSF (thai04) dá o replay do jogo abandonado em 06/03/2004 (0-0 aos 24', falta de luz) só com o
# intervalo "[Mar 7-11?]" ("date replay unknown"); o Soccerway (cache da revisão, data/cache/revisao/THA1/
# sw_2003-2004.html) dá o dia exato, com o mesmo par e o mesmo placar: fica o dia, com a nota (D-245, 26/12/2026)
JOGO_CORRIGE[("2003/04", "2004-03-07", "Thailand Tobacco Monopoly", "Air Force United")] = {
    "fonte": "RSSSF", "data": "2004-03-11",
    "motivo": "data entre 7 e 11/03 (a página dá só o intervalo; dia do Soccerway): a RSSSF dá \"[Mar 7-11?]\" (\"date "
              "replay unknown\") para o replay do jogo abandonado em 06/03; o Soccerway (thai-league-1-2003-2004) dá TTM "
              "Chiangmai 0-0 Air Force Central em 11/03/2004, 20:00 (D-228 e D-245)"}

TABELA_RSSSF = {
    "1996/97": "A tabela da RSSSF não fecha (848 gols marcados e 857 sofridos; a própria RSSSF avisa: \"total GD -5 "
               "(mistake with RTAF?)\"), e a linha do Royal Thai Air Force (14-12-8, 60-50) é igual à do Royal Thai Army; a "
               "Wikipédia en e a th dão ao Air Force 48-35 e ao Singha-Thamrongthai 26-101 (a RSSSF, 26-111), números que "
               "ficam na classificação (TABELA_CORRIGE; THA1-018), mas também não fecham (836 a 832); a th dá ainda "
               "Sinthana 45-53 e Police 51-39 (a RSSSF e a en, 45-45 e 53-39), que ficam como estão (só uma fonte); a "
               "tabela da federação (fat.or.th/web/tpl1996.php, arquivo de 25/02/2008), a fonte da en e da th, dá os "
               "mesmos números da th e também não fecha (834 marcados e 840 sofridos): nenhuma fonte achada fecha a tabela",
    "2001/02": "A RSSSF não tem um dos dois BEC Tero Sasana x Bangkok Bank (só o Bangkok Bank 0-0 BEC Tero Sasana); o que "
               "falta (Police Tero 1-0 Bangkok Bank, 23/06/2001, rodada 1) entra pelo Soccerway (JOGO_NOVO): 132 jogos",
}

# RC5-322 (revisão de 26/12/2026): público com erro de digitação na fonte; (temporada, data, mandante, visitante) ->
# (público, nota). A Wikipédia en (2021–22 Thai League 1, "Attendances by home match played") dá 1,088 neste jogo e o total
# do Port 18.263, que fecha com os outros jogos do Port em casa; o site oficial (id 18902) dá 10888
PUBLICO_CORRIGE = {
    ("2021/22", "2021-11-11", "Port", "Ratchaburi Mitr Phol"): (
        1088, "público da Wikipédia en; o site oficial dá 10888"),
}

# Pendências de fonte (25/12/2026): jogos que faltam na fonte da temporada
JOGO_NOVO = {
    "2001/02": [{
        "mandante": "Police Tero", "visitante": "Bangkok Bank", "gm": 1, "gv": 0, "data": "2001-06-23",
        "fonte": "Soccerway", "fonte_id": "sw:CGlKZGld",
        "motivo": "jogo que a RSSSF não tem, pelo Soccerway (feed da temporada 2001-2002, id CGlKZGld: \"Round 1\", Police "
                  "Tero 1-0 Bangkok Bank em 23/06/2001); com ele a tabela calculada fecha com a da RSSSF nos 12 clubes (o "
                  "Police Tero com 41-11 e o Bangkok Bank com 21-17); o returno (Bangkok Bank 0-0 Police Tero) a RSSSF e o "
                  "Soccerway dão com o outro mando, e a RSSSF tem a rodada 1 no mesmo dia (Air Force 3-0 RBAC)"}],
}

# Pendências de fonte (25/12/2026): as diferenças de 1 gol entre a tabela da RSSSF e a da Wikipédia en são erros da tabela
# da en; a RSSSF fica (a classificação usa a dela)
TABELA_WIKI = {
    "2004/05": "Krung Thai Bank 24-22 na RSSSF e 24-24 na tabela da Wikipédia en: fica o da RSSSF, que os 90 jogos dão e que "
               "a tabela oficial da federação também dá (fat.or.th/web/tpl2005.php, arquivo de 26/02/2008: ธ.กรุงไทย 18 6 7 "
               "5 24 22 25)",
    "2008": "Bangkok United 27-36 na RSSSF e 28-36 na tabela da Wikipédia en: fica o da RSSSF, que os 240 jogos dão e que a "
            "matriz de resultados da própria en também dá (240 placares iguais aos do pacote)",
    "2011": "Chonburi, Port, Navy e Sriracha com 1 ou 2 gols de diferença entre a tabela da RSSSF e a da Wikipédia en: ficam "
            "os da RSSSF, que os 306 jogos dão e que o Soccerway também dá (feed completo da temporada: Chonburi 60-30, Port "
            "33-37, Navy 28-52, Sriracha 33-43); a matriz de resultados da en dá os mesmos números da RSSSF, menos o "
            "Chiangrai United x Navy (3-1 na en, 3-0 na RSSSF, no ogol e no Soccerway)",
    "2016": "Navy 24-40 na RSSSF e 25-40 na tabela da Wikipédia en: fica o da RSSSF, que os 277 jogos dão e que o "
            "transfermarkt (rodadas da saison_id 2015) e a matriz de resultados da en também dão",
}

# THA1-018: a linha do Air Force é a do Army na RSSSF; a en e a th (módulo da tabela, fonte fat.or.th/web/tpl1996.php
# pelo archive.org) dão os mesmos números
_T97 = ("gols da Wikipédia en (1996–97 Thailand Soccer League) e da th (ไทยแลนด์ซอกเกอร์ลีก ฤดูกาล 2539/40): {gp}-{gc}; a "
        "RSSSF dá {r} e admite o erro (\"mistake with RTAF?\"); a tabela não fecha em nenhuma fonte (THA1-018)")
TABELA_CORRIGE = {
    "1996/97": {
        "Air Force United": {"gp": 48, "gc": 35, "motivo": _T97.format(gp=48, gc=35, r="60-50 (a linha do Army)")},
        "Singha-Thamrongthai": {"gp": 26, "gc": 101, "motivo": _T97.format(gp=26, gc=101, r="26-111")},
    },
    # THA1-017, pendência de fonte (25/12/2026): nenhuma fonte dá punição ao Customs; os 17 pontos da RSSSF não fecham com
    # a campanha dela (5-5-20 = 20 pontos)
    "2008": {
        "Customs United": {"pontos": 20, "motivo": "20 pontos (5-5-20, sem punição), como a Wikipédia en (2008 Thailand "
                           "Premier League, tabela sem ajuste: win 5, draw 5, loss 20) e a th (ไทยแลนด์พรีเมียร์ลีก ฤดูกาล 2551: "
                           "\"30 || 5 || 5 || 20 || 18 || 39 || -21 || 20\"); a RSSSF (thai08) dá 17 sem nota nem motivo, e "
                           "os 240 jogos dão 5 vitórias e 5 empates; o 16º lugar não muda"},
    },
}

# THA1-015: rebaixados que a tabela da RSSSF não marca (a Wikipédia en marca todos no infobox, "relegated =", dos
# artigos das temporadas em data/coleta/tha-1/wikipedia/temporadas/; nas outras edições a en e a RSSSF são iguais)
_R97 = ("rebaixado: a liga passou de 18 para 12 clubes; a RSSSF (thai97): \"Another six teams, who failed to make it into "
        "the top 12 elite... will join... a new second tier\"; a Wikipédia en e a th dão os 6 últimos como rebaixados")
REBAIXADOS = {
    "1996/97": {c: _R97 for c in ("Thailand Tobacco Monopoly", "Super Power Samut Prakan", "Bangkok Bank of Commerce",
                                   "Rajvithi", "Krung Thai Bank", "Singha-Thamrongthai")},
    "1997": {"Police United": "rebaixado: perdeu a repescagem para o Osotspa (0-0 e 0-1; Wikipédia th 2540); a en: "
                              "\"relegated = Royal Thai Police, Royal Thai Navy\"",
             "Navy": "rebaixado (último; Wikipédia en: \"relegated = Royal Thai Police, Royal Thai Navy\"; th igual)"},
    "1999": {"Army United": "rebaixado (Wikipédia en: \"relegated = Royal Thai Army, Bangkok Bank of Commerce\"; th igual)"},
    "2001/02": {c: "rebaixado: a liga passou de 12 para 10 clubes (Wikipédia en: \"relegated = Navy, Police, Rattana "
                   "Bundit\"; th igual)" for c in ("Navy", "Police United", "RBAC")},
    "2010": {"Bangkok United": "rebaixado: perdeu a repescagem (Wikipédia en: \"relegated = Bangkok United\")"},
    # D-319 (02/01/2027): caiu em campo e ficou na 1ª divisão pela saída de outro: COM a marca de rebaixado e a nota
    "2015": {"Police Tero": "16º, caiu em campo (D-269) e ficou na 1ª divisão em 2016 pela saída do Saraburi, 14º (RSSSF "
                            "thai2015: \"due to the withdrawal of Saraburi from the 2016 season, BEC Tero Sasana remained at "
                            "the top level\"; Wikipédia en, 2016 Thai League: \"sparing BEC Tero Sasana from relegation\"); "
                            "jogava como BEC Tero Sasana; D-319"},
    "2019": {"Suphanburi": "14º, caiu em campo (D-269) e ficou na 1ª divisão em 2020 pela saída do PTT Rayong, 11º e "
                           "desfeito (RSSSF thai2019: \"PTT Rayong withdraw after the season; because of this, Suphanburi "
                           "remained at the top level\"; Wikipédia en, 2020–21 Thai League 1: \"sparing Suphanburi from "
                           "relegation\"); D-319"},
}

# D-319 (02/01/2027): o salvo pela ampliação da liga, abaixo da linha de corte, fica sem a marca de rebaixado, com a nota:
# chave (temporada, clube) -> nota na classificação
SALVOS = {
    ("2010", "Sisaket"): "14º, abaixo da linha de corte da tabela da RSSSF (thai2010), sem a marca de rebaixado: salvo pela "
                         "ampliação da liga a 18 clubes (\"after the end of the season (sic!) it was decided to extend the "
                         "top level to 18 clubs, thereby saving the bottom-3 from immediate relegation\"), venceu o grupo A "
                         "da repescagem; D-319",
    ("2010", "Army United"): "16º e último, abaixo da linha de corte da tabela da RSSSF (thai2010), sem a marca de "
                             "rebaixado: salvo pela ampliação da liga a 18 clubes (\"thereby saving the bottom-3 from "
                             "immediate relegation\"), venceu o grupo B da repescagem; D-319",
    ("2013", "Samut Songkhram"): "16º, abaixo da linha de corte da tabela da RSSSF (thai2013), sem a marca de rebaixado: "
                                 "salvo pela ampliação da liga (\"Samut Songkhram escaped relegation due to extension top "
                                 "level to 20 clubs\"); D-319",
}

# THA1-016: saídas sem rebaixamento
SAIDAS = {
    ("2000", "Thai Farmers Bank"): "clube desfeito depois da temporada (Wikipédia en, \"Thai Farmers Bank F.C.\": "
                                   "\"dissolved = 2000\"; a en de 2001-02 fala do clube \"que saiu\" antes do BMA)",
    ("2008", "Krung Thai Bank"): "saiu da liga: vendeu a vaga ao Bangkok Glass (BG Pathum United) em janeiro de 2009 "
                                 "(Wikipédia en, \"Krung Thai Bank F.C.\": \"withdrew... after being bought out by Bangkok "
                                 "Glass\"; th: a BGFC Sport \"เทคโอเวอร์\")",
    ("2015", "Saraburi"): "saiu da liga depois da temporada, e o BEC Tero Sasana escapou do rebaixamento (Wikipédia en, "
                          "2016 Thai League: \"14th-placed Saraburi withdrew from the league after the season\")",
    ("2019", "PTT Rayong"): "clube desfeito depois da temporada (Wikipédia en, \"PTT Rayong F.C.\": \"dissolved = 2019\", "
                            "\"PTT Public Company Limited decided to dissolve\")",
}

# THA1-017: motivo das punições
PUNICOES = {
    ("2014", "Muangthong United"): "punição de 9 pontos pela briga das torcidas no jogo com o Port (Wikipédia en, 2014 "
                                   "Thai Premier League: \"Muangthong United and Singhtarua a nine-point deduction following "
                                   "a fight between their fans\")",
    ("2014", "Port"): "punição de 9 pontos pela briga das torcidas no jogo com o Muangthong United (Wikipédia en, 2014 Thai "
                      "Premier League: \"Muangthong United and Singhtarua a nine-point deduction following a fight between "
                      "their fans\")",
}

# THA1-021 (regra D-75: artilheiro só onde duas fontes conferem): o artilheiro e os gols da lista de campeões da Wikipédia
# en (campeoes.py) entram nas temporadas em que a 2ª fonte dá o mesmo jogador com os mesmos gols. Pendências de fonte
# (25/12/2026): entram 1997 (a federação e a lista da th), 2010 e 2011 (a lista da th) e 2025/26 (ARTILHEIROS_SEM_EN)
_TH = "Wikipédia th, artigo da temporada, seção \"ผู้ทำประตูสูงสุด\": "
_THL = "Wikipédia th, artigo ไทยลีก, seção \"ผู้ทำประตูสูงสุดของฤดูกาล\": "
_TMA = "transfermarkt, torschuetzenliste THA1 saison_id {s} (data/cache/tm-tha-1/artilheiros_{s}.html): {n}, {g} gols"
ARTILHEIROS = {
    "1996/97": _TH + "\"21 ประตู\" อัมพร อำพันสุวรรณ (องค์การโทรศัพท์ฯ = TOT)",
    "1997": "federação (fat.or.th/web/tpl1997.php, arquivo de 25/02/2008): \"ดาวซัลโวประจำฤดูกาล วรวุธ ศรีมะฆะ (เทโรศาสน) "
            "จำนวน 17 ประตู\"; e " + _THL + "2540, วรวุฒิ ศรีมะฆะ (บีอีซี เทโรศาสน), 17",
    "2010": _THL + "2553, ลูโดวิด ทาคาม (พัทยา ยูไนเต็ด = Samut Prakan City), 17; o infobox do artigo da temporada "
                   "(ไทยพรีเมียร์ลีก ฤดูกาล 2553) dá o mesmo: \"ลูโดวิค ทาคาม พัทยา ยูไนเต็ด 17 ประตู\"",
    "2011": _THL + "2554, แฟรงค์ โอฮานด์ซา (บุรีรัมย์ พีอีเอ = Buriram United), 19",
    "1998": _TH + "รณชัย สยมชัย (การท่าเรือฯ = Port), \"23 ประตู\"",
    "1999": _TH + "\"13 ประตู\" สุธี สุขสมกิจ (ธนาคารกสิกรไทย = Thai Farmers Bank)",
    "2000": _TH + "\"16 ประตู\" สุธี สุขสมกิจ (ธนาคารกสิกรไทย = Thai Farmers Bank)",
    "2001/02": _TH + "\"12 ประตู\" วรวุฒิ ศรีมะฆะ (บีอีซี เทโรศาสน) e ปิติพงษ์ กุลดิลก (การท่าเรือฯ)",
    "2002/03": _TH + "\"12 ประตู\" ศรายุทธ ชัยคำดี (การท่าเรือฯ = Port)",
    "2003/04": _TH + "วิมล จันทร์คำ (โอสถสภา = Osotspa), \"14 ประตู\"",
    "2004/05": _TH + "\"10 ประตู\" ศรายุทธ ชัยคำดี (การท่าเรือฯ) e ศุภกิจ จินะใจ (การไฟฟ้าส่วนภูมิภาค = PEA)",
    "2006": _TH + "\"12 ประตู\" พิพัฒน์ ต้นกันยา (บีอีซี เทโรศาสน)",
    "2007": _TH + "\"18 ประตู\" เนย์ ฟาเบียโน่ (พนักงานยาสูบ = Thailand Tobacco Monopoly)",
    "2008": _TH + "\"20 ประตู\" อานนท์ สังสระน้อย (บีอีซี เทโรศาสน)",
    "2009": _TH + "อานนท์ สังสระน้อย (บีอีซี เทโรศาสน), 18",
    "2012": _TH + "คลีตัน โอลิเวียรา ซิลวา (บีอีซี เทโรศาสน) e ธีรศิลป์ แดงดา (เอสซีจี เมืองทอง ยูไนเต็ด), 24",
    "2013": _TMA.format(s=2012, n="Carmelo González", g=23),
    "2014": _TMA.format(s=2013, n="Heberty", g=26),
    "2015": _TMA.format(s=2014, n="Diogo", g=33),
    "2016": _TMA.format(s=2015, n="Cleiton Silva", g=27),
    "2017": _TMA.format(s=2016, n="Dragan Boskovic", g=38),
    "2018": _TMA.format(s=2017, n="Diogo", g=34),
    "2019": _TMA.format(s=2018, n="Lonsana Doumbouya", g=20),
    "2020/21": _TMA.format(s=2020, n="Tardeli", g=25),
    "2021/22": _TMA.format(s=2021, n="Hamilton", g=19),
    "2022/23": _TMA.format(s=2022, n="Supachai Chaided", g=19),
    "2023/24": _TMA.format(s=2023, n="Supachai Chaided", g=21),
    "2024/25": _TMA.format(s=2024, n="Bissoli", g=25),
}
# a lista da en (data/coleta/tha-1/wikipedia/en_campeoes.txt) ainda não tem o artilheiro de 2025/26 (temporada acabada em
# maio de 2026): entra o que duas outras fontes dão iguais
ARTILHEIROS_SEM_EN = {
    "2025/26": ([{"jogador": "Guilherme Bissoli", "clube": "Buriram United", "gols": 23}],
                "transfermarkt (soma dos gols das 30 rodadas, tm_rodadas.py: Bissoli, 23) e Wikipédia th (ไทยลีก ฤดูกาล "
                "2568–69, seção \"ผู้ทำประตูสูงสุด\": กีแยร์เม บิสโซลี, บุรีรัมย์ ยูไนเต็ด, 23)"),
}
