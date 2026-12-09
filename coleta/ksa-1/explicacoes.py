"""Correções e casos especiais da liga saudita, com a prova de cada um.

- OGOL_CORRIGE: jogos do calendário do ogol com erro, pelo id do jogo no ogol: o que muda e por quê. A prova é a matriz de
  resultados do artigo da temporada na Wikipédia em inglês e a tabela final da RSSSF, que fecham com a correção.
- DATA_RSSSF: datas que a página da RSSSF não tem: chave (ano em que a temporada termina, fase, mandante, visitante) ->
  {"data", "motivo"}.
"""
from __future__ import annotations

OGOL_CORRIGE = {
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
}

# diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por ano em que a temporada termina
TABELA_RSSSF = {
    2002: "A página da RSSSF não tem o jogo adiado Al-Ettifaq 2-1 Al-Shabab (05/04/2002, no ogol) e a tabela dela conta 21 "
          "jogos para os dois clubes; com o jogo, os dois fecham com 22.",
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
