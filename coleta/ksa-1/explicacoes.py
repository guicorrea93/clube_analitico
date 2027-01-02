"""Correções e casos especiais da liga saudita, com a prova de cada um.

- OGOL_CORRIGE: jogos do calendário do ogol com erro, pelo id do jogo no ogol: o que muda e por quê. A prova é a matriz de
  resultados do artigo da temporada na Wikipédia em inglês e a tabela final da RSSSF, que fecham com a correção.
- DATA_RSSSF: datas que a página da RSSSF não tem: chave (ano em que a temporada termina, fase, mandante, visitante) ->
  {"data", "motivo"}.
- RSSSF_CORRIGE: jogos da página da RSSSF com erro ou com divergência sem terceira fonte, mesma chave (o mando da
  página) -> {"trocar_mando" (inverte mandante e visitante, com os gols; os autores da página ficam do lado em que
  estão, salvo com "autores_pelo_mando_da_pagina", quando a linha de autores segue o mando errado), "gm", "gv", "pm", "pv"
  (gols e pênaltis, já no mando certo), "prorrogacao", "gols" ([(clube, jogador, minuto)] de outra fonte, no lugar dos da página), "estadio", "cidade"
  (todos opcionais), "motivo"}; sem campo a mudar, só a observação com a divergência.
- EXTRAS: jogos que a página da RSSSF não tem (finais do playoff), por ano em que a temporada termina, com a fonte.

D-228 (25/12/2026) não está aqui: a regra vale para todo jogo da RSSSF em rodada de vários dias (importar.d228; o dia do
ogol quando ele tem o par e o placar dentro do intervalo, senão sem data). Com data em DATA_RSSSF, não é caso de D-228.
"""
from __future__ import annotations

OGOL_CORRIGE = {
    # placares e mandos (revisão de 03/12/2026, KSA1-003); o transfermarkt (gesamtspielplan SA1) concorda nos 7
    "915942": {"gm": 0, "gv": 2, "motivo": "o ogol dá Al-Raed 0-1 Al-Ittihad em 22/08/2009; a RSSSF e o transfermarkt dão 0-2 e com ele a tabela da RSSSF fecha (KSA1-003)"},
    "915987": {"gm": 2, "gv": 1, "motivo": "o ogol dá Al-Ittihad 2-0 Al-Ahli em 05/12/2009; a RSSSF e o transfermarkt dão 2-1 e com ele a tabela da RSSSF fecha (KSA1-003)"},
    "915999": {"gm": 2, "gv": 1, "motivo": "o ogol dá Al-Hilal 1-1 Al-Qadsiah em 15/12/2009; a RSSSF e o transfermarkt dão 2-1 e com ele a tabela da RSSSF fecha (Al-Hilal 18-2-2, 56-18) (KSA1-003)"},
    "1898702": {"gm": 2, "gv": 1, "motivo": "o ogol dá Al-Ansar 2-0 Al-Taawoun em 09/02/2012; o transfermarkt dá 2-1 e com ele a tabela da RSSSF fecha (Al-Taawoun 28 gols pró, Al-Ansar 60 contra) (KSA1-003)"},
    "6165199": {"gm": 3, "gv": 2, "motivo": "o ogol dá Al-Ettifaq 2-3 Al-Batin em 13/09/2018; a tabela de resultados da Wikipédia en (2018–19 Saudi Professional League) e o transfermarkt dão 3-2 (KSA1-003)"},
    "6165272": {"mandante": "Al-Fateh", "visitante": "Al-Taawoun", "gm": 0, "gv": 2, "motivo": "o ogol dá Al-Taawoun 2-0 Al-Fateh em 01/12/2018, com o Al-Taawoun mandante duas vezes; a Wikipédia en e o transfermarkt dão Al-Fateh 0-2 Al-Taawoun (KSA1-003)"},
    "6165358": {"mandante": "Al-Taawoun", "visitante": "Al-Ettifaq", "gm": 4, "gv": 1, "motivo": "o ogol dá Al-Ettifaq 1-4 Al-Taawoun em 28/02/2019, com o Al-Ettifaq mandante duas vezes; a Wikipédia en e o transfermarkt dão Al-Taawoun 4-1 Al-Ettifaq (KSA1-003)"},
    # datas (revisão de 03/12/2026, KSA1-005)
    "2271954": {"data": "2012-11-17", "motivo": "o ogol põe o jogo em 28/09/2012, dia em que o Al-Ettifaq teria dois jogos; o transfermarkt (gesamtspielplan SA1 2012) dá o jogo adiado para 17/11/2012 (KSA1-005)"},
    "2271987": {"data": "2012-11-17", "motivo": "o ogol põe o jogo em 28/09/2012, dia em que o Al-Ettifaq teria dois jogos; o transfermarkt (gesamtspielplan SA1 2012) dá o jogo adiado para 17/11/2012 (KSA1-005)"},
    "2271996": {"data": "2012-11-26", "motivo": "o ogol põe o jogo em 28/09/2012, dia em que o Al-Ettifaq teria dois jogos; o transfermarkt (gesamtspielplan SA1 2012) dá o jogo adiado para 26/11/2012 (KSA1-005)"},
    "11209338": {"data": "", "motivo": "o ogol põe dois jogos do Al-Ansar de Medina em 06/01/2005; nenhuma segunda fonte (o transfermarkt não cobre o ano) diz qual data é a certa: data vazia (revisão de 03/12/2026, KSA1-005)"},
    "11209386": {"data": "", "motivo": "o ogol põe dois jogos do Al-Ansar de Medina em 06/01/2005; nenhuma segunda fonte (o transfermarkt não cobre o ano) diz qual data é a certa: data vazia (revisão de 03/12/2026, KSA1-005)"},
    "11209279": {"data": "", "motivo": "o ogol põe dois jogos do Ohod em 29/05/2005; nenhuma segunda fonte (o transfermarkt não cobre o ano) diz qual data é a certa: data vazia (revisão de 03/12/2026, KSA1-005)"},
    "11209375": {"data": "", "motivo": "o ogol põe dois jogos do Ohod em 29/05/2005; nenhuma segunda fonte (o transfermarkt não cobre o ano) diz qual data é a certa: data vazia (revisão de 03/12/2026, KSA1-005)"},
    "1898735": {"mandante": "Hajer",
                "motivo": "o ogol dá Al-Hilal 1-0 Najran em 31/03/2012 (rodada 24), mas o Al-Hilal já jogou na rodada (Al-Fateh "
                          "0-5 Al-Hilal), recebe o Najran outra vez em 09/12/2011 e falta o Hajer x Najran: é Hajer 1-0 Najran "
                          "(Wikipédia, 2011–12 Saudi Professional League: HJR_NAJ 1–0); com isso a tabela da RSSSF fecha"},
    "1415575": {"gm": 0, "gv": 3,
                "motivo": "o ogol dá Najran 3-0 Al-Taawoun em 04/03/2011; a Wikipédia (2010–11 Saudi Professional League: "
                          "NAJ_TWN 0–3) e a tabela da RSSSF dão 0-3"},
    # pendência de fonte de 25/12/2026 (placares RSSSF x ogol): o transfermarkt (rodadas 16 e 22 de 2007/08) desempata
    "6344837": {"gm": 2, "gv": 0,
                "motivo": "o ogol dá Al-Ittihad 1-0 Al-Hazem em 12/01/2008; a RSSSF e o transfermarkt (rodada 16) dão 2-0 e "
                          "com ele a tabela da RSSSF fecha (Al-Ittihad 40 gols pró, Al-Hazem 28 contra)"},
    "6344872": {"gm": 1, "gv": 3,
                "motivo": "o ogol dá Al-Tai 1-2 Al-Hazem em 13/04/2008; a RSSSF e o transfermarkt (rodada 22) dão 1-3 e com "
                          "ele a tabela da RSSSF fecha (Al-Hazem 26 gols pró, Al-Tai 38 contra)"},
}

# diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por ano em que a temporada termina
TABELA_RSSSF = {
    2002: "A página da RSSSF não tem o jogo adiado Al-Ettifaq 2-1 Al-Shabab (05/04/2002, no ogol) e a tabela dela conta 21 "
          "jogos para os dois clubes; com o jogo, os dois fecham com 22.",
    2003: "A tabela da RSSSF conta o Al-Nassr 6-1 Al-Raed da página (erro de digitação: a linha de autores, o ogol e o "
          "transfermarkt dão 6-2); com o 6-2, Al-Nassr 49-27 e Al-Raed 25-55. A classificação fica com os números da "
          "RSSSF (KSA1-004).",
}

DATA_RSSSF = {
    (2001, "Liga", "Al-Ettifaq", "Al-Nassr"): {
        "data": "2001-02-18",
        "motivo": "a página sau01 deixa o jogo da rodada 13 no dia do Al-Nassr x Al-Ettifaq da rodada 2 (04/02/2001); o "
                  "transfermarkt (gesamtspielplan SA1 2000) dá 18/02/2001 (KSA1-005)"},
    (2002, "Primeira fase", "Al-Nassr", "Al-Ahli de Jeddah"): {
        "data": "", "motivo": "a página sau02 põe dois jogos do Al-Nassr em 10/04/2002 (um de cada fase); sem segunda fonte, "
                              "data vazia (KSA1-005)"},
    (2002, "Segunda fase", "Al-Ittihad", "Al-Nassr"): {
        "data": "", "motivo": "a página sau02 põe dois jogos do Al-Nassr em 10/04/2002 (um de cada fase); sem segunda fonte, "
                              "data vazia (KSA1-005)"},
    (1997, "Disputa do 3º lugar", "Al-Nassr", "Al-Shabab"): {
        "data": "1997-06-04",
        "motivo": "a página sau97 não dá a data do 3º lugar (o leitor herdava 30/05, a da semifinal); a Wikipédia ar "
                  "(الدوري السعودي الممتاز 1996–97) dá 04/06/1997 (revisão de 03/12/2026, KSA1-002)"},
}
# semifinais de 1994/95 e 1995/96 e 3º lugar de 1995/96: a página não dá a data; a Wikipédia ar (página da temporada,
# seção المربع الذهبي) dá a data e o placar, igual ao da RSSSF (revisão de 03/12/2026, KSA1-006)
for _fim, _fase, _m, _v, _d in ((1995, "Semifinal", "Al-Hilal", "Al-Riyadh", "1995-06-01"),
                                (1995, "Semifinal", "Al-Ettifaq", "Al-Nassr", "1995-06-02"),
                                (1996, "Semifinal", "Al-Hilal", "Al-Ittihad", "1996-05-16"),
                                (1996, "Semifinal", "Al-Nassr", "Al-Ahli de Jeddah", "1996-05-17"),
                                (1996, "Semifinal", "Al-Ittihad", "Al-Hilal", "1996-05-30"),
                                (1996, "Semifinal", "Al-Ahli de Jeddah", "Al-Nassr", "1996-05-31"),
                                (1996, "Disputa do 3º lugar", "Al-Ittihad", "Al-Nassr", "1996-06-11")):
    DATA_RSSSF[(_fim, _fase, _m, _v)] = {
        "data": _d, "motivo": f"a página sau{str(_fim)[2:]} não dá a data; a Wikipédia ar (الدوري السعودي الممتاز {_fim - 1}–"
                              f"{str(_fim)[2:]}) dá {_d[8:]}/{_d[5:7]}/{_fim}, com o mesmo placar (KSA1-006)"}
# pendência de fonte de 25/12/2026 (datas): a Wikipédia en (página da temporada, "Playoffs"; cópia em
# data/cache/wiki-ksa-1/) dá a data, com o mesmo placar e o mesmo mando da RSSSF (a regra do KSA1-006). 1991/92 fica sem
# data: lá a Wikipédia en inverte o mando e a ordem das semifinais e discorda da RSSSF na final (dia e pênaltis).
for _fim, _fase, _m, _v, _d in ((1993, "Semifinal", "Al-Ittihad", "Al-Hilal", "1993-07-08"),
                                (1993, "Semifinal", "Al-Ettifaq", "Al-Shabab", "1993-07-09"),
                                (1993, "Semifinal", "Al-Hilal", "Al-Ittihad", "1993-07-15"),
                                (1993, "Semifinal", "Al-Shabab", "Al-Ettifaq", "1993-07-16"),
                                (1993, "Final", "Al-Shabab", "Al-Hilal", "1993-07-28"),
                                (1994, "Semifinal", "Al-Hilal", "Al-Nassr", "1994-04-21"),
                                (1994, "Semifinal", "Al-Riyadh", "Al-Shabab", "1994-04-22"),
                                (1994, "Final", "Al-Nassr", "Al-Riyadh", "1994-04-29")):
    DATA_RSSSF[(_fim, _fase, _m, _v)] = {
        "data": _d, "motivo": f"a página sau{str(_fim)[2:]} não dá a data; a Wikipédia en ({_fim - 1}–{str(_fim)[2:]} Saudi "
                              f"Premier League) dá {_d[8:]}/{_d[5:7]}/{_fim}"}
# RC5-331 (revisão de 26/12/2026): nos 4 jogos abaixo a Wikipédia ar dá outro dia, e nenhuma das duas cita fonte. 3ª fonte
# procurada: o kooora (cópia do Internet Archive em data/coleta/ksa-1/kooora/; só a final de cada ano) dá 23/07/1993 (sexta),
# como a ar, e 20/04/1994 (quarta) para a final de 1993/94, que não bate com nenhuma das duas; o Goal Arabia ("قصة 4
# مباريات نهائية للدوري السعودي بين الهلال والشباب") dá a final de 1992/93 na quarta 28/07/1993, como a en. Sem dia que
# duas fontes independentes confirmem sozinhas, fica a data da en, com as outras na nota (a ordem dos jogos e os ids não mudam).
_KOOORA_93 = "web.archive.org/web/20160304111622/http://www.kooora.com/?c=5416&stage=4"
_KOOORA_94 = "web.archive.org/web/20170509003209/http://www.kooora.com/?c=5415"
for _chave, _nota in (
        ((1993, "Final", "Al-Shabab", "Al-Hilal"),
         f"; o Goal Arabia também dá 28/07/1993 (quarta); a Wikipédia ar (الدوري السعودي الممتاز 1992–93) e o kooora "
         f"({_KOOORA_93}) dão 23/07/1993 (sexta); nenhuma cita fonte para o dia (RC5-331)"),
        ((1994, "Semifinal", "Al-Hilal", "Al-Nassr"),
         "; a Wikipédia ar (الدوري السعودي الممتاز 1993–94) dá 22/04/1994; nenhuma das duas cita fonte para o dia (RC5-331)"),
        ((1994, "Semifinal", "Al-Riyadh", "Al-Shabab"),
         "; a Wikipédia ar (الدوري السعودي الممتاز 1993–94) dá 23/04/1994; nenhuma das duas cita fonte para o dia (RC5-331)"),
        ((1994, "Final", "Al-Nassr", "Al-Riyadh"),
         f"; a Wikipédia ar (الدوري السعودي الممتاز 1993–94) dá 30/04/1994 e o kooora ({_KOOORA_94}), 20/04/1994; "
         f"nenhuma cita fonte para o dia (RC5-331)")):
    DATA_RSSSF[_chave]["motivo"] += _nota
# 2001/02: a página sau02 põe os dois jogos do Al-Nassr em 10/04/2002 (KSA1-005); a Wikipédia en (2001–02 Saudi Premier
# League, "Championship playoff") dá cada um noutro dia, com o mesmo placar e o mesmo mando
DATA_RSSSF[(2002, "Primeira fase", "Al-Nassr", "Al-Ahli de Jeddah")] = {
    "data": "2002-04-14", "motivo": "a página sau02 põe dois jogos do Al-Nassr em 10/04/2002 (KSA1-005); a Wikipédia en "
                                    "(2001–02 Saudi Premier League) dá 14/04/2002, 0-0 e 3-1 nos pênaltis, como a RSSSF"}
DATA_RSSSF[(2002, "Segunda fase", "Al-Ittihad", "Al-Nassr")] = {
    "data": "2002-04-19", "motivo": "a página sau02 põe dois jogos do Al-Nassr em 10/04/2002 (KSA1-005); a Wikipédia en "
                                    "(2001–02 Saudi Premier League) dá 19/04/2002, 2-1, como a RSSSF"}

RSSSF_CORRIGE = {
    (2003, "Liga", "Al-Nassr", "Al-Raed"): {
        "gm": 6, "gv": 2,
        "motivo": "a página sau03 dá 6-1, mas a própria linha de autores tem 2 gols do Al-Raed (Saoud Al-Saeedan 62pen, Modi "
                  "N'Gay 83); o ogol e o transfermarkt dão 6-2 (KSA1-004)"},
    (1995, "Semifinal", "Al-Hilal", "Al-Riyadh"): {
        "prorrogacao": True,
        "motivo": "prorrogação, que a RSSSF não marca: a Wikipédia ar dá o gol aos 113' (KSA1-006)"},
    (1996, "Disputa do 3º lugar", "Al-Ittihad", "Al-Nassr"): {
        "prorrogacao": True, "motivo": "prorrogação, que a RSSSF não marca, pela Wikipédia ar (KSA1-006)"},
    # 1996/97: a Wikipédia ar e a Wikipédia en (1996–97 Saudi Premier League, terceira fonte achada pela revisão em
    # 10/12/2026; cópia em data/cache/revisao/RC5/AS/) concordam contra a RSSSF; o campeão não muda (KSA1-007)
    (1997, "Semifinal", "Al-Nassr", "Al-Hilal"): {
        "trocar_mando": True, "estadio": "Estádio Rei Fahd", "cidade": "Riad",
        "motivo": "a RSSSF dá o Al-Nassr como mandante, mas põe os 2 gols de Mansour Al-Muwain, do Al-Hilal, no lado do "
                  "mandante; a Wikipédia en dá Al-Hilal 2-2 Al-Nassr (Al-Muwain 25' e 46'; Ohene Kennedy 60' e 67'): mando "
                  "invertido (KSA1-007)"},
    (1997, "Semifinal", "Al-Hilal", "Al-Nassr"): {
        "trocar_mando": True, "gm": 1, "gv": 3, "estadio": "Estádio Rei Fahd", "cidade": "Riad",
        "gols": [("Al-Hilal", "Abdullah Al-Sharida", 30), ("Al-Hilal", "Khamis Al-Owairan", 44),
                 ("Al-Nassr", "Victor Diagne", 81), ("Al-Hilal", "Sami Al-Jaber", 86)],
        "motivo": "a RSSSF dá Al-Hilal 3-2 Al-Nassr; a Wikipédia ar e a en dão 3-1 para o Al-Hilal, e a en, Al-Nassr 1-3 "
                  "Al-Hilal, com os autores (o mando da RSSSF está invertido nos dois jogos, ver o de ida) (KSA1-007)"},
    (1997, "Disputa do 3º lugar", "Al-Nassr", "Al-Shabab"): {
        "gm": 1, "gv": 0, "estadio": "Estádio Príncipe Faisal bin Fahd", "cidade": "Riad",
        "gols": [("Al-Nassr", "Khaled Al-Dhaidh", 88)],
        "motivo": "a RSSSF dá 4-0 (a própria página marca \"[4-0?]\" num jogo vizinho); a Wikipédia ar e a en dão 1-0, a en "
                  "com o gol de Khaled Al-Dhaidh aos 88' (KSA1-007)"},
    (1997, "Final", "Al-Ittihad", "Al-Hilal"): {
        "estadio": "Estádio Príncipe Abdullah Al-Faisal", "cidade": "Jeddah",
        "gols": [("Al-Ittihad", "Jabar Al-Shamrani", 13), ("Al-Ittihad", "Jari Al-Qarni", 90)],
        "motivo": "a Wikipédia en confirma o placar e o mando da RSSSF (no estádio do Al-Ittihad, em Jeddah), com os "
                  "autores; a Wikipédia ar põe o Al-Hilal na frente (KSA1-007)"},
    # pendência de fonte de 25/12/2026: 2000/01, mando dos dois clássicos de Jeddah (os dois clubes jogam no mesmo estádio)
    (2001, "Liga", "Al-Ahli de Jeddah", "Al-Ittihad"): {
        "trocar_mando": True, "autores_pelo_mando_da_pagina": True,
        "motivo": "a RSSSF dá Al-Ahli 1-1 Al-Ittihad na rodada 11 (22/02/2001); o ogol e o transfermarkt (gesamtspielplan "
                  "SA1 2000) dão o Al-Ittihad como mandante: mando invertido"},
    (2001, "Liga", "Al-Ittihad", "Al-Ahli de Jeddah"): {
        "trocar_mando": True, "autores_pelo_mando_da_pagina": True,
        "motivo": "a RSSSF dá Al-Ittihad 1-3 Al-Ahli na rodada 22 (05/04/2001); o ogol e o transfermarkt (gesamtspielplan "
                  "SA1 2000) dão Al-Ahli 3-1 Al-Ittihad: mando invertido"},
    # pendência de fonte de 25/12/2026: 1992/93, playoff (Wikipédia en, 1992–93 Saudi Premier League; cópia em
    # data/cache/wiki-ksa-1/); a página sau93 (de 2002) não tem autores
    (1993, "Semifinal", "Al-Ittihad", "Al-Hilal"): {
        "gols": [("Al-Hilal", "Sami Al-Jaber", 72), ("Al-Ittihad", "Nazar Abbas", 79), ("Al-Ittihad", "Nazar Abbas", 84)],
        "motivo": "autores da Wikipédia en (o placar e o mando são os da RSSSF)"},
    (1993, "Semifinal", "Al-Hilal", "Al-Ittihad"): {
        "pm": 4, "pv": 3, "gols": [("Al-Hilal", "Shawish Al-Thunayan", 79)],
        "motivo": "a RSSSF escreve \"Al Ittihad 2-1 0-1 Al Hilal [3-4 pen]\" do lado do Al-Ittihad: o Al-Hilal venceu nos "
                  "pênaltis por 4-3 e foi à final (o pacote dava a vitória ao Al-Ittihad); a Wikipédia en dá o mesmo, com o "
                  "autor do gol"},
    (1993, "Semifinal", "Al-Shabab", "Al-Ettifaq"): {
        "gols": [("Al-Ettifaq", "Ahmad Khalil", 10), ("Al-Shabab", "Saeed Al-Owairan", 12), ("Al-Shabab", "Fahad Al-Mehallel", 26),
                 ("Al-Ettifaq", "Hamad Al-Dubekhi", 40), ("Al-Shabab", "Yahya Jaco", 52), ("Al-Shabab", "Fahad Al-Mehallel", 60)],
        "motivo": "autores da Wikipédia en (o placar e o mando são os da RSSSF)"},
    (1993, "Final", "Al-Shabab", "Al-Hilal"): {
        "gm": 1, "gv": 1, "prorrogacao": True, "pm": 4, "pv": 3, "estadio": "Estádio Príncipe Abdullah Al-Faisal",
        "cidade": "Jeddah", "gols": [("Al-Shabab", "Saeed Al-Owairan", 50), ("Al-Hilal", "Sami Al-Jaber", 82)],
        "motivo": "a RSSSF dá 1-0; a Wikipédia en (1-1 na prorrogação, 4-3 nos pênaltis, em Jeddah, com os autores e os "
                  "cobradores) e a Wikipédia ar (\"التعادل 1–1 ... بالركلات الترجيحية 4–3\") dão o empate; o campeão não muda "
                  "(Al-Shabab)"},
}

# finais do playoff que a página da RSSSF não tem (revisão de 03/12/2026, KSA1-006): Wikipédia ar, página da temporada
_WIKI_AR = "Wikipédia ar (الدوري السعودي الممتاز {}, seção المربع الذهبي)"
EXTRAS = {
    1995: [
        {"fase": "Disputa do 3º lugar", "data": "1995-06-07", "mandante": "Al-Ettifaq", "visitante": "Al-Riyadh", "gm": 0,
         "gv": 4, "estadio": "Estádio Príncipe Mohammed bin Fahd", "cidade": "Dammam", "publico": None, "gols": [],
         "fonte_id": "wikipedia-ar:1994–95", "obs": "a RSSSF não tem o jogo; " + _WIKI_AR.format("1994–95")},
        {"fase": "Final", "data": "1995-06-09", "mandante": "Al-Hilal", "visitante": "Al-Nassr", "gm": 1, "gv": 3,
         "estadio": "Estádio Príncipe Abdullah Al-Faisal", "cidade": "Jeddah", "publico": None, "gols": [],
         "fonte_id": "wikipedia-ar:1994–95", "obs": "a RSSSF não tem o jogo; " + _WIKI_AR.format("1994–95")},
    ],
    1996: [
        {"fase": "Final", "data": "1996-06-14", "mandante": "Al-Hilal", "visitante": "Al-Ahli de Jeddah", "gm": 2, "gv": 1,
         "estadio": "Estádio Príncipe Abdullah Al-Faisal", "cidade": "Jeddah", "publico": 25000,
         "gols": [("Al-Ahli de Jeddah", "Khaled Qahwaji", 35), ("Al-Hilal", "Sami Al-Jaber", 37),
                  ("Al-Hilal", "Sami Al-Jaber", 85)],
         "fonte_id": "wikipedia-ar:1995–96", "obs": "a RSSSF não tem o jogo; " + _WIKI_AR.format("1995–96")},
    ],
}

# D-246 (bloco de regras comuns, 30/12/2026): dia marcado "?" na página da RSSSF ("[Dec 11?]") em jogo que vem do ogol
# (fonte independente que dá o dia): fica o dia do ogol, com a nota. Chave (ano em que a temporada termina, mandante,
# visitante) -> dia da página com "?"
DATA_INCERTA = {
    (2002, "Al-Ittihad", "Al-Hilal"): "2001-12-11",   # sau02, Round 9 "[Dec 11?]"; o ogol dá 22/11/2001
}

# ----------------------------------------------------------------------------------------------------- rebaixamento
# Recado da revisão de 02/01/2027 (RC5-600). O leitor só marca a linha com "Relegated" (não a "Relegation Playoff"); a
# repescagem, o "Relegated: X" depois da tabela e a linha de corte com a temporada seguinte ficam aqui, cada um com a
# prova (a página da RSSSF, a temporada seguinte do pacote, a Wikipédia en/ar da temporada quando dá o campo "relegated").
# Chave: ano em que a temporada termina -> {clube do pacote: prova}.
REBAIXADO = {
    1986: {"Al-Kawkab": "abaixo da linha de corte da RSSSF (sau86: \"11.Al-Kawkab\" e \"12.Al-Riyadh\" depois do \"-----\" "
                        "do grupo do rebaixamento) e \"Promoted: Al-Raed and Al-Ansar\"; fora de 1986/87",
           "Al-Riyadh": "abaixo da linha de corte da RSSSF (sau86: \"11.Al-Kawkab\" e \"12.Al-Riyadh\" depois do \"-----\" "
                        "do grupo do rebaixamento) e \"Promoted: Al-Raed and Al-Ansar\"; fora de 1986/87"},
    1994: {"Al-Nahda de Dammam": "abaixo da linha de corte da RSSSF (sau94: \"11.Al-Nahda\" depois do \"-----\") e "
                                 "\"Promoted: Al-Nejmeh and Al-Rawda\"; Wikipédia en e ar (1993–94): relegated Al-Nahda e "
                                 "Ohod; fora de 1994/95",
           "Ohod": "abaixo da linha de corte da RSSSF (sau94, 12º depois do \"-----\"; a página escreve \"Al-Ta'ee\", ver "
                   "TABELA_CLUBE) e \"Promoted: Al-Nejmeh and Al-Rawda\"; Wikipédia en e ar (1993–94): relegated Al-Nahda "
                   "e Ohod; fora de 1994/95"},
    1995: {"Al-Wehda de Meca": "Wikipédia en (1994–95 Saudi Premier League): relegated Al-Wehda e Al-Rawdhah; RSSSF sau96: "
                               "\"Promoted: Al Wahda, Al Ansar\" (estava na 2ª divisão em 1995/96); fora de 1995/96 (a "
                               "sau95 não marca o rebaixamento)",
           "Al-Rawdhah": "Wikipédia en (1994–95 Saudi Premier League): relegated Al-Wehda e Al-Rawdhah; fora da tabela de "
                         "1995/96 da RSSSF (a sau95 não marca o rebaixamento)"},
    1997: {"Al-Ansar de Medina": "RSSSF sau97: \"Relegated: Al-Ansar and Al-Qadeseya.\" (e a linha de corte depois do 10º); "
                                 "fora de 1997/98",
           "Al-Qadsiah de Khobar": "RSSSF sau97: \"Relegated: Al-Ansar and Al-Qadeseya.\" (e a linha de corte depois do "
                                   "10º); fora de 1997/98"},
    1999: {"Al-Ansar de Medina": "perdeu a repescagem (RSSSF sau99: \"Relegation Playoff [Apr 9, Dammam] Wahda 1-0 Ansar\" "
                                 "e \"Ansar relegated.\"); fora de 1999/00"},
    2009: {"Abha": "perdeu a repescagem (RSSSF sau09: \"Relegation Playoff\" Abha 1-1 Ra'ed e Ra'ed 3-2 Abha, \"NB: Abha "
                   "relegated\"); fora de 2009/10"},
}
# marcado "Relegation Playoff" na tabela e ficou na 1ª divisão (sem a marca, com a nota)
NAO_REBAIXADO = {
    1999: {"Al-Wehda de Meca": "ganhou a repescagem (RSSSF sau99: \"Relegation Playoff [Apr 9, Dammam] Wahda 1-0 Ansar\", "
                               "\"Ansar relegated.\"); joga 1999/00"},
    2009: {"Al-Raed": "ganhou a repescagem (RSSSF sau09: Abha 1-1 Ra'ed e Ra'ed 3-2 Abha, \"NB: Abha relegated\"); joga "
                      "2009/10"},
    2016: {"Al-Raed": "ganhou a repescagem (RSSSF sau2016: \"Promotion/Relegation Playoff\" Baten 2-1 Ra'ed e Ra'ed 4-1 "
                      "Baten, \"NB: both remain at former level\"); joga 2016/17"},
    2017: {"Al-Batin": "ganhou a repescagem (RSSSF sau2017: \"Promotion/Relegation Playoff\" Najran 0-1 Batin e Batin 2-2 "
                       "Najran, \"NB: both remain at former level\"); joga 2017/18"},
    2019: {"Al-Hazem": "ganhou a repescagem (RSSSF sau2019: \"Promotion/Relegation Playoff\" Hazm 1-0 Khaleej e Khaleej 2-1 "
                       "Hazm [aet, 3-4 pen], \"NB: both remain at former level\"); joga 2019/20"},
}
# nota na linha da classificação (sem mudar a marca)
NOTA_LINHA = {
    1993: {"Al-Tai": "rebaixado (RSSSF sau93: \"Relegated: Al Nejmeh, Al Tai.\"; Wikipédia en 1992–93: relegated Al-Najma "
                     "e Al-Tai); a tabela de 1993/94 da RSSSF (sau94) põe o \"Al-Ta'ee\" em 12º, mas é o Ohod (\"Promoted: "
                     "Ouhod, Al Nahda\" na sau93; Wikipédia en e ar de 1993–94 com os mesmos números para o Ohod)"},
}
# clube de uma linha da tabela da RSSSF que a página escreve errado: (ano em que a temporada termina, nome da página) ->
# (clube do pacote, prova)
TABELA_CLUBE = {
    (1994, "Al-Ta'ee"): ("Ohod", "a RSSSF (sau94) escreve \"Al-Ta'ee\" na 12ª linha (0-5-17, 12-41, 5 pontos), mas o clube é "
                                 "o Ohod: a sau93 dá \"Relegated: Al Nejmeh, Al Tai\" e \"Promoted: Ouhod, Al Nahda\", e a "
                                 "Wikipédia en e a ar (1993–94) dão o Ohod na tabela com os mesmos números (RC5-600)"),
}
# grafia do mesmo jogador que não é só acento, hífen, apóstrofo ou maiúscula (RC5-608, D-313): (temporada, clube, grafia) ->
# (grafia que fica, prova)
GRAFIA = {
    ("2002/03", "Al-Nassr", "Julio César Balivieso"): ("Julio César Baldivieso",
                                                       "sau03 escreve 'Baldivieso' 3 vezes e 'Balivieso' 1, no mesmo clube e "
                                                       "temporada (RC5-608)"),
}
# artilheiro na Wikipédia ar (infobox "الهداف" da página da temporada, data/coleta/ksa-1/wikipedia/ar_*.txt): o nome em
# árabe -> o nome da Wikipédia en (Top scorers by season), conferidos a olho (D-312 e D-324, RC5-656, 02/01/2027). Só os
# das temporadas em que o pacote e a en divergem; nas outras a ar não é preciso (o pacote e a en já são duas fontes).
AR_NOMES = {
    "حسام أبو داود": "Hussam Abu Dawood",
    "أوهين كينيدي": "Ohene Kennedy",
    "كارلوس تينوريو": "Carlos Tenorio",
    "عيسى المحياني": "Essa Al-Mehyani",
}
