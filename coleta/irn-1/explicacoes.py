"""Correções e casos especiais da liga iraniana, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (ano em que a temporada
  termina, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (ano em que a temporada termina, nome no ogol) ->
  {"clube": clube certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (ano em que a temporada termina, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo, quando o ogol tem outro), "motivo"}. Vale para o jogo que o calendário do ogol deixa
  sem placar ("DA", decisão administrativa) e para o que o ogol dá com o placar de campo.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (ano em que a temporada termina, data no ogol,
  mandante e visitante no ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a
  mudar, só a observação com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por ano em que a temporada termina.
"""
from __future__ import annotations

CONSERTA_TEXTO = {
    (1977, 1): (" 7 Malavan             30", " 7.Malavan             30",
                "falta o ponto depois da posição na tabela da RSSSF (iran77); sem ele a linha do Malavan não é lida"),
}

_NAFT = ("o ogol põe o Naft Tehran (código 46162) em 2019/20 e 2020/21, mas o Naft Tehran foi desfeito em outubro de 2018 "
         "(Wikipédia, \"Naft Tehran F.C.\"); quem jogou foi o Naft Masjed Soleyman (Wikipédia, \"Naft Masjed Soleyman F.C.\": "
         "Pro League de 2018/19 a 2022/23; RSSSF: \"Naft MS\" nos jogos e na tabela)")
OGOL_CORRIGE = {
    (2020, "Naft Tehran"): {"clube": "Naft Masjed Soleyman", "motivo": _NAFT},
    (2021, "Naft Tehran"): {"clube": "Naft Masjed Soleyman", "motivo": _NAFT},
}

AWD = {
    (2026, "Tractor", "Malavan"): {"gm": 3, "gv": 0,
                                   "motivo": "jogo de 30/12/2025 (rodada 7) marcado \"DA\" no calendário do ogol; a página do jogo "
                                             "diz \"Malavan FC: Derrota administrativa (3-0)\"; a tabela da RSSSF na parada conta "
                                             "o jogo (Tractor 22 jogos, 30-12)"},
    # revisão de 03/12/2026
    (2026, "Esteghlal", "Malavan"): {
        "gm": 3, "gv": 0, "campo": (1, 1),
        "motivo": "o transfermarkt (ficha do jogo 4688217) dá \"Esteghlal FC - Malavan 3:0 (uncontested)\" e a tabela de "
                  "resultados da Wikipédia en (2025–26 Persian Gulf Pro League) dá 3-0; com ele a tabela da RSSSF na parada "
                  "fecha (IRN1-003)"},
    (2026, "Chadormalou", "Gol Gohar"): {
        "gm": 0, "gv": 3, "campo": (5, 1),
        "motivo": "o transfermarkt (ficha do jogo 4817029) dá \"Chadormalu SC - Gol Gohar 0:3 (uncontested)\" e a tabela de "
                  "resultados da Wikipédia en (2025–26 Persian Gulf Pro League) dá 0-3; a tabela da RSSSF na parada ainda "
                  "conta o 5-1 (IRN1-003)"},
    (2007, "Fajr Sepasi", "Pas Tehran"): {
        "gm": 0, "gv": 3, "campo": (0, 2),
        "motivo": "abandonado com 0-2 no 2º tempo e dado por 0-3 ao Pas Tehran (RSSSF iran07: \"Fajr-Sepasi abd Paas "
                  "[abandoned at 0-2 in second half]\", \"0-3 Paas [apparently awarded]\") (IRN1-004)"},
}

# revisão de 03/12/2026 (IRN1-005): o transfermarkt (gesamtspielplan IRN1) e a tabela de resultados da Wikipédia en da
# temporada concordam e desmentem o ogol
_WIKI_2011 = "a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup)"
_MANDO = ("o ogol dá {m} x {v} com o mando trocado (o par tem o mesmo mandante nos dois turnos); o transfermarkt e "
          + _WIKI_2011 + " dão {m2} {g}-{h} {v2} (IRN1-005)")
JOGO_CORRIGE = {
    (2019, "2018-10-27", "Tractor", "Sanat Naft"): {
        "mandante": "Sanat Naft", "visitante": "Tractor", "gm": 2, "gv": 1, "data": "2018-10-20",
        "motivo": "o ogol dá Tractor 1-2 Sanat Naft em 27/10/2018 (o Tractor mandante nos dois turnos); a RSSSF e o "
                  "transfermarkt dão Sanat Naft 2-1 Tractor em 20/10/2018 (IRN1-005)"},
    (2011, "2010-08-28", "Shahrdari Tabriz", "Paykan"): {
        "gm": 2, "gv": 4,
        "motivo": "o ogol dá 2-3; o transfermarkt e " + _WIKI_2011 + " dão 2-4, e com ele o Shahrdari Tabriz e o Paykan "
                  "fecham com a tabela da RSSSF (IRN1-005)"},
}
for _d, _m, _v, _g, _h in (("2010-10-15", "Malavan", "Zob Ahan", 3, 0), ("2011-04-01", "Zob Ahan", "Malavan", 1, 0),
                           ("2010-10-24", "Naft Tehran", "Sanat Naft", 1, 0), ("2011-04-08", "Sanat Naft", "Naft Tehran", 5, 1),
                           ("2010-11-04", "Foolad", "Malavan", 1, 0), ("2011-04-22", "Malavan", "Foolad", 1, 0),
                           ("2011-03-04", "Saba Qom", "Steel Azin", 3, 1)):
    JOGO_CORRIGE[(2011, _d, _m, _v)] = {"mandante": _v, "visitante": _m, "gm": _g, "gv": _h,
                                        "motivo": _MANDO.format(m=_m, v=_v, m2=_v, v2=_m, g=_g, h=_h)}
for _d, _m, _v in (("2010-10-14", "Rah Ahan", "Shahrdari Tabriz"), ("2011-03-31", "Shahrdari Tabriz", "Rah Ahan")):
    JOGO_CORRIGE[(2011, _d, _m, _v)] = {
        "motivo": "as fontes discordam neste par: o ogol dá Rah Ahan 3-1 Shahrdari Tabriz (14/10/2010) e Shahrdari Tabriz "
                  "1-0 Rah Ahan (31/03/2011); o transfermarkt, os mesmos placares com o mando trocado; " + _WIKI_2011 +
                  ", Shahrdari Tabriz 1-0 Rah Ahan e Rah Ahan 0-1 Shahrdari Tabriz. Ficam os do ogol (a tabela da RSSSF "
                  "fecha com os placares dele) (IRN1-005)"}

TABELA_RSSSF = {
    1999: "A RSSSF publica a tabela oficial e avisa que ela não fecha com os resultados (\"* indicates discrepancy with "
          "results\"): Persepolis, Pas Tehran, Aboomoslem, Tractor, Zob Ahan e Malavan diferem por 1 a 3 gols. Fica a "
          "oficial na classificação; os jogos são os da página.",
    2011: "Sem os jogos na RSSSF (só a tabela). Com o Shahrdari Tabriz 2-4 Paykan do transfermarkt (IRN1-005), sobram Zob "
          "Ahan (1 gol sofrido a mais) e Naft Tehran (1 gol marcado a mais); os dois jogos entre eles (2-0 e 1-2) e os "
          "demais jogos dos dois batem no ogol, no transfermarkt e na Wikipédia en: a diferença deve ser da tabela da RSSSF.",
    2012: "Sem os jogos na RSSSF (só a tabela), os jogos do ogol deixam Damash Gilan e Persepolis com 1 gol de diferença "
          "(um placar entre os dois, ou com um terceiro, deve ter 1 gol trocado); sem outra fonte, ficam os do ogol.",
    2026: "A tabela da RSSSF na parada conta o Chadormalou 5-1 Gol Gohar de campo (20/02/2026); o jogo foi dado por 0-3 ao "
          "Gol Gohar (transfermarkt e Wikipédia en, IRN1-003), e por isso os dois diferem da tabela. O Esteghlal x Malavan "
          "dado por 3-0 fecha com ela.",
}
