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
                     "como \"abd\" (abandonado) e ficava fora; entra como jogo dado, com o 3-0 que a RSSSF presume "
                     "(\"presumably by 3-0\")"),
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
