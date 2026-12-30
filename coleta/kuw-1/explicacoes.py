"""Correções e casos especiais da liga do Kuwait, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que o ogol traz com o placar de campo: chave (temporada, mandante, visitante) ->
  {"gm", "gv" (o placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- RODADA_REPETIDA: a rodada da RSSSF que repete outra (1999/2000).
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2007/08", 1): ("[abandoned at 2-0; result\nSahel        bye                   apparently stood]",
                     "[abandoned at 2-0; result stood]\nSahel        bye",
                     "a nota do Kuwait 2-0 Jahra (abandonado com 2-0, \"result apparently stood\") vem partida em duas "
                     "linhas, com a folga do Sahel no meio: o jogo ficava de fora como abandonado"),
    ("2009/10", 1): ("Roiund 2", "Round 2", "\"Roiund\" no lugar de \"Round\" (o título da 2ª rodada)"),
    ("1998/99", 1): ("Roudn 7", "Round 7", "\"Roudn\" no lugar de \"Round\" (o título da 7ª rodada do grupo 2)"),
    ("1998/99", 2): ("Rodun 9", "Round 9", "\"Rodun\" no lugar de \"Round\" (o título da 9ª rodada do grupo 3)"),
    ("1999/00", 1): ("[Nawwaf Al-Otaibi (42')9", "[Nawwaf Al-Otaibi (42')]",
                     "7ª rodada: o colchete dos autores do Fehayheel 1-0 Khitan fechado com \"9\" engolia o jogo de baixo "
                     "(Solaybeekhat 0-2 Tadamon), que ficava fora"),
    ("1999/00", 2): ("10.Al-Yarmouk      13  5  5  4  15-17  19", "10.Al-Yarmouk      13  5  4  4  15-17  19",
                     "primeira fase: a linha do Al-Yarmouk dá 5 empates, mas 5+5+4 são 14 jogos e não 13; os 13 jogos da "
                     "página dão 5-4-4, que fazem os 19 pontos da linha (5x3+4)"),
    ("2003/04", 1): ("Al-Shabab    abd Al-Tadamon          [abandoned at 2-1 and awarded to\n"
                     "                                      Al-Shabab (presumably by 3-0)]",
                     "Al-Shabab    awd Al-Tadamon          [awarded 3-0; abandoned at 2-1 and awarded to Al-Shabab, "
                     "presumably by 3-0]",
                     "Silver 4 (5º ao 8º lugar), volta da semifinal: o jogo abandonado com 2-1 e dado ao Al-Shabab vem "
                     "como \"abd\" (abandonado) e ficava fora; entra como jogo dado (o 3-0 do texto só serve à leitura: o "
                     "jogo fica sem placar, AWD_SEM_PLACAR, KUW1-013)"),
    ("1991/92", 1): ("Final [Kazma FC Stadium, Mar 12]", "Final [Mar 12]",
                     "o estádio antes da data no título da final (o leitor só lê a data no começo do colchete)"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# a rodada da RSSSF que repete outra (fica como na página, com a nota): temporada -> {grupo ou fase: (rodada, motivo)}
RODADA_REPETIDA: dict = {
    "1999/00": {"Grupo do rebaixamento": (
        14, "a 14ª rodada do grupo do rebaixamento (\"First Division\") repete a 7ª na RSSSF: os mesmos quatro jogos, com "
            "o mesmo mando e o mesmo placar (o returno teria o mando trocado); a tabela final da RSSSF fecha com eles, "
            "então ficam como na página, com esta nota")},
}
# o vice trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1998/99": "segunda fase, grupo 3: o Al-Fahaheel tem 4 pontos na tabela da RSSSF, e os jogos e a linha dele dão 1 "
               "vitória e 2 empates (5 pontos): fica o ajuste de -1 (punição sem nota ou erro da tabela)",
    "2001/02": "os jogos dão ao Al-Sahel 14 gols pró e a tabela da RSSSF (e a da Wikipédia, que cita a RSSSF), 15; a tabela "
               "do goalzz e do kooora (Web Archive, temporada c=1588) também dá 15 ao Al-Sahel e dá 14 gols contra ao "
               "Al-Qadsia (a da RSSSF dá 13 e não soma: 162 gols pró e 161 contra): o gol que falta é do Al-Sahel num dos "
               "dois jogos com o Al-Qadsia (Al-Sahel 0-2 Al-Qadsia, 29/10, e Al-Qadsia 4-0 Al-Sahel, 19/12, os dois com os "
               "autores da RSSSF), sem fonte que diga qual (o calendário do goalzz dessa temporada não foi guardado); "
               "ficam os jogos e a tabela publicada",
    "2014/15": "a tabela do artigo da Wikipédia tem outros números em 13 dos 14 clubes (sem fonte); a da RSSSF fecha com os "
               "jogos dela",
}

# ---- 2º parecer da revisão (30/12/2026, docs/revisao/kuw-1.md) ----
# KUW1-002 (alta): o vice de 2017/18 depois da punição da FIFA ao Al-Salmiya
_FIFA_2018 = ("a FIFA tirou 3 pontos do Al-Salmiya na liga 2017/18 em 23/06/2018, por dívida com o técnico (kora.com, "
              "23/06/2018, cópia do Web Archive: \"قرر الاتحاد الدولي لكرة القدم فيفا خصم ثلاث نقاط من نادي السالمية\"; o "
              "porta-voz da federação: o Al-Salmiya cai para 3º, trocando de lugar com o Al-Qadsia; a Wikipédia ar 2017-18 "
              "dá a mesma ordem e \"خسر نادي السالمية 3 نقاط بقرار من الفيفا في 24 يونيو 2018 ليصبح رصيده 30 نقطة\"); a "
              "tabela da RSSSF (kuw2018) é a de antes da punição")
VICE["2017/18"] = ("Al-Qadsia de Kuwait City", "Al-Qadsia, pela punição ao Al-Salmiya: " + _FIFA_2018)
# punições depois da tabela da fonte: temporada -> {clube: (pontos, motivo)}
PUNICAO: dict = {"2017/18": {"Al-Salmiya": (-3, _FIFA_2018)}}
# KUW1-013: jogo dado sem placar (D-59): (temporada, mandante, visitante) -> (vencedor, placar de campo, o texto da
# RSSSF, nota)
AWD_SEM_PLACAR: dict = {
    ("2003/04", "Al-Shabab de Ahmadi", "Al-Tadamon de Farwaniya"): (
        "Al-Shabab de Ahmadi", (2, 1), "abandoned at 2-1 and awarded to Al-Shabab (presumably by 3-0)",
        "abandonado em 2-1; o 3-0 é só o que a página presume, não o placar dado (D-59: vitória sem gols)"),
}
# KUW1-012: o mando trocado num jogo da RSSSF quando o ogol e o Soccerway dão os dois o mando invertido, no mesmo dia e
# com o mesmo placar (temporadas de três turnos: o mando não se deduz pelo returno): (temporada, data, mandante e
# visitante da RSSSF) -> motivo
MANDO_TROCADO: dict = {
    ("2008/09", "2008-11-10", "Al-Qadsia de Kuwait City", "Al-Nasr de Jleeb Al-Shuyoukh"): "temporada de três turnos",
    ("2008/09", "2009-04-11", "Al-Arabi de Kuwait City", "Al-Qadsia de Kuwait City"): "temporada de três turnos",
}
# KUW1-009: notas de jogo: (temporada, mandante, visitante) -> nota
NOTA_JOGO: dict = {
    ("1980/81", "Al-Salmiya", "Al-Arabi de Kuwait City"): (
        "a Wikipédia ar (1980-81) dá \"نادي السالمية × النادي العربي (1:4) ضربات جزاء ترجيحية\" (4-1 nos pênaltis, sem o "
        "placar do jogo); fica o 4-1 da RSSSF (\"Championship Playoff [Mar 5] Salmiya 4-1 Al-Arabi\"), sem 3ª fonte "
        "(Wikipédia en sem o jogo; o Web Archive do goalzz/kooora só guardou a tabela final das temporadas antigas)"),
}
# KUW1-006: grafias do mesmo jogador no mesmo clube e na mesma temporada (RSSSF e goalzz), juntas na mais usada (prova:
# o mesmo clube e a mesma temporada, e o nome que só muda na transliteração: "Al-", vogal, letra dobrada, acento, erro de
# digitação; revisao/KUW1/variantes_nomes.txt). Ficam separados os pares em que muda o nome (Hassan Salman e Hassan
# Suleyman, Nawwaf Al-Zaeir e Nawwaf Al-Zeid) ou entra um nome do meio (Mohamed Saeed Ajab, Hussein Ali Baba, Jarrah Ayed
# Al-Dhafiri): sem prova de que são o mesmo jogador. temporada -> {clube: {grafia: grafia que fica}}
GRAFIAS: dict = {
    "1999/00": {
        "Al-Jahra": {"Jassem Jaze'e": "Jassem Jazeh", "Khalaf Al-Salama": "Khalaf Salama"},
        "Al-Nasr de Jleeb Al-Shuyoukh": {"Moshel Nayef": "Meshel Nayef"},
        "Al-Qadsia de Kuwait City": {"Badr Al-Shemari": "Badr Al-Shemmari"},
        "Al-Tadamon de Farwaniya": {"Adullah Wabran": "Abdullah Wabran"},
        "Al-Yarmouk de Mishref": {"Hamad Othman": "Hamad Al-Othman", "Hamed Othman": "Hamad Al-Othman"},
        "Kazma": {"Abdullah Al-Duwaisan": "Abdullah Al-Duwaysan", "Isam Sakin": "Issam Sakin"},
        "Khaitan": {"Mohamed Al-Malla": "Mohamed Al-Mulla", "Omar Bakayoko": "Omar Bagayogo"},
    },
    "2000/01": {
        "Al-Qadsia de Kuwait City": {"Nhair Al-Shemmari": "Nheir Al-Shemmari"},
        "Kazma": {"Fahad Fahad": "Fahad Al-Fahad"},
    },
    "2001/02": {
        "Al-Nasr de Jleeb Al-Shuyoukh": {"Adel Fadel": "Adel Fadhel"},
        "Al-Qadsia de Kuwait City": {"Mohamed Ghaith": "Mohamed Al-Ghaith"},
        "Al-Sahel de Abu Halifa": {"Mshari Barak": "Meshari Barrak"},
    },
    "2002/03": {"Al-Qadsia de Kuwait City": {"Badr Al-Mutawa": "Badr Al-Motawah"}},
    "2003/04": {
        "Al-Arabi de Kuwait City": {"Jassem Al-Ouwayssi": "Jassem Al-Owayssi"},
        "Al-Fahaheel": {"Ahmed Al-Ousfour": "Ahmed Al-Asfour"},
        "Al-Jahra": {"Abdulaziz Al-Farraj": "Abdulaziz Farraj"},
        "Al-Qadsia de Kuwait City": {"Meshal A-Saeed": "Meshal Al-Saeed"},
        "Al-Salmiya": {"Abdulaziz Al-Ali": "Abdulaziz Ali", "Saeed Al-Kharazi": "Saeed Kharazi"},
        "Al-Tadamon de Farwaniya": {"Abbdulaziz Ashwan": "Abdulaziz Ashwan", "Adulaziz Ashwan": "Abdulaziz Ashwan"},
        "Khaitan": {"Yaaqoub Douma": "Ya'aqoub Douma"},
    },
    "2004/05": {
        "Al-Arabi de Kuwait City": {"Abdullah Al-Motawwah": "Abdullah Al-Mutawwah", "Khaled Kahalf": "Khaled Khalaf",
                                    "Ya'akoub Goma": "Yaakoub Gouma"},
        "Al-Jahra": {"Saad Nazal": "Saad Nazzal"},
        "Al-Kuwait": {"Abdulah Nahar": "Abdullah Nahar"},
        "Al-Qadsia de Kuwait City": {"Badr Al-Motawwah": "Badr Al-Mutawwah", "Badr Al-Mutawah": "Badr Al-Mutawwah",
                                     "Sido Traore": "Sido Traoré"},
        "Al-Sulaibikhat": {"Meshal zyab": "Meshal Zyab"},
        "Al-Tadamon de Farwaniya": {"Abdullah Mshaylah": "Abdullah Moshayleh", "Abdullah Mshayleh": "Abdullah Moshayleh"},
        "Al-Yarmouk de Mishref": {"Mubarak Al-Namsh": "Mubarak Al-Namash"},
        "Kazma": {"Marcio Hernández": "Marcio Hernandez"},
    },
    "2005/06": {
        "Al-Fahaheel": {"Ahmed Al-Omayr": "Ahmed Omayr"},
        "Al-Jahra": {"Abdulaiz Farraj": "Abdulaziz Farraj", "Abdulaziz Al-Farraj": "Abdulaziz Farraj",
                     "Adel Zaher": "Adel Al-Zaher"},
        "Al-Qadsia de Kuwait City": {"Nhair Al-Shemmari": "Nheir Al-Shemmari"},
        "Al-Tadamon de Farwaniya": {"Abdullah Msheylah": "Abdullah Mshaylah", "Fahad Ayed Al-Rashidi": "Fahad Ayedh Al-Rashidi"},
        "Al-Yarmouk de Mishref": {"Abdulaziz Al-Faylakawi": "Abdulaziz Faylakawi"},
    },
}
