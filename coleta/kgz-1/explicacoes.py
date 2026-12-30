"""Correções e casos especiais da liga do Quirguistão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- CORTE: trechos da página que não entram (temporada -> marcas do começo; o trecho vai até a próxima linha em branco
  tripla).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a fonte não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- NOTA_CLUBE, OBS_LINHA: notas de todas as linhas de um clube e de uma linha da classificação (notas_clube junta as duas).
- REBAIXADO e NAO_REBAIXADO (revisão do rebaixamento, 30/12/2026): temporada -> {clube: nota com a prova}; o
  importar.py (rebaixamento) marca ou desmarca o "rebaixado" da classificação final.
- MANDO_OGOL (pendências de fonte, 30/12/2026): (temporada, data, mandante, visitante na RSSSF) -> o jogo no ogol; o
  mando do ogol onde a lista da RSSSF repete o mando do par (parte2.py, 2013).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1996", 1): ("METALLURG - AIK  1:0 (55' Farhat Haitbaev)", "Metallurg - AiK  1:0 (Farhat Haitbaev'55)",
                  "o jogo de ouro do título com o minuto antes do nome e os clubes em maiúsculas: no formato das outras "
                  "linhas"),
    ("1998", 1): ("Dinamo S             awd Dinamo A              [awarded, bad conditions for referees' work]",
                  "Dinamo S             awd Dinamo A              [awarded 0-3, bad conditions for referees' work]",
                  "o jogo dado sem o placar: a tabela da Zona Norte só fecha com a vitória do Dinamo Alamedin (o Dinamo "
                  "Sokuluk fica com 1 vitória, 1 empate e 8-41, e o Alamedin com 4 vitórias e 19-24, como na tabela)"),
    ("2007", 1): ("Lokomotiv         awd Aviator-AAL            [awarded 0-0 win to Lokomotiv;\n"
                  "[Jun 27]                                      abandoned at 2-2 in 89' as\n"
                  "Zhashtik-Ak-Altin 2-2 Abdish-Ata              Aviator walked off; annulled]",
                  "Lokomotiv         awd Aviator-AAL            [awarded 0-0 win to Lokomotiv; abandoned at 2-2 in 89' "
                  "as Aviator walked off; annulled]\n[Jun 27]\nZhashtik-Ak-Altin 2-2 Abdish-Ata",
                  "a nota do jogo anulado do Aviator-AAL continua na coluna da direita das duas linhas de baixo, e a "
                  "leitura levava junto o Zhashtik-Ak-Altin 2-2 Abdish-Ata de 27/6 (com ele, os 144 jogos)"),
    ("2003", 1): ("Ak Bula 0-3 RUOR    [awraded]", "Ak Bula 0-3 RUOR    [awarded]",
                  "\"awraded\" no lugar de \"awarded\" (o jogo dado, como os outros da fase final com placar 3-0)"),
    ("2008", 1): ('Championship Playoff ("Golden Match") [stadion Spartak, Bishkek; Oct 26]',
                  'Golden Match [Oct 26]',
                  "o título do jogo de ouro do título (no estádio Spartak, em Bishkek) passa da largura que a leitura "
                  "aceita para título"),
}
CORTE: dict = {}
# os jogos dados que a página não lista um a um: temporada -> {"jogos": [(mandante, visitante, gm, gv)], "nota" (o texto
# da RSSSF), "motivo"}
DADOS_SEM_LISTA: dict = {
    "2005": {"jogos": [("Abdysh-Ata Kant", "Al Fagir Aravan", 3, 0), ("Kyrgyzstan U-21", "Al Fagir Aravan", 3, 0),
                       ("Al Fagir Aravan", "Zhashtyk-Ak-Altyn Kara-Suu", 0, 3), ("RUOR-Guardia Bishkek", "Al Fagir Aravan", 3, 0),
                       ("Dordoi Bishkek", "Al Fagir Aravan", 3, 0), ("Al Fagir Aravan", "Dordoi Bishkek", 0, 3),
                       ("Alga Bishkek", "Al Fagir Aravan", 3, 0), ("Al Fagir Aravan", "Alga Bishkek", 0, 3),
                       ("Alay Osh", "Al Fagir Aravan", 3, 0), ("Al Fagir Aravan", "Alay Osh", 0, 3)],
             "nota": "Al Fagir Aravan withdrew after playing 4 matches and started playing at the second level; their "
                     "remaining matches of the first quarter of the season were awarded 0-3 defeats against them.",
             "motivo": "jogo do 1º e do 2º turnos dado 0-3 contra o Al Fagir, que desistiu depois de 4 jogos (RSSSF: "
                       "\"their remaining matches of the first quarter of the season were awarded 0-3 defeats against "
                       "them\"); a página não lista esses jogos: os 10 que faltam nos dois turnos, sem a data (com eles a "
                       "tabela do Al Fagir fecha: 14 jogos, 1 vitória, 4-38)"},
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# as tabelas de confrontos em que a tabela final não conta os gols dos W.O. ("+:-"): temporada -> os títulos (o bloco da
# página) delas; o jogo fica sem placar, com o vencedor (nas outras, 1992 a 1994, 1996 e a segunda fase de 1995, as
# tabelas contam 3-0: os gols dos W.O. fecham a conta)
WO_SEM_GOLS: dict = {"1995": {"Zone A", "Zone B"}}
# o W.O. da tabela de confrontos que foi a derrota dos dois: chave (temporada, mandante, visitante) -> motivo; o jogo fica
# sem placar e a tabela conta a derrota e os 3 gols contra para os dois
DERROTA_DUPLA: dict = {
    ("1994", "FC Jalal-Abad", "Uchkun Kara-Suu"): (
        "a RSSSF: \"two were apparently awarded against both teams\"; a tabela de confrontos dá \"-:+\" (W.O. para o "
        "Uchkun), mas a tabela final dá ao Uchkun 3 vitórias e 10-59, que só fecham com a derrota dele também neste jogo; a "
        "outra derrota dupla da nota não aparece nos números"),
}
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o artilheiro pela lista da página (a soma dos gols com autor fica abaixo): temporada -> (jogador, clube, gols, fonte)
ARTILHEIRO: dict = {}
# o vice trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1994": "a tabela da Wikipédia traz os \"real goals\" da RSSSF (sem os gols dos W.O.); fica a tabela principal da RSSSF, "
            "que conta 3-0 nos W.O. e fecha com os jogos",
    "1995": "na Zona B, a tabela de confrontos dá uma vitória a mais ao Alai Gulcha (o SKA-Alay) e uma a menos ao Dinamo Osh "
            "(1 gol de diferença para cada um): um dos dois jogos do par (Alai Gulcha 3-2 Dinamo Osh, Dinamo Osh 0-1 Alai "
            "Gulcha) deve ter o placar invertido, sem dizer qual; ficam os confrontos",
    "1996": "a tabela de confrontos não fecha com a tabela final em 5 clubes (SKA-Alay, Rotor e Alga com uma vitória a "
            "mais, Neftchi com duas a menos e Dinamo-Manas-SKIF com uma a menos, e os gols de 2 a 5): casas trocadas, sem "
            "dizer quais; sem outra fonte (a Wikipédia só tem a tabela), ficam os confrontos",
    "1998": "na Zona Sul, os jogos dão ao Energetik uma vitória a menos, ao Aldiyer uma a mais e ao Svetotekhnika um empate "
            "no lugar de uma vitória, com os mesmos gols: resultados de jogos dados que a página não diz; ficam os jogos",
    "2003": "na Zona Sul, a tabela conta o Alay 0-0 Neftchi KPK como vitória do Alay por 3-0 (o Alay com 8 vitórias e 20-17, "
            "o Neftchi com 1 empate e 41 gols contra), provavelmente um jogo dado que a página não marca; na Zona Norte, "
            "1 gol de diferença no Issyk-Kul (o Kol Tor), no Orto-Nur e no FC Talas (o Manas Ordo); ficam os jogos",
    "2010": "o ogol troca os placares dos dois jogos entre o Abdysh-Ata e o Alga (5-0 em casa e 0-3 fora; a RSSSF dá 3-0 e "
            "0-5, que fecham a tabela); a tabela da Wikipédia dá 43 gols pró ao Dordoy, e a da RSSSF 49 (que fecha)",
    "2011": "a tabela da Wikipédia conta os 10 jogos restantes do Isik-Köl, que desistiu, como vitórias por 3-0 dos "
            "adversários (20 jogos por clube); a RSSSF só conta os jogos disputados (\"their record remained valid\"): fica a "
            "RSSSF",
    "2017": "o ogol inverte os placares dos dois Kyrgyzaltyn (Kara-Balta) x Alga (1-2 e 1-2; a RSSSF dá 2-1 e 2-1, que "
            "fecham a tabela); a tabela da Wikipédia dá 15 gols contra ao Dordoy, e a da RSSSF 18",
    "2020": "a matriz da Wikipédia dá Abdysh-Ata 1-5 Neftchi em 1/10 e a tabela dela os números desse placar; a RSSSF e o "
            "ogol dão 0-0, que fecha a tabela da RSSSF",
    "2021": "a tabela da Wikipédia tem outros números no Abdysh-Ata e no Alay; fica a da RSSSF, que fecha com os jogos",
    "2023": "a tabela da Wikipédia tem 1 gol de diferença no Ilbirs e no OshMU; fica a da RSSSF, que fecha com os jogos",
    "2024": "a tabela da Wikipédia tem 1 gol a mais pró e contra no OshMU e no Kyrgyzaltyn; fica a da RSSSF, que fecha "
            "com os jogos",
    "2025": "a matriz de resultados da Wikipédia tem 24 casas com o placar invertido ou de outro jogo; a RSSSF e o ogol "
            "concordam em todos os 177 jogos casados",
    "2026": "o Abdış-Ata x Bars de 9/5 (2-1 em campo) foi dado ao Bars sem gols (RSSSF: \"Awarded 0-0 win to Bars, Abdış-Ata "
            "fielded a suspended player\"), e a tabela da RSSSF conta a vitória sem os gols; a da Wikipédia conta 3-0; o "
            "ogol dá os dois Talant x Asia Talas com o mando trocado (o mesmo resultado)",
}
# refundação, dois clubes (D-29 a 2; como o Kokand 1912 do uzb-1, D-135 a; decisão do Guilherme de 24/12/2026): a nota
# nos dois
_ALGA = ("o Alga de hoje, o Alga (2010), se diz o mesmo clube do Alga Bishkek (fundado em 1947; Wikipédias en e ru), mas "
         "o clube foi dissolvido em 2006 e recriado em 2010 (\"История футбольных клубов\": \"расформирован\", "
         "\"воссоздан\"; Wikipédia ru: \"прекратил существование\", \"был возрождён\"): dois cadastros pela regra da "
         "refundação (D-29 a; decisão do Guilherme de 24/12/2026)")
_ALA_TOO = ("o Ala-Too (2012) se dizia o mesmo clube do Ala-Too Naryn de 1992, mas o clube foi dissolvido depois de 1992 e "
            "\"revived in 2012 as a farm club to Dordoi Bishkek\" (Wikipédias en e ru): dois cadastros pela regra da "
            "refundação (D-29 a; decisão do Guilherme de 24/12/2026)")
NOTA_CLUBE = {
    "Alga Bishkek": _ALGA, "Alga (2010)": _ALGA,
    "Ala-Too Naryn": _ALA_TOO, "Ala-Too (2012)": _ALA_TOO,
    "Alga (1993)": "o segundo time do Alga em 1993 (RSSSF: \"Alga Bishkek split in Alga and Alga-RIIF\"; a \"История "
                   "футбольных клубов\" o põe num bloco à parte, «Алга» (1993)); o time principal, o Alga-RIIF, é o Alga "
                   "Bishkek (decisão do Guilherme de 24/12/2026)",
}
OBS_LINHA = {
    ("1993", "Alga Bishkek"): "com o nome Alga-RIIF, o time principal do Alga (\"История футбольных клубов\": \"1993 "
                              "Высшая лига (17) 1 «Алга-РИИФ»\" na linha do clube; Wikipédia ru: \"первая команда в том "
                              "году называлась «Алга»-РИИФ\"); a RSSSF conta o título à parte (decisão do Guilherme de "
                              "24/12/2026)",
}


def notas_clube(tp: str, c: str) -> list[str]:
    """As notas de uma linha da classificação: a da linha (OBS_LINHA) e a do clube (NOTA_CLUBE)."""
    return [n for n in (OBS_LINHA.get((tp, c)), NOTA_CLUBE.get(c)) if n]

# Revisão do rebaixamento (30/12/2026): o importar.py só marcava quem tinha "Relegated" na linha da tabela; ficavam de
# fora quem perdeu a repescagem e o rebaixado que só a Wikipédia dá. Fica rebaixado só quem a página prova, conferido
# contra a 1ª divisão do ano seguinte. Ficam como estão: 1993 ("No teams promoted"), 1997 ("No relegation this
# season"), 2004 ("Promotion/relegation is based on the financial criteria"), os que desistiram (a maioria dos que
# somem de um ano para outro), o FC-95 de 2013 e o Manas de 2014 (só a Wikipédia dá "relegated"; em 2013 o último, o
# FC-96/Manas, ficou, e o Manas de 2014 está na liga de 2015) e o Kyrgyzaltyn de 2022 (a Wikipédia dá o Kara-Balta
# rebaixado, mas o Kyrgyzaltyn está na liga de 2023).
REBAIXADO: dict = {
    "1995": {"Ak-Maral Tokmak": "rebaixado: 5º da Zona A, jogou a repescagem (\"Promotion/relegation play-off\", zona "
                                "norte) e ficou em 6º; só o Rotor, o Dinamo e o KVT Khimik ficaram (RSSSF kyrg95: "
                                "\"Promoted for 1996 First Division: Rotor, Dinamo and KVT Khimik\"); não está na liga de "
                                "1996"},
    "2009": {"Ata-Spor": "rebaixado: o último (Wikipédia, artigo da temporada: \"relegated = Ata Spor\", \"R\" no 9º; a "
                         "RSSSF kyrg09 não marca; não está na liga de 2010)"},
}
NAO_REBAIXADO: dict = {
    "1999": {"FC Jalal-Abad": "a RSSSF (kyrg99) dá o Dinamo Jalal-Abad \"Expelled and Relegated\", mas o clube está na "
                              "liga de 2000 (o Dinamo KPK Jalal-Abad, 9º; a Wikipédia usa o mesmo código, DJA, e não dá "
                              "rebaixado em 1999): readmitido"},
}

# Pendências de fonte (30/12/2026): o mando dos pares de 2013 (primeira fase, parte2.py) em que a lista da RSSSF põe o
# mesmo clube em casa nos dois jogos; o calendário do ogol de 2013 (edição 58418) dá o 1º jogo com o mando virado e o 2º
# como a RSSSF. Chave (temporada, data, mandante e visitante na RSSSF) -> o jogo no ogol
MANDO_OGOL: dict = {
    ("2013", "2013-05-18", "Alga (2010)", "FC-95"): "FC 95 0-4 FC Alga, 18/05/2013",
    ("2013", "2013-05-22", "Dordoi Bishkek", "Ala-Too (2012)"): "FK Plaza 1-1 Dordoi Bishkek, 22/05/2013",
    ("2013", "2013-06-07", "Ala-Too (2012)", "FC-95"): "FC 95 1-2 FK Plaza, 07/06/2013",
    ("2013", "2013-06-11", "Abdysh-Ata Kant", "KG United"): "FC 96 0-12 Abdish-Ata Kant, 11/06/2013",
}
