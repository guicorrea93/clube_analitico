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

Pendências de fonte (25/12/2026), com as Wikipédias en e fa (data/cache/wikipedia-irn-1/, baixar_wikipedia.py):
- MANDO_RSSSF: jogo da RSSSF com o mando trocado (o par aparece com o mesmo mandante nos dois turnos): chave (ano em que
  a temporada termina, data, mandante e visitante na RSSSF) -> motivo. Troca o mando, o placar e os autores de lado.
- JOGOS_EXTRA: jogos que a RSSSF não tem e que duas fontes dão, por ano: [{mandante, visitante, gm, gv, fase, perna,
  fonte_id, motivo}].
- PENALTIS: disputa de pênaltis que a RSSSF não dá: chave (ano, mandante, visitante, fase) -> {pm, pv, motivo}.
- GOLS_EXTRA: autores dos gols que a RSSSF não tem, nos jogos do mata-mata: chave (ano, mandante, visitante, fase) ->
  {"gols": [(lado "m"/"v", jogador, minuto, tipo)], "fonte", "motivo"}; só entra a lista que soma o placar.
- DATA_EXTRA: data que a RSSSF não dá, de duas fontes: chave (ano, mandante, visitante, fase) -> {"data", "motivo"}.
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
# pendência de fonte 2 (25/12/2026): a tabela de resultados da Wikipédia fa ("لیگ برتر فوتبال ایران ۹۰–۱۳۸۹", fb r, linha =
# mandante) dá Shahrdari Tabriz 1-3 Rah Ahan e Rah Ahan 0-1 Shahrdari Tabriz, como o transfermarkt (os outros 304 jogos
# dela batem com o pacote); o ogol tem o mando trocado nos dois jogos. Os placares de cada clube não mudam (a tabela da
# RSSSF continua fechando)
_RAH = ("o ogol dá {m} {g}-{h} {v} ({d}); o transfermarkt e a tabela de resultados da Wikipédia fa (2010/11) dão {v} {h}-{g} "
        "{m}, com o mando trocado{en}. Fica o mando do transfermarkt e da Wikipédia fa, com os placares de cada clube iguais "
        "(IRN1-005; pendência de fonte 2)")
for _d, _m, _v, _g, _h, _en in (("2010-10-14", "Rah Ahan", "Shahrdari Tabriz", 3, 1,
                                 "; a Wikipédia en dá Shahrdari Tabriz 1-0 Rah Ahan, que não fecha com a tabela"),
                                ("2011-03-31", "Shahrdari Tabriz", "Rah Ahan", 1, 0, " (a Wikipédia en também)")):
    JOGO_CORRIGE[(2011, _d, _m, _v)] = {"mandante": _v, "visitante": _m, "gm": _h, "gv": _g,
                                        "motivo": _RAH.format(m=_m, v=_v, g=_g, h=_h, d=_d, en=_en)}

TABELA_RSSSF = {
    1999: "A RSSSF publica a tabela oficial e avisa que ela não fecha com os resultados (\"* indicates discrepancy with "
          "results\"): Persepolis, Pas Tehran, Aboomoslem, Tractor, Zob Ahan e Malavan diferem por 1 a 3 gols. Fica a "
          "oficial na classificação; os jogos são os da página. A tabela de resultados da Wikipédia en (240 jogos) dá os "
          "mesmos placares da RSSSF (só 2 com o mando trocado, ver MANDO_RSSSF): a diferença é da tabela oficial "
          "(pendência de fonte 2, 25/12/2026).",
    2011: "Sem os jogos na RSSSF (só a tabela). Com o Shahrdari Tabriz 2-4 Paykan do transfermarkt (IRN1-005), sobram Zob "
          "Ahan (1 gol sofrido a mais) e Naft Tehran (1 gol marcado a mais); os dois jogos entre eles (2-0 e 1-2) e os "
          "demais jogos dos dois batem no ogol, no transfermarkt e nas Wikipédias en e fa (a tabela de resultados da fa "
          "bate com os 306 jogos do pacote); a tabela da Wikipédia en dá Zob Ahan 49-31 e Naft Tehran 38-44, como os jogos: "
          "o gol a mais ou a menos é da tabela da RSSSF, que fica na classificação (pendência de fonte 2, 25/12/2026).",
    2012: "Sem os jogos na RSSSF (só a tabela), os jogos deixam Damash Gilan e Persepolis com 1 gol de diferença da tabela "
          "da RSSSF. Os placares do ogol batem com os do transfermarkt e com as tabelas de resultados das Wikipédias en e fa "
          "(só o Rah Ahan 2-1 Shahrdari Tabriz sai 2-0 nas duas, e assim os dois clubes deixariam de fechar), e a tabela da "
          "Wikipédia en dá Damash Gilan 34-38 e Persepolis 50-54, como os jogos: o gol trocado é da tabela da RSSSF, que "
          "fica na classificação (pendência de fonte 2, 25/12/2026).",
    2026: "A tabela da RSSSF na parada conta o Chadormalou 5-1 Gol Gohar de campo (20/02/2026); o jogo foi dado por 0-3 ao "
          "Gol Gohar (transfermarkt e Wikipédia en, IRN1-003), e por isso os dois diferem da tabela. O Esteghlal x Malavan "
          "dado por 3-0 fecha com ela.",
}

# pendência de fonte 2 (25/12/2026): a RSSSF repete o mandante nos dois turnos destes pares; a tabela de resultados da
# Wikipédia en da temporada (linha = mandante) dá o jogo com o outro mando e o mesmo placar, e o outro jogo do par bate com
# a RSSSF. O placar de cada clube não muda (a tabela calculada fica igual). Num turno e returno o par não repete o
# mandante; o calendário do transfermarkt (2001/02 e 2003/04) repete a RSSSF e não serve de 2ª fonte. O Paykan x Saipa de
# 2001/02 (1-0 nos dois turnos, rodadas 2 e 15) fica como está: a en dá Saipa 0-1 Paykan, mas não diz qual dos dois é
_MANDO = ("a RSSSF dá {m} x {v} nos dois turnos; a tabela de resultados da Wikipédia en ({p}) dá {v} {gv}-{gm} {m} neste jogo "
          "e o outro como a RSSSF: fica o mando da Wikipédia en, com o mesmo placar (pendência de fonte 2)")
MANDO_RSSSF = {}
# parecer da revisão de 26/12/2026 (RC5-213): na rodada 22 de 2004/05 (iran05) o jogo vem depois de "[date?]" e o leitor
# herdava o 15/05 do cabeçalho anterior (os dois clubes jogaram outro jogo nesse dia, pela rodada 25). O transfermarkt
# (data/coleta/irn-1/transfermarkt/2004.json: Pegah Gilan 1-1 Saba Battery, rodada 22) dá 05/03/2005, o dia principal da
# rodada na RSSSF ([Mar 5]). Chave (fim, data lida, mandante, visitante) -> (data, motivo); a ordem (e o id) não muda
DATA_RSSSF = {
    (2005, "2005-05-15", "Damash Gilan", "Saba Battery"): (
        "2005-03-05", "a RSSSF dá \"[date?]\" (o leitor herdava o 15/05 do jogo de cima, dia em que os dois jogaram a "
                      "rodada 25); o transfermarkt dá 05/03/2005, o dia da rodada 22 na RSSSF (RC5-213)"),
}
for _fim, _d, _m, _v, _gm, _gv, _p in (
        (1999, "1998-09-18", "Esteghlal", "Sanat Naft", 1, 1, "1998–99 Azadegan League"),
        (1999, "1999-03-08", "Shahrdari Tabriz", "Pas Tehran", 0, 0, "1998–99 Azadegan League"),
        (2000, "1999-10-29", "Saipa", "Bahman", 0, 1, "1999–2000 Azadegan League"),
        (2000, "2000-02-13", "Esteghlal", "Saipa", 1, 0, "1999–2000 Azadegan League"),
        (2004, "2004-01-22", "Fajr Sepasi", "Paykan", 0, 0, "2003–04 Iran Pro League"),
        (2004, "2004-02-26", "Persepolis", "Pas Tehran", 3, 4, "2003–04 Iran Pro League"),
        (2004, "2004-04-04", "Aboomoslem", "Bargh Shiraz", 0, 0, "2003–04 Iran Pro League")):
    MANDO_RSSSF[(_fim, _d, _m, _v)] = _MANDO.format(m=_m, v=_v, gm=_gm, gv=_gv, p=_p)

# pendência de fonte 1 (25/12/2026): a semifinal Pas Tehran x Tractor de 1992/93, que a RSSSF dá sem placares ("Paas on
# agg"). A Wikipédia en ("1992–93 Azadegan League": PAS Tehran 2–1 Tractor Sazi no agregado, 1–0 e 1–1) e a fa ("لیگ
# آزادگان ۱۳۷۱": پاس ۱ - تراکتورسازی ۰ "بازی رفت", تراکتورسازی ۱ - پاس ۱ "بازی برگشت") dão os dois jogos, com o mando;
# sem data
_SEMI_1993 = ("semifinal que a RSSSF dá sem placares (\"Paas on agg\"); placar e mando da Wikipédia en (1992–93 Azadegan "
              "League, 2-1 no agregado) e da fa (لیگ آزادگان ۱۳۷۱: رفت e برگشت); sem data (pendência de fonte 1)")
JOGOS_EXTRA = {
    1993: [{"mandante": "Pas Tehran", "visitante": "Tractor", "gm": 1, "gv": 0, "fase": "Semifinais", "perna": 1,
            "fonte_id": "wikipedia:en:1992–93_Azadegan_League", "motivo": _SEMI_1993},
           {"mandante": "Tractor", "visitante": "Pas Tehran", "gm": 1, "gv": 1, "fase": "Semifinais", "perna": 2,
            "fonte_id": "wikipedia:en:1992–93_Azadegan_League", "motivo": _SEMI_1993}],
}

PENALTIS = {
    (1993, "Pas Tehran", "Persepolis", "Final"): {
        "pm": 5, "pv": 3,
        "motivo": "pênaltis da Wikipédia en (1992–93 Azadegan League: 1–1, 5–3 p) e da fa (لیگ آزادگان ۱۳۷۱: ۵ – ۳, com os "
                  "cobradores); a RSSSF só diz \"Paas on pen\" (pendência de fonte 1)"},
}

# pendência de fonte 1 (25/12/2026): autores dos gols do mata-mata de 1989/90 (Wikipédia en "1989–90 Qods League" e fa
# "جام قدس ۶۹–۱۳۶۸", que concordam; no Persepolis 6-1 Daraei a fa dá 6-2, com dois nomes num gol só do Daraei, e fica a en,
# que fecha com o placar da RSSSF) e da final de 1992/93 (só a fa, que cita o livro de Sedaghat; a en não tem os autores)
_EN_FA_1990 = "Wikipédia en (1989–90 Qods League) e fa (جام قدس ۶۹–۱۳۶۸), que concordam"
GOLS_EXTRA = {
    (1990, "Daraei", "Persepolis", "Semifinais"): {
        "gols": [("v", "Farshad Pious", 70, "normal"), ("v", "Reza Abediyan", 87, "normal")], "fonte": "Wikipédia",
        "motivo": _EN_FA_1990},
    (1990, "Persepolis", "Daraei", "Semifinais"): {
        "gols": [("m", "Karim Bavi", 16, "normal"), ("m", "Mojtaba Moharrami", 35, "normal"),
                 ("m", "Farshad Pious", 41, "normal"), ("v", "Mostafa Emadi", 48, "penalti"),
                 ("m", "Mohsen Ashouri", 64, "normal"), ("m", "Mojtaba Moharrami", 77, "penalti"),
                 ("m", "Rahim Yosefi", 84, "normal")], "fonte": "Wikipédia",
        "motivo": "Wikipédia en (1989–90 Qods League); a fa dá os mesmos 6 gols do Persepolis e 6-2 (dois nomes no gol do "
                  "Daraei), que não fecha com o placar da RSSSF e da en"},
    (1990, "Esteghlal", "Malavan", "Semifinais"): {
        "gols": [("m", "Abbas Sorkhab", 2, "normal"), ("m", "Shahrokh Bayani", 23, "normal"),
                 ("m", "Amir Hashemi Moghaddam", 38, "normal"), ("m", "Amir Hashemi Moghaddam", 54, "normal")],
        "fonte": "Wikipédia", "motivo": _EN_FA_1990},
    (1990, "Esteghlal", "Persepolis", "Final"): {
        "gols": [("v", "Nader Mirahmadian", 8, "normal"), ("m", "Abbas Sorkhab", 47, "normal"),
                 ("m", "Samad Marfavi", 74, "normal")], "fonte": "Wikipédia", "motivo": _EN_FA_1990},
    (1993, "Pas Tehran", "Persepolis", "Final"): {
        "gols": [("m", "Ali Asghar Modir Roosta", 40, "normal"), ("v", "Karim Bavi", 67, "normal")], "fonte": "Wikipédia",
        "motivo": "Wikipédia fa (لیگ آزادگان ۱۳۷۱, do livro de Sedaghat); a en não tem os autores"},
}

# D-259 (regra comum, 29/12/2026): jogo suspenso e completado depois, do minuto em que parou, é um jogo só, com o placar
# final, a data do início e a nota; a data do fim só ordena os jogos (o id não muda). (fim, data do fim, mandante,
# visitante): (data do início, nota)
SUSPENSO = {
    (2021, "2020-11-22", "Paykan", "Shahr Khodro"): (
        "2020-11-21", "suspenso em 21/11/2020 e completado em 22/11/2020 (RSSSF iran2021: \"Peykan abd Shahr Khodro "
                      "[abandoned at 0-0]\" em 21/11 e \"Peykan 1-0 Shahr Khodro [remaining time]\" em 22/11)"),
}

DATA_EXTRA = {
    (1990, "Esteghlal", "Persepolis", "Final"): {
        "data": "1990-05-25",
        "motivo": "data da final da Wikipédia en (25 May 1990) e da fa (۴ خرداد ۱۳۶۹ = 25/05/1990); a RSSSF não dá a data "
                  "(pendência de fonte 1)"},
}

# pendência de fonte 3 (25/12/2026): o artilheiro da Wikipédia en de cada temporada (artigo da temporada, "Top
# goalscorers"; data/cache/wikipedia-irn-1/), para conferir a soma dos autores das fichas: (gols, sobrenomes). O
# artilheiro só entra no pacote quando a soma dá os mesmos gols e os mesmos jogadores
ARTILHEIRO_EN = {
    2007: (17, ("Olerum", "Rajabzadeh")), 2008: (18, ("Asghari", "Khalili")), 2009: (20, ("Borhani",)),
    2010: (19, ("Mohammed",)), 2011: (24, ("Norouzi",)), 2012: (21, ("Ansarifard",)), 2013: (19, ("Rafkhaei",)),
    2014: (14, ("Ansarifard",)), 2015: (20, ("Edinho",)), 2016: (16, ("Taremi",)), 2017: (18, ("Taremi",)),
    2018: (19, ("Alipour",)), 2019: (16, ("Kiros", "Pereira")), 2020: (15, ("Diabaté",)), 2021: (20, ("Shahbazzadeh",)),
    2022: (14, ("Mensah",)),   # a en escreve "Mensha"
    2023: (13, ("Moghanlou",)), 2024: (16, ("Moghanlou",)), 2025: (14, ("Hosseinzadeh",)),
    2026: (11, ("Hosseinzadeh",)),
}

# RC5-351 (revisão de 29/12/2026): o mesmo jogador escrito de jeitos diferentes nos autores da RSSSF, no mesmo clube e
# temporada: (ano em que a temporada termina, clube, grafia da página) -> grafia que fica. Só com prova:
# - 2000/01 Saipa: "Behnam Abolghasempour" (3 gols), "Abolghasempoor" (1), "ABolghasempoor" (1) e "Abolghasempur" (1)
#   somam 6, os gols que a lista "Topscorers" da mesma página (iran01) dá a "Behnam Abolghasempour (Saipa)"; fica a
#   grafia da lista;
# - 2003/04 Bargh Shiraz "mansouri" e Pas Tehran "bayatinia" (iran04): só a maiúscula muda (regra de junção).
# "Amin Musavi" (1) e "Seyyed-Amin Musavi" (2), Sepahan 2000/01, ficam separados: nenhuma fonte prova que são o mesmo
# jogador (a lista de artilheiros da página não chega a 3 gols; a Wikipédia en da temporada não tem os autores).
GRAFIA_RSSSF = {
    (2001, "Saipa", "Behnam Abolghasempoor"): "Behnam Abolghasempour",
    (2001, "Saipa", "Behnam ABolghasempoor"): "Behnam Abolghasempour",
    (2001, "Saipa", "Behnam Abolghasempur"): "Behnam Abolghasempour",
    (2004, "Bargh Shiraz", "mansouri"): "Mansouri",
    (2004, "Pas Tehran", "bayatinia"): "Bayatinia",
    # RC5-610 (revisão de 02/01/2027, D-313): grafias do mesmo autor no mesmo clube e temporada que só diferem por
    # apóstrofo, hífen, espaço ou transliteração (revisao/RC6/AS22/grafias.txt); fica a grafia da lista "Topscorers" da
    # página quando ela traz o jogador, senão a do mesmo clube na temporada vizinha (D-313), senão a mais usada
    (2001, "Esteghlal Rasht", "Sa'eed Bayat"): "Saeed Bayat",   # 2001/02, Esteghlal Rasht: "Saeed Bayat"
    (2001, "Foolad", "Iman Mobali"): "Iman Mob'ali",   # 2001/02, Foolad: "Iman Mob'ali" (3 gols)
    (2001, "Paykan", "Ali-Asghar Modir-Roosta"): "Aliasghar Modirroosta",   # Topscorers de iran02 (Peykan)
    (2001, "Esteghlal Rasht", "A.H.Salamibakhsh"): "Amir-Hosseyn Salamibakhsh",   # Topscorers de iran01 (Esteghlal R)
    (2001, "Esteghlal Rasht", "Amir-Hoseyn Salamibakhsh"): "Amir-Hosseyn Salamibakhsh",
    (2002, "Saipa", "Mohammad Mo'meni"): "Mohammad Momeni",   # Topscorers de iran01 (Saipa, a temporada anterior)
    (2004, "Damash Gilan", "Salami Bakhsh"): "Salamibakhsh",   # 3 x 1
    (2004, "Esteghlal Ahvaz", "Khalifeh Asl"): "Khalifehasl",   # 5 x 2
    (2004, "Aboomoslem", "Razaghi Rad"): "Razaghirad",   # 6 x 1
    # RC5-607: o bósnio do Bargh Shiraz é Enes Mešanović (Wikipédia en "Enes Mešanović": Tuzla, 1975; Bargh Shiraz);
    # "Anis" é a transliteração da RSSSF (iran06). Valor (grafia, nota no jogo)
    # RC5-657 (revisão de 02/01/2027, D-313): Reza Enayati. 2001/02 Aboomoslem: "Hamidreza Enayati" 15 e "Reza Enayati" 2
    # somam 17, o artilheiro da Wikipédia en (lista de campeões: "Reza Enayati (Aboomoslem) (17)"); o "Hamidreza Enayati"
    # de 2002/03 é o mesmo, no mesmo clube na temporada seguinte (D-313). Esteghlal: o "Enayati" de 2003/04 e 2004/05 é
    # o "Reza Enayati" de 2005/06, no mesmo clube em temporadas seguidas (D-313; a en dá "Reza Enayati (Esteghlal)
    # (20)" em 2004/05). Fica a grafia da en
    (2002, "Aboomoslem", "Hamidreza Enayati"): "Reza Enayati",
    (2003, "Aboomoslem", "Hamidreza Enayati"): "Reza Enayati",
    (2004, "Esteghlal", "Enayati"): "Reza Enayati",
    (2005, "Esteghlal", "Enayati"): "Reza Enayati",
    (2006, "Bargh Shiraz", "Anis Mešanovic"): ("Enes Mešanović", "autor: Enes Mešanović (a RSSSF escreve \"Anis Mešanovic\"; "
                                                "Wikipédia en Enes Mešanović)"),
}

# RC5-603 (revisão de 02/01/2027): rebaixados que a tabela da RSSSF não marca, conferidos edição a edição (RSSSF, Wikipédia
# en e fa da temporada, a temporada seguinte do pacote): (ano em que a temporada termina) -> {clube: prova}. Ficam sem a
# marca, por falta de 2ª fonte: 1976/77 Ararat e Aboomoslem e 1977/78 Sepahan e Rah Ahan (só as Wikipédias en e fa; a
# RSSSF não diz e eles não estão na linha de corte), 1992/93 Polyacryl (8º) e Esteghlal (5º) (idem: "Relegated to 3rd
# Division"); 2003/04 Saipa e Shamoushak (a en põe no infobox, mas a RSSSF iran04 dá a repescagem vencida e os 2 estão na
# 2004/05); 2006/07 Rah Ahan (venceu a repescagem: "Rah-Ahan play at top level 2007/08", RSSSF iran07); 2014/15 Esteghlal
# Khuzestan (venceu a repescagem contra o Mes Kerman, Wikipédia en; o "Esteghlal (Ahvaz) relegated" da iran2015 é o outro
# clube, o Esteghlal Ahvaz da 2ª divisão)
REBAIXADOS = {
    1976: dict.fromkeys(("Rah Ahan", "Tractor"), "rebaixado (Wikipédia en: \"relegated = Rah Ahan, Tractor Sazi\"; Wikipédia fa; "
                                                 "os 2 últimos, fora da 1976/77)"),
    1992: dict.fromkeys(("Sepahan", "Esteghlal Rasht"), "rebaixado (RSSSF iran91: \"Sepahan and Esteghlal Rasht were relegated; "
                                                        "in the case of Sepahan presumably as a punishment\"; Wikipédias en e fa)"),
    1993: dict.fromkeys(("Koma Shiraz", "Vahdat Sari", "Aboomoslem", "Sepidrood"),
                        "rebaixado (Wikipédia en: \"Relegated teams to 2nd Division: Koma Shiraz, Aboumoslem, Sepidrood, Vahdat "
                        "Sari\"; Wikipédia fa; os 2 últimos de cada grupo, fora da 1993/94)"),
    1996: dict.fromkeys(("Jonoob Ahvaz", "Ararat", "Shahrdari Tabriz", "Saipa"),
                        "rebaixado (Wikipédias en e fa; RSSSF iran97: \"Promoted: Fajr Sepasi, Saypa (Tehran), Foulad (Ahvaz; "
                        "formerly Jonoob), Shahrdari (Tabriz)\"; os 4 últimos)"),
    2007: {"Foolad": "rebaixado: perdeu a final da repescagem para o Rah Ahan, 0-1 na prorrogação (RSSSF iran07; Wikipédia en)"},
    2014: {"Fajr Sepasi": "rebaixado: perdeu a repescagem para o Paykan (RSSSF iran2014: \"Peykan (Tehran) promoted, Fajr-Sepasi "
                          "(Shiraz) relegated\"; Wikipédia en)"},
    2026: {"Mes Rafsanjan": "rebaixado: perdeu a repescagem para o Sanat Naft, 0-3 em 22/07/2026 (RSSSF iran2026: \"Sanat-Naft "
                            "(Abadan) promoted, Mes (Rafsanjan) relegated\"; Wikipédia en)"},
}

# Nota na classificação, SEM a marca de rebaixado: (ano em que a temporada termina) -> {clube: nota}.
# - D-325 (Guilherme, 02/01/2027): a D-312 (duas Wikipédias) vale só para artilheiro; os 6 que só as Wikipédias en e fa
#   dão como rebaixados ficam sem a marca, com a nota.
# - RC5-666 (revisão de 02/01/2027): os que saem da liga sem cair em campo, com o motivo da saída (D-18: venda da vaga ou
#   mudança não é queda). 1973/74 e 1974/75 conferidos nas Wikipédias en e fa da temporada (data/cache/wikipedia-irn-1/:
#   en_1973_74 e en_1974_75_Takht_Jamshid_Cup, fa_1974, fa_1975 e fa_1976) e na RSSSF (iran74, iran75, iran76).
_D325 = "as Wikipédias en e fa dão rebaixado; a RSSSF não marca"
NOTA_SEM_MARCA = {
    1974: {"Navard Ahvaz": "fora da 1ª divisão em 1974/75; as fontes não dizem por quê (9º, acima da linha de corte da "
                           "RSSSF iran74; as Wikipédias en e fa de 1973/74 dão rebaixados só o Bargh Tehran e o Machine "
                           "Sazi)"},
    1975: {"Oghab": "fora da 1ª divisão em 1975/76: excluído pela federação por não cumprir as condições exigidas, e o "
                    "Ararat entrou no lugar (Wikipédia fa, جام تخت جمشید ۱۳۵۴, que cita a Kayhan Varzeshi nº 1079, de 5 "
                    "Bahman 1353 = 25/01/1975); ninguém caiu em 1974/75 (Wikipédia en: \"No team was relegated\"; fa)",
           "Ab-o-Bargh Ahvaz": "fora da 1ª divisão em 1975/76 com este nome; ninguém caiu em 1974/75 (Wikipédia en: \"No "
                               "team was relegated\"; fa), e a Wikipédia fa liga o \"آب و برق اهواز\" (Ab-o-Bargh) de "
                               "1974/75 e o \"نیرو اهواز\" (Niru Ahvaz, 13º em 1975/76) ao mesmo artigo (RC5-666)"},
    1977: dict.fromkeys(("Ararat", "Aboomoslem"), _D325),
    1978: dict.fromkeys(("Sepahan", "Rah Ahan"), _D325),
    1993: dict.fromkeys(("Polyacryl", "Esteghlal"), _D325),
    2000: {"Bahman": "fora da 1ª divisão em 2000/01: o Bahman faliu e o Paykan assumiu a licença (a vaga), com o elenco "
                     "do Bahman (RSSSF iran01: \"Peykan Tehran took over the license from Bahman Kardaj who went "
                     "bankrupt\"; Wikipédia en Bahman F.C.)"},
    2007: {"Pas Tehran": "fora da 1ª divisão em 2007/08: vendeu a licença (a vaga) ao Alvand Hamedan, o Pas Hamedan, "
                         "fundado em 2007, e foi desfeito (RSSSF iran08: \"Paas sold their licence 2007/08 to Alvand "
                         "Hamedan (newly founded) and dissolved\"; Wikipédia en PAS Hamedan F.C.)"},
    2008: {"Saba Battery": "fora da 1ª divisão em 2008/09 com este nome: mudou de Tehran para Qom e virou o Saba Qom "
                           "(RSSSF iran09: \"Saba moved from Tehran to Qom\"; Wikipédia en Saba Qom F.C.)"},
    2018: {"Gostaresh Foolad": "fora da 1ª divisão em 2018/19: mudou para Urmia e o Machine Sazi ficou com a vaga (RSSSF "
                               "iran2019: \"Gostaresh Foolad (Tabriz) moved to Urmia and were replaced by Mashin-Sazi "
                               "(Tabriz)\"; Wikipédia en Machine Sazi F.C.)"},
}
