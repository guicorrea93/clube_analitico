"""Correções e casos especiais da liga malaia, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol ou da RSSSF com placar, mando ou data errados: chave (temporada, data na fonte,
  mandante e visitante na fonte) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a
  mudar, só a observação com a divergência. A data corrigida aqui não é trocada depois pela regra do dia seguinte.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- WIKI_CORRIGE: erros de digitação na tabela da Wikipédia: chave (temporada, clube) -> {campo: valor, "motivo"}.
- LINHA: a situação (rebaixado ou não) e a observação de uma linha da classificação final: chave (temporada, clube) ->
  {"situacao" (quando muda), "observacao", "sem_ajuste" (a diferença de pontos não é punição)}.
- ORDEM: a posição de clubes que a tabela da RSSSF põe fora de ordem: temporada -> {"pos": {clube: posição}, "motivo"}.
- GRAFIA_AUTOR: duas grafias do mesmo jogador nos autores da RSSSF: grafia -> (a que fica, motivo).
- ARTILHEIROS: artilheiros das temporadas sem os autores de todos os gols, onde duas fontes se conferem (D-75).
- EDICAO_OBS: observação de uma edição (temporada -> texto).

Pendências de fonte de 25/12/2026: as fontes novas (transfermarkt por rodada, Wikipédia ms, Soccerway) entram pelo
extras.py, com as conferências; aqui ficam só o artilheiro de 2025/26 (duas fontes) e a nota do de 2023 (o de 2023, pela
Wikipédia en e ms, desde o parecer de 26/12/2026: RC5-324). D-228: os jogos
de rodada com vários dias (1997, 1998 e 1999) ficam sem data (ler_rsssf.intervalo e importar.py).
"""
from __future__ import annotations

CONSERTA_TEXTO = {
    ("1998", 1): ("Semifinals [Mar 25 and 29]\nJohor       0-1 1-1 Olympic 2000\nPenang      4-2 0-1 Kelantan\n", "",
                  "o torneio de classificação para a liga de 1998 (\"Qualifying Tournament 1998\") vem antes da tabela na "
                  "página da RSSSF (malay98): os jogos dele não são da liga"),
    ("1998", 2): ("12.Olympic 2000   22", "12.Olympic-2000   22",
                  "o \"2000\" do nome do Olympic 2000 (a seleção olímpica) era lido como o número de jogos"),
    ("1982", 1): (" 1.Penang  [champions]", " 1.Penang",
                  "a nota \"[champions]\" na linha do Penang (malay82) impedia a leitura da linha"),
    ("1988", 1): (" 7.Johor             16   6  8  2  32-14  36", " 7.Johor             16   6  8  2  32-14  26",
                  "a RSSSF (malay88) dá 36 pontos ao Johor, mas 6 vitórias e 8 empates dão 26, e a linha está entre o "
                  "Sarawak (27) e o Selangor (25): erro de digitação"),
}
_OGOL_2019 = ("na edição de 2019 do ogol (132 jogos) faltam, ante a tabela da RSSSF (malay2019), o PKNS FC e o Petaling "
              "Jaya City, e sobram \"Selangor 2\" e \"PJ Rangers\", com os mesmos jogos")
_OGOL_PBAPP = ("na edição de {t} do ogol falta, ante a tabela da RSSSF (malay{t}), o Penang FC, e sobra \"PBAPP FC\" (clube "
               "da 2ª divisão), com os jogos do Penang")
OGOL_CORRIGE = {
    ("2019", "Selangor 2"): {"clube": "PKNS", "motivo": _OGOL_2019},
    ("2019", "PJ Rangers"): {"clube": "Petaling Jaya City", "motivo": _OGOL_2019},
    ("2021", "PBAPP FC"): {"clube": "Penang", "motivo": _OGOL_PBAPP.format(t="2021")},
    ("2022", "PBAPP FC"): {"clube": "Penang", "motivo": _OGOL_PBAPP.format(t="2022")},
    ("2022", "Sarawak FA"): {"clube": "Sarawak United", "motivo": "na edição de 2022 do ogol falta, ante a tabela da RSSSF "
                             "(malay2022), o Sarawak United, e sobra \"Sarawak FA\", desfeito em 2021, com os jogos dele"},
}
AWD: dict = {}

# revisão de 16/12/2026 (MAS1-007): datas do ogol que são de outro dia. A RSSSF e o transfermarkt (gesamtspielplan
# MYS1, saison_id = ano anterior ao fim da temporada) dão a mesma data, e em 2019 o Soccerway também
# (revisao/MAS1/datas.txt, "PACOTE ERRADO"). Em 3 deles o ogol tem outro placar: a coleta já tinha posto o da RSSSF (a
# tabela fecha com ele), que é também o do transfermarkt; com a data certa, ele entra aqui.
_DATA = "a RSSSF (malay{p}) e o transfermarkt dão {d}; o ogol dá {o}"
_DATA_SW = "a RSSSF (malay{p}), o transfermarkt e o Soccerway dão {d}; o ogol dá {o}"
_PLACAR = ("; o ogol dá {g} nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt ({r}), com o qual a tabela "
           "da RSSSF fecha")
# revisão de 16/12/2026 (MAS1-017): jogos em que a RSSSF tem a data do dia seguinte e o ogol, o transfermarkt e o
# Soccerway (a hora do feed em UTC+8) concordam no dia anterior: fica a data das três
_DATA_3 = ("o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-{a}) dão {d}; a RSSSF (malay{a}) dá {r}: "
           "fica a data das três")
JOGO_CORRIGE: dict = {
    ("2009", "2009-01-03", "Kelantan", "Plus FC"): {
        "data": "2009-05-26", "motivo": _DATA.format(p="09", d="26/05/2009", o="03/01/2009")},
    **{("2010", "2010-07-20", m, v): {"data": "2010-07-17", "motivo": _DATA.format(p="2010", d="17/07/2010 (a rodada "
                                                                                    "inteira)", o="20/07/2010")}
       for m, v in (("Selangor", "Penang"), ("Negeri Sembilan", "Perak"), ("Kuala Lumpur City", "Kelantan"),
                    ("Plus FC", "Kedah Darul Aman"), ("Sri Pahang", "Perlis"), ("Terengganu", "Johor FA"),
                    ("Johor Darul Ta'zim", "T-Team"))},
    ("2017", "2017-01-21", "Kelantan", "Melaka United"): {
        "data": "2017-02-21", "motivo": _DATA.format(p="2017", d="21/02/2017", o="21/01/2017")},
    ("2017", "2017-04-21", "Kelantan", "Johor Darul Ta'zim"): {
        "data": "2017-04-12", "motivo": _DATA.format(p="2017", d="12/04/2017", o="21/04/2017")},
    ("2017", "2017-11-04", "Kedah Darul Aman", "Johor Darul Ta'zim"): {
        "data": "2017-10-28", "gm": 0, "gv": 0,
        "motivo": _DATA.format(p="2017", d="28/10/2017", o="04/11/2017") + _PLACAR.format(g="0-2", r="0-0")},
    ("2018", "2018-03-17", "PKNS", "Kelantan"): {
        "data": "2018-03-09", "gm": 1, "gv": 0,
        "motivo": _DATA.format(p="2018", d="09/03/2018", o="17/03/2018") + _PLACAR.format(g="4-1", r="1-0")},
    ("2019", "2019-04-30", "PKNP", "Perak"): {
        "data": "2019-04-27", "gm": 0, "gv": 4,
        "motivo": _DATA_SW.format(p="2019", d="27/04/2019", o="30/04/2019") + _PLACAR.format(g="0-0", r="0-4")},
    ("2019", "2019-06-16", "Petaling Jaya City", "Perak"): {
        "data": "2019-06-14", "motivo": _DATA_SW.format(p="2019", d="14/06/2019", o="16/06/2019")},
    ("2019", "2019-07-10", "Johor Darul Ta'zim", "Petaling Jaya City"): {
        "data": "2019-07-16", "motivo": _DATA_SW.format(p="2019", d="16/07/2019", o="10/07/2019")},
    ("2017", "2017-05-09", "Sarawak", "Selangor"): {
        "data": "2017-05-09", "motivo": _DATA_3.format(a="2017", d="09/05/2017", r="10/05/2017")},
    ("2017", "2017-05-09", "PKNS", "Kedah Darul Aman"): {
        "data": "2017-05-09", "motivo": _DATA_3.format(a="2017", d="09/05/2017", r="10/05/2017")},
    ("2019", "2019-04-20", "Johor Darul Ta'zim", "PKNS"): {
        "data": "2019-04-20", "motivo": _DATA_3.format(a="2019", d="20/04/2019", r="19/04/2019")},
    # parecer da revisão de 26/12/2026 (MAS1-018): a RSSSF dá o mesmo mandante nos dois jogos destes 4 pares; o arquivo
    # dimos (malaysiafootball-dimos.blogspot.com, Liga Perdana 1997 e 1998, com o estádio) dá o outro mando, com a mesma
    # data e o mesmo placar; com ele cada par fica com um jogo em cada casa
    **{(t, d, m, v): {"mandante": v, "visitante": m, "gm": gv, "gv": gm,
                      "motivo": f"a RSSSF (malay{t[2:]}) dá o {m} em casa nos dois jogos do par; o arquivo dimos dá "
                                f"{v} {gv}-{gm} {m} ({est}), com a mesma data e o mesmo placar"}
       for t, d, m, v, gm, gv, est in (
           ("1997", "1997-08-09", "Brunei FA", "Kelantan", 1, 0, "Stadium Sultan Muhammad IV, Kota Bharu"),
           ("1997", "1997-09-02", "Selangor", "Perak", 1, 2, "Stadium Perak, Ipoh"),
           ("1998", "1998-04-04", "Brunei FA", "Olympic 2000", 0, 0, "Stadium Merdeka, Kuala Lumpur"),
           ("1998", "1998-05-09", "Brunei FA", "Negeri Sembilan", 1, 1, "Stadium Tuanku Abdul Rahman, Paroi"))},
    # revisão de 16/12/2026 (MAS1-006): jogo da RSSSF (a lista de jogos dá 1-1). O Soccerway
    # (https://int.soccerway.com/malaysia/super-league-2001/results/) dá Melaka United 2-1 Kelantan, e com 2-1 o Kelantan
    # (11-5-6, 33-21) e o Melaka (6-4-12, 25-38) fecham com a tabela da própria RSSSF e com a da Wikipédia en
    ("2001", "2001-07-14", "Melaka United", "Kelantan"): {
        "gm": 2, "gv": 1, "motivo": "a lista de jogos da RSSSF (malay01) dá 1-1; o Soccerway dá 2-1, e com ele a tabela da "
                                    "RSSSF e a da Wikipédia en fecham para os dois clubes"},
}
TABELA_RSSSF: dict = {
    "1990": "tabela com os pontos e a ordem da RSSSF (malay90) e as vitórias, empates, derrotas e gols da Wikipédia en; em "
            "1990 a vitória valia 2 pontos (RSSSF, Wikipédia ms e arquivo malaysiafootball-dimos: Selangor 25, Singapore "
            "25); o módulo da Wikipédia somava 3",
}

# revisão de 16/12/2026 (MAS1-008): a Wikipédia en de 1993 (1993 Liga Semi-Pro Divisyen 1) dá ao Perak 3 gols pró
# (gf_PER=3); com 3, a soma dos gols pró da tabela (241) fica 20 abaixo da dos gols contra (261); com 23 as duas fecham.
# A RSSSF (malay93) só tem os pontos.
# revisão de 16/12/2026 (MAS1-022, D-98): na tabela de 1989 da Wikipédia en (e na do próprio arquivo
# malaysiafootball-dimos) o Kelantan tem 26 gols contra, e a soma dos gols contra (203) passa a dos gols pró (202) em 1;
# os 72 jogos do dimos dão 25 ao Kelantan, e com 25 as somas fecham
WIKI_CORRIGE = {
    ("1989", "Kelantan"): {"gc": 25, "motivo": "a Wikipédia en (e a tabela do arquivo malaysiafootball-dimos) dá 26 gols "
                                               "contra ao Kelantan; com 26 a soma dos gols contra (203) passa a dos gols "
                                               "pró (202) em 1, e os 72 jogos do dimos dão 25"},
    ("1993", "Perak"): {"gp": 23, "motivo": "a Wikipédia en dá 3 gols pró ao Perak (erro de digitação): com 23 a soma dos "
                                            "gols pró da tabela (261) fecha com a dos gols contra"},
}

# revisão de 16/12/2026 (MAS1-003, MAS1-004, MAS1-013 e MAS1-009/MAS1-010). D-18: marcar o que a fonte chama de queda,
# com o motivo; o rebaixado em campo e readmitido pela desistência de outro fica COM a marca e a nota (D-319, 02/01/2027,
# no lugar da D-18 d; MAS1-004). As saídas sem queda (desistência,
# licença negada, expulsão) ficam com a nota da fonte.
_R88 = ("a liga se dividiu em duas em 1989: os 9 primeiros de 1988 formaram a Divisyen 1 e os outros foram para a "
        "Divisyen 2 (Wikipédia en, 1989 Liga Semi-Pro Divisyen 1: \"based from nine best performing teams from 1988\"); "
        "a RSSSF (malay88) não marca a queda")
_R03 = ("não ficou no play-off da Super League (7º a 10º; a liga de 2004 teve 8 clubes): {c}; só o Sarawak e o Public "
        "Bank (da 2ª divisão) se classificaram (RSSSF malay03)")
_R12 = "perdeu a repescagem: {c} (RSSSF malay2012: \"{n}\")"
LINHA: dict = {
    **{("1988", c): {"situacao": "rebaixado", "observacao": _R88}
       for c in ("Negeri Sembilan", "Terengganu", "Perak", "Melaka United", "Perlis", "Sabah", "Brunei FA")},
    ("1988", "ATM"): {"situacao": "rebaixado", "observacao": "nome da época: Air Force (a RSSSF chama de \"Air Force\" e o "
                      "arquivo malaysiafootball-dimos de \"ATM\", com os mesmos números; decisão D-96); " + _R88},
    ("1984", "Melaka United"): {"observacao": "na liga de 1985 foi suspenso no meio da temporada e os resultados dele foram "
                                "anulados (RSSSF malay85: \"Malacca suspended during season; results annulled\")"},
    ("1985", "Sabah"): {"observacao": "na liga de 1986 desistiu em 18/03/1986 e os resultados dele foram anulados (arquivo "
                        "malaysiafootball-dimos, Piala Malaysia 1986)"},
    ("1990", "Johor FA"): {"sem_ajuste": True, "observacao": "a RSSSF e o arquivo malaysiafootball-dimos dão 20 pontos; as "
                           "vitórias e empates da Wikipédia en (8-3-7) dão 19: diferença sem explicação nas fontes"},
    ("1992", "Sabah"): {"situacao": "rebaixado", "observacao": "perdeu a repescagem para o Kelantan, da 2ª divisão (2-2 e "
                        "0-3; RSSSF malay92)"},
    ("1994", "Singapore FA"): {"observacao": "deixou a liga malaia depois de 1994: a federação de Singapura saiu e criou a "
                               "S.League (Wikipédia en, 1995 Liga Perdana, com o Straits Times de 17/01/1995)"},
    ("1997", "Johor FA"): {"situacao": "rebaixado", "observacao": "perdeu o torneio de classificação para a liga de 1998 "
                           "(0-1 e 1-1 com o Olympic 2000; RSSSF malay98); a Wikipédia en dá o Johor rebaixado"},
    ("1997", "Kelantan"): {"situacao": "rebaixado", "observacao": "perdeu o torneio de classificação para a liga de 1998 "
                           "(2-4 e 1-0 com o Penang; RSSSF malay98); a Wikipédia en dá o Kelantan rebaixado"},
    ("1999", "Kedah Darul Aman"): {"situacao": "rebaixado", "observacao": "a RSSSF (malay99) não marca a queda; a Wikipédia en "
                                   "(1999 Liga Perdana 1) dá o Kedah rebaixado para a Liga Perdana 2, e ele não está em 2000"},
    ("2002", "NS Chempaka"): {"observacao": "saiu da liga antes de 2003 (RSSSF malay03: \"NS Chempaka pulled out of the "
                              "league\")"},
    ("2003", "Johor Darul Ta'zim"): {"situacao": "rebaixado", "observacao": _R03.format(
        c="eliminou o Kelantan e perdeu a final para o Public Bank nos pênaltis, como Johor FC")},
    ("2003", "Melaka Telekom"): {"situacao": "rebaixado", "observacao": _R03.format(c="perdeu para o Sarawak (1-3 e 0-1)")},
    ("2003", "Kelantan"): {"situacao": "rebaixado", "observacao": _R03.format(c="perdeu para o Johor FC (0-1 e 1-0, 2-4 nos "
                                                                                 "pênaltis)")},
    ("2004", "Sarawak"): {"situacao": "rebaixado", "observacao": "a RSSSF (malay04) não marca a queda; a Wikipédia en e a ms "
                          "(Liga Super Malaysia 2004: \"Diturunkan ke Liga Perdana\") dão o Sarawak rebaixado"},
    ("2004", "Kedah Darul Aman"): {"situacao": "rebaixado", "observacao": "a RSSSF (malay04) não marca a queda; a Wikipédia en "
                                   "e a ms (Liga Super Malaysia 2004: \"Diturunkan ke Liga Perdana\") dão o Kedah rebaixado"},
    ("2005/06", "Selangor MPPJ"): {"observacao": "não se inscreveu para 2006/07, por problemas financeiros (RSSSF malay07: "
                                   "\"failed to register due to financial problems\")"},
    ("2006/07", "Melaka United"): {"situacao": "rebaixado", "observacao": "a RSSSF (malay07) não marca a queda; a Wikipédia en "
                                   "(2006–07 Malaysia Super League) dá o Malacca rebaixado (último), e ele não está em 2007/08"},
    ("2006/07", "Melaka Telekom"): {"observacao": "não entrou na liga de 2007/08 (RSSSF malay08: \"unclear why Melaka "
                                    "Telekom do not enter\")"},
    ("2007/08", "DPMM"): {"observacao": "excluído da liga de 2009 pela suspensão da federação do Brunei; foi jogar a S.League "
                          "de Singapura (RSSSF malay09)"},
    ("2009", "Sri Pahang"): {"observacao": "rebaixado em campo (13º; RSSSF malay09: \"Relegated\"); ficou na liga de 2010 "
                             "pelas desistências do Kuala Muda Naza e do UPB-MyTeam (\"Pahang later reprieved from "
                             "relegation due to withdrawals of Kuala Muda and UPB-MyTeam for 2010\"; D-319)"},
    ("2009", "Kuala Muda Naza"): {"observacao": "desistiu antes de 2010, por decisão da diretoria (RSSSF malay2010)"},
    ("2009", "UPB-MyTeam"): {"observacao": "desistiu antes de 2010, por problemas financeiros (RSSSF malay2010)"},
    ("2010", "Plus FC"): {"observacao": "substituído pelo Harimau Muda A na liga de 2011 (RSSSF malay2011)"},
    ("2011", "Harimau Muda A"): {"observacao": "substituído pelo Lions XII na liga de 2012; foi jogar a S.League de Singapura "
                                "(RSSSF malay2012)"},
    ("2011", "Sri Pahang"): {"situacao": "rebaixado", "observacao": "abaixo da linha de queda da tabela da RSSSF (malay2011, "
                             "que não escreve \"Relegated\"); a Wikipédia en dá o Pahang rebaixado"},
    ("2011", "Perlis"): {"situacao": "rebaixado", "observacao": "abaixo da linha de queda da tabela da RSSSF (malay2011, que "
                         "não escreve \"Relegated\"); a Wikipédia en dá o Perlis rebaixado"},
    ("2012", "Sarawak"): {"situacao": "rebaixado", "observacao": _R12.format(c="0-1 com o Pahang",
                                                                               n="Sabah and Sarawak relegated")},
    ("2012", "Sabah"): {"situacao": "rebaixado", "observacao": _R12.format(c="0-1 com o Kedah", n="Sabah and Sarawak relegated")},
    ("2012", "Kedah Darul Aman"): {"situacao": "rebaixado", "observacao": _R12.format(
        c="2-2 com o Pahang na final, 2-3 nos pênaltis", n="Pahang promoted, Kedah relegated")},
    ("2015", "Lions XII"): {"observacao": "dissolvido depois da temporada (RSSSF malay2015: \"Disbanded\")"},
    ("2015", "ATM"): {"situacao": "rebaixado", "observacao": "perdeu a repescagem para o PBDKT T-Team (1-2, 30/01/2016; RSSSF "
                      "malay2015: \"ATM relegated\"), aberta pela saída do Lions XII"},
    ("2017", "T-Team"): {"observacao": "desistiu para a 2ª divisão ao ser absorvido pelo Terengganu, como Terengganu FC II "
                         "(RSSSF malay2017)"},
    ("2017", "Felda United"): {"observacao": "teve a licença negada para a Super League de 2018 (RSSSF malay2017)"},
    ("2022", "Petaling Jaya City"): {"observacao": "desistiu da liga de 2023 (RSSSF malay2022; em 2022 ninguém caiu, a "
                                     "liga de 2023 seria de 18)"},
    ("2022", "Melaka United"): {"observacao": "teve a licença negada para 2023 (RSSSF malay2022: \"denied a license\")"},
    ("2022", "Sarawak United"): {"observacao": "teve a licença negada para 2023 (RSSSF malay2022: \"denied a license\")"},
    ("2023", "Kelantan"): {"observacao": "expulso da liga de 2024/25: a licença foi negada e o recurso não passou (Wikipédia en, "
                           "2024–25 Malaysia Super League)"},
    ("2023", "Kelantan The Real Warriors"): {"observacao": "nome da época: Kelantan United (decisão D-97)"},
    ("2024/25", "Kelantan The Real Warriors"): {"observacao": "nome da época: Kelantan Darul Naim (RSSSF malay2025: "
                                                "\"Kelantan United FC were renamed Kelantan Darul Naim FC\"; decisão D-97)"},
    ("2024/25", "Perak"): {"observacao": "expulso por problemas financeiros antes de 2025/26 (RSSSF malay2026)"},
    ("2024/25", "Kedah Darul Aman"): {"observacao": "expulso por problemas financeiros antes de 2025/26 (RSSSF malay2026)"},
    ("2024/25", "Sri Pahang"): {"observacao": "desistiu antes de 2025/26 (RSSSF malay2026)"},
    # revisão de 16/12/2026 (MAS1-005): a RSSSF dá "12.PDRM 11 0 2 9 5-29 -1 [-3]"; a Wikipédia ms (Liga Super Malaysia
    # 2020): "PDRM telah ditolak 3 mata oleh FAM atas sebab kelewatan membayar gaji"
    ("2020", "PDRM"): {"observacao": "3 pontos tirados pela FAM por salários atrasados (Wikipédia ms, Liga Super Malaysia "
                       "2020)"},
}

# revisão de 16/12/2026 (MAS1-014): a RSSSF (malay2013) põe o PKNS (28 pontos) acima do Perak (29); a Wikipédia en (2013
# Malaysia Super League) dá Perak 7º e PKNS 8º
# D-259 (regra comum, 29/12/2026): jogo suspenso e completado depois, do minuto em que parou, é um jogo só, com o placar
# final, a data do início e a nota; a data do fim só ordena os jogos (o id não muda) e a hora do ogol, que é a do
# complemento, sai. (temporada, data do fim, mandante, visitante): (data do início, nota)
SUSPENSO = {
    ("2023", "2023-05-14", "Negeri Sembilan", "Kuala Lumpur City"): (
        "2023-03-11", "suspenso em 11/03/2023 e completado em 14/05/2023 (RSSSF malay2023: \"abandoned at 0-0 in first half "
                      "due to inclement weather\" em 11/03 e \"2-1 [remaining time]\" em 14/05)"),
    ("2024/25", "2025-03-04", "Sri Pahang", "Kuching City"): (
        "2024-11-02", "suspenso em 02/11/2024 e completado em 04/03/2025 (RSSSF malay2025: \"abandoned at 0-1 in 31' due to "
                      "heavy rain\" em 02/11 e \"0-2 [remaining 59']\" em 04/03; a hora do ogol, 22:00, é a do complemento)"),
    ("2024/25", "2025-03-12", "Kuching City", "Kedah Darul Aman"): (
        "2025-01-24", "suspenso em 24/01/2025 e completado em 12/03/2025 (RSSSF malay2025: \"abandoned at 0-0 in 16' due to "
                      "heavy rain\" em 24/01 e \"3-0 [remaining 74']\" em 12/03; a hora do ogol, 21:15, é a do complemento)"),
}

ORDEM = {
    "2013": {"pos": {"Perak": 7, "PKNS": 8}, "motivo": "Perak 7º e PKNS 8º, pelos pontos (29 e 28) e pela Wikipédia en; a "
                                                       "RSSSF inverte os dois"},
}

# revisão de 16/12/2026 (MAS1-011): o gol do minuto 71 de Pahang 4-2 Sabah (2004, rodada 2) está como "Indra Putra
# Mahayudin" na RSSSF (malay04); os outros 14 dele, como "Indra Putra Mahayuddin" (a grafia da Wikipédia en). A Wikipédia
# ms (Liga Super Malaysia, Penjaring Terbanyak) dá "2004 Indra Putra, Pahang, 15"
GRAFIA_AUTOR = {
    "Indra Putra Mahayudin": ("Indra Putra Mahayuddin", "a mesma pessoa com um \"d\" a menos (RSSSF malay04)"),
}

# revisão de 16/12/2026 (MAS1-021): artilheiros onde a RSSSF e a Wikipédia ms (Liga Super Malaysia, "Penjaring
# Terbanyak": https://ms.wikipedia.org/wiki/Liga_Super_Malaysia) dão o mesmo jogador com o mesmo número de gols (D-75)
_ART = "RSSSF (malay{p}) e Wikipédia ms (Liga Super Malaysia, Penjaring Terbanyak)"
_TM = "transfermarkt (torschuetzenliste MYS1, saison_id {s}) e Wikipédia ms (Liga Super Malaysia, Penjaring Terbanyak)"
ARTILHEIROS = [
    {"temporada": "1994", "jogador": "Hashim Mustapha", "clube": "Kelantan", "gols": 25, "fonte": _ART.format(p="94")},
    {"temporada": "1995", "jogador": "Scott Ollerenshaw", "clube": "Sabah", "gols": 22, "fonte": _ART.format(p="95")},
    {"temporada": "1997", "jogador": "Laszlo Repasi", "clube": "Perak", "gols": 19, "fonte": _ART.format(p="97")},
    {"temporada": "1999", "jogador": "Azman Adnan", "clube": "Penang", "gols": 13, "fonte": _ART.format(p="99")},
    {"temporada": "2024/25", "jogador": "Bergson da Silva", "clube": "Johor Darul Ta'zim", "gols": 32,
     "fonte": _ART.format(p="2025")},
    # o transfermarkt (torschuetzenliste MYS1, saison_id = ano anterior; data/cache/tmart-mas-1/) e a mesma lista da ms. O
    # transfermarkt só tem os autores de 2017 em diante (2016 com 21 jogadores e 2 gols no 1º); em 2023 as duas
    # discordam (Ayron del Valle 22 no transfermarkt e 23 na ms): fica o das duas fontes independentes (abaixo, RC5-324)
    {"temporada": "2017", "jogador": "Mohammed Ghaddar", "clube": "Kelantan", "gols": 23,
     "fonte": _TM.format(s="2016") + "; jogou por 2 clubes: Kelantan 18 e Johor Darul Ta'zim 5 (Wikipédia en)"},
    {"temporada": "2018", "jogador": "Rufino Segovia", "clube": "Selangor", "gols": 19, "fonte": _TM.format(s="2017")},
    {"temporada": "2019", "jogador": "Kpah Sherman", "clube": "PKNS", "gols": 14, "fonte": _TM.format(s="2018")},
    {"temporada": "2020", "jogador": "Ifedayo Olusegun", "clube": "Selangor", "gols": 12, "fonte": _TM.format(s="2019")},
    {"temporada": "2021", "jogador": "Ifedayo Olusegun", "clube": "Selangor", "gols": 26, "fonte": _TM.format(s="2020")},
    {"temporada": "2022", "jogador": "Bergson da Silva", "clube": "Johor Darul Ta'zim", "gols": 29,
     "fonte": _TM.format(s="2021")},
    # pendências de fonte de 25/12/2026: a soma dos autores do transfermarkt (páginas de rodada, saison_id 2025; os 514
    # gols com autor, todos os jogos somando o placar) dá "Bérgson" 27, e a Wikipédia ms (Liga Super Malaysia 2025–26,
    # Penjaring Teratas) dá Bergson 27; o nome é o dos outros anos
    # parecer da revisão de 26/12/2026 (RC5-324): a soma dos autores do transfermarkt e a lista do transfermarkt são a
    # mesma fonte (22); a Wikipédia en (2023 Malaysia Super League: "top_goalscorer = [[Ayron del Valle]] (23 goals)" e a
    # tabela "Top goalscorers", que cita a lista da MFL, a liga) e a ms (Liga Super Malaysia 2023, "league topscorer"; e
    # Liga Super Malaysia, Penjaring Terbanyak) dão 23 (D-75)
    {"temporada": "2023", "jogador": "Ayron del Valle", "clube": "Selangor", "gols": 23,
     "fonte": "Wikipédia en (2023 Malaysia Super League, Top goalscorers, pela lista da MFL) e Wikipédia ms (Liga Super "
              "Malaysia 2023 e Liga Super Malaysia, Penjaring Terbanyak)"},
    {"temporada": "2025/26", "jogador": "Bergson da Silva", "clube": "Johor Darul Ta'zim", "gols": 27,
     "fonte": "soma dos autores do transfermarkt (514 de 514 gols; páginas de rodada, saison_id 2025) e Wikipédia ms (Liga "
              "Super Malaysia 2025–26, Penjaring Teratas)"},
]

EDICAO_OBS = {
    # pendências de fonte de 25/12/2026: com os autores do transfermarkt (páginas de rodada, saison_id 2022) todos os 625
    # gols de 2023 têm autor, e a soma dá Ayron del Valle 22, como a lista do transfermarkt (a mesma fonte); parecer da
    # revisão de 26/12/2026 (RC5-324): fica o 23 das duas fontes independentes (ARTILHEIROS, D-75)
    "2023": "artilheiro pela Wikipédia en (lista da MFL) e pela Wikipédia ms: Ayron del Valle 23 (D-75); a soma dos autores "
            "do transfermarkt (625 de 625 gols) e a lista do transfermarkt dão 22",
    # revisão de 16/12/2026 (MAS1-013): a tabela da RSSSF (malay85) termina com "-.Malacca  suspended during season;
    # results annulled"
    "1985": "o Melaka foi suspenso no meio da temporada e os resultados dele foram anulados (RSSSF malay85); a tabela tem "
            "os outros 16",
    # revisão de 16/12/2026 (MAS1-013): arquivo malaysiafootball-dimos (Piala Malaysia 1986): "Sabah menarik diri dari
    # Piala Malaysia 1986 pada Mac 18, 1986 ... Semua perlawanan melibatkan Sabah di batalkan"
    "1986": "o Sabah desistiu em 18/03/1986, com 12 jogos feitos, e os resultados dele foram anulados (arquivo "
            "malaysiafootball-dimos, Piala Malaysia 1986); a tabela da RSSSF tem os outros 16",
    # revisão de 16/12/2026 (MAS1-015): a RSSSF (malay82) dá os 3 primeiros, os 5 do 4º ao 8º sem ordem e os outros 8
    "1982": "16 participantes: a RSSSF dá a ordem dos 3 primeiros e, sem ordem, os 5 que ficaram do 4º ao 8º (Malacca, "
            "Pahang, Perlis, Sabah e Terengganu) e os outros 8",
}
