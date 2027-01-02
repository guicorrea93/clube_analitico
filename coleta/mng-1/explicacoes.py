"""Correções e casos especiais da liga da Mongólia, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto da
  página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a RSSSF não marca: chave (temporada, mandante, visitante) -> {"gm", "gv",
  "campo", "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}.
- EXTRAS: os jogos das edições só com o pódio (as finais de 1987 e 1989): temporada -> [{"mandante", "visitante", "gm",
  "gv", "data", "fase", "motivo"}].
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1997", 1): ("Erchim          -       2:2     4:1     4:2     4:1     7:1     8:1 ",
                  "Erchim          -       2:2     4:1     4:2     4:1     7:1     8:0 ",
                  "1º turno, Erchim x Hurmastyn Ezed: a casa do Erchim dá 8:1 e a do Hurmastyn Ezed, 0:8; com 8-0 fecham a "
                  "tabela do turno (Erchim 29-7, Hurmastyn Ezed 3-22) e a geral (52-15 e 11-37), e a matriz da Wikipédia "
                  "dá 0-8"),
    ("2009", 1): ("[Aug 1]\nErchim           2-3 Khangarid",
                  "[?]\nErchim           2-3 Khangarid",
                  "1ª fase, 6ª rodada: a RSSSF dá ao Erchim x Khangarid a data de 1/8, mas os dois jogaram nesse dia pela 4ª "
                  "rodada (Khangarid 2-5 Selenge Press e Erchim 2-5 Khasiin Khulguud) e os outros jogos da 6ª rodada são "
                  "de 8 a 10/8: a data está errada (talvez 11/8) e o jogo fica sem a data"),
    ("2022/23", 1): ("[annulled; originally awarded 0-3,\nBCH Lions             2-10 Tuv Buganuud            Ulaanbaatar City "
                     "forfeited]",
                     "[annulled; originally awarded 0-3, Ulaanbaatar City forfeited]\nBCH Lions             2-10 Tuv Buganuud",
                     "o fim da nota do jogo anulado do Ulaanbaatar City vem na coluna da direita da linha de baixo, a do "
                     "BCH Lions 2-10 Tuv Buganuud: a nota volta para o jogo dela"),
    ("2024/25", 1): ("[awarded 0-4; match abandoned after 10' when\n[Sep 14]                                           Tuv "
                     "Azarganuud had insufficiently many players\nKhovd                  3-4 Khoromkhon              left; "
                     "score at abandonment presumably 0-1 or\nHunters                1-1 FC Ulaanbaatar          0-4]",
                     "[awarded 0-4; match abandoned after 10' when Tuv Azarganuud had insufficiently many players left; "
                     "score at abandonment presumably 0-1 or 0-4]\n[Sep 14]\nKhovd                  3-4 Khoromkhon\n"
                     "Hunters                1-1 FC Ulaanbaatar",
                     "a nota do jogo dado Tuv Azarganuud x Khangarid continua na coluna da direita das três linhas de "
                     "baixo (a da data de 14/9 e as de dois jogos): a nota volta para o jogo dela"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# a rodada que repete outra: temporada -> {fase: (rodada, motivo)}
RODADA_REPETIDA: dict = {}
# o vice da lista de campeões trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "2008": "a tabela da RSSSF dá 10 pontos ao Ulaanbaataryn Unaganuud com 4 vitórias, 1 empate e 9 derrotas (seriam 13) e "
            "9 ao Ulaanbaataryn Mazaalaynuud com 1-3-10 (seriam 6); os jogos fecham com as vitórias, os empates e os gols da "
            "tabela, e a Wikipédia copia com \"-3 points?\" e \"+3 points?\". Os 3 pontos passariam do 3-1 do Ulaanbaataryn "
            "Unaganuud sobre o Mazaalaynuud (12ª rodada) se o jogo tivesse sido dado ao Mazaalaynuud, mas nenhuma fonte diz "
            "isso: fica o número da RSSSF, sem explicação (não muda o mata-mata: os dois ficaram fora dos 4 primeiros). As "
            "notas \"[31-25?]\" e \"[41-51?]\" da RSSSF põem em dúvida os gols do Khoromkhon e do Ulaanbaataryn "
            "Unaganuud; os jogos dão os números da tabela (32-25 e 40-51)",
}
EXTRAS: dict = {
    "1987": [{"mandante": "Sükhbaatar", "visitante": "Khuch", "gm": 5, "gv": 0, "data": "1987-09-06", "fase": "Final",
              "motivo": "a final, da página da RSSSF (\"6- 9  Sukhe-Bator   5-0   'Strength'\", dia 6 do mês 9; fonte: "
                        "Xinhua); a lista de campeões dá o mesmo placar; o mando não é conhecido"}],
    "1989": [{"mandante": "Khudulmur", "visitante": "Sükhbaatar", "gm": 1, "gv": 0, "data": None, "fase": "Final",
              "motivo": "a final, da página da RSSSF (\"Khudulmur (Ulan-Bator) - Suhbaator - 1-0\"; fonte: Deutsches "
                        "Sportecho, 13/9/1989), sem a data; o mando não é conhecido"}],
}
# o artilheiro da Wikipédia en ("Mongolian Premier League", Top goalscorers, lida em 30/12/2026), a segunda fonte da
# soma dos gols com autor (D-75): temporada -> (jogador como a soma o escreve, gols). 2003: a Wikipédia escreve "Davaagiin
# Bayarzorig" e a lista da RSSSF (mong03, Topscorers) "Bayarzorig (Khangarid) 24"; os jogos da RSSSF, "Bajarzorig"
ARTILHEIRO_WIKI: dict = {"2003": ("Bajarzorig", 24)}
# o mando da lista da RSSSF trocado, quando duas outras fontes dão o outro (MNG1-002, revisão de 02/01/2027): chave
# (temporada, data, mandante, visitante da lista) -> motivo. 2024/25, 10ª rodada: o ogol (jogos 10814377, 10814376 e
# 10814378) e o Soccerway (int.soccerway.com/mongolia/premier-league-2024-2025/results/) dão o outro mando nos três; são
# os únicos da temporada em que o Soccerway diverge da lista. Os outros mandos que só o ogol dá (2012, 2013, 2021-0074,
# 202425-0001 e 0005) ficam como na lista: sem segunda fonte
_M = "mando pelo ogol e pelo Soccerway (a lista da RSSSF dá o outro)"
MANDO: dict = {
    ("2024/25", "2025-03-15", "FC Ulaanbaatar", "SP Falcons"): _M,
    ("2024/25", "2025-03-15", "Brera Ilch", "Khoromkhon"): _M,
    ("2024/25", "2025-03-16", "Khangarid", "Khovdyn Khuleguud"): _M,
}
# nota por jogo: chave (temporada, data, mandante, visitante) -> nota (MNG1-003: 2007, dois jogos do UB United no mesmo
# dia, como a página dá; não há outra fonte com as datas de 2007)
_UB = "a página dá dois jogos do UB United no mesmo dia (um dos dois deve ser de outro dia, que não se sabe)"
NOTA_JOGO: dict = {
    ("2007", "2007-07-28", "Ulaanbaataryn Unaganuud", "UB United"): _UB,
    ("2007", "2007-07-28", "Khoromkhon", "UB United"): _UB,
    ("2007", "2007-08-24", "UB United", "Ulaanbaataryn Unaganuud"): _UB,
    ("2007", "2007-08-24", "UB United", "Khoromkhon"): _UB,
}
# grafias do mesmo jogador no mesmo clube e na mesma temporada com uma letra a mais ou trocada (regra comum de
# 02/01/2027, D-313): chave (temporada, clube, grafia) -> a grafia mais usada. Lista de todos os pares parecidos do pacote
# (só este na liga)
GRAFIAS: dict = {
    ("2003", "Ulaanbaataryn Mazaalaynuud", "Garmagnaj"): "Gardmagnaj",   # 2 gols como "Gardmagnaj", 1 como "Garmagnaj"
}
