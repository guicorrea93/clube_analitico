"""Correções e casos especiais da liga da Síria, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a RSSSF não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- WIKI_CORRIGE: casas da matriz de resultados da Wikipédia com o clube trocado (2010/11, os jogos da liga vêm dela).
- ARTILHEIRO_RSSSF: o artilheiro publicado na página da RSSSF de cada temporada.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1999/00", 1): ("Horriya     awd Jabala      [abandoned at 0-1 in 88' due to crowd trouble; \n"
                     "  [Ousama Al-Basha (19')]    score awarded as 0-1]",
                     "Horriya     awd Jabala      [awarded 0-1; abandoned at 0-1 in 88' due to crowd trouble]\n"
                     "  [Ousama Al-Basha (19')]",
                     "3ª rodada: o jogo abandonado aos 88 minutos com 0-1 tem a nota continuada na coluna da direita da "
                     "linha de baixo (\"score awarded as 0-1\"); fica dado 0-1 ao Jabala, como a tabela da RSSSF conta"),
    ("2004/05", 1): ("Abdulfattah Al-Agha 76}", "Abdulfattah Al-Agha 76]",
                     "1ª rodada, Al-Ittihad 5-0 Al-Horriya: a lista dos autores fecha com \"}\" no lugar de \"]\" (sem a "
                     "troca, a leitura dos autores seguia pelas linhas de baixo)"),
    ("2008/09", 1): ("Hottin     awd Ittihad    [abandoned at 0-3; result stood]",
                     "Hottin     0-3 Ittihad    [abandoned at 0-3; result stood]",
                     "10ª rodada: o jogo abandonado com 0-3 vem com \"awd\" e sem o \"awarded\"; a nota diz que o resultado "
                     "ficou (\"result stood\"): fica 0-3"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
# temporadas retomadas no ano seguinte: temporada -> (primeira rodada da retomada, motivo)
RETOMADA: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o vice da lista de campeões trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
# o artilheiro publicado na página da RSSSF ("Topscorer: Nidal Kdaymati (Teshrin) 15 goals"; "Topscorers: 1.Haytham
# Kajjo (Al-Jihad) 22"): temporada -> [(jogador, clube, gols)]. Vale sobre a soma dos gols com autor (em 2000/01 a soma
# dá 19 ao Kajjo; a página não tem os autores de todos os jogos dele). O de 1974/75 ("15 Fawez Shaharli") fica de fora,
# sem o clube.
ARTILHEIRO_RSSSF: dict = {
    "1987/88": [("Mahmoud Al-Sayed", "Al-Ittihad de Alepo", 12)],
    "1988/89": [("Nidal Kdaymati", "Teshrin", 15)],
    "1989/90": [("Abdulhalim Birini", "Homs Al-Fidaa", 13)],
    "1990/91": [("Osman Bawarshi", "Al-Wahda de Damasco", 12)],
    "1991/92": [("Mohamed Afash", "Al-Ittihad de Alepo", 19)],
    "1995/96": [("Momen Khalaf", "Al-Foutoua", 16)],
    "1996/97": [("Aref Agha", "Hottin", 24)],
    "1998/99": [("Haytham Kajjo", "Al-Jihad", 18)],
    "1999/00": [("Aref Al-Agha", "Hottin", 21)],
    "2000/01": [("Haytham Kajjo", "Al-Jihad", 22)],
    "2003/04": [("Rajaa Rafe", "Al-Ahli de Damasco", 24)],
}
# casas da matriz de resultados da Wikipédia com o clube trocado: (temporada, mandante, visitante na matriz) ->
# (mandante, visitante certos, motivo)
WIKI_CORRIGE: dict = {
    ("2010/11", "Al-Shorta de Damasco", "Al-Nawair"): (
        "Al-Shorta de Damasco", "Al-Taliya",
        "a matriz dá ao Al-Nawair 16 jogos (com um 1-3 fora contra o Al-Shorta) e ao Al-Taliya 14, e as tabelas da RSSSF e "
        "da Wikipédia dão 15 a cada um: com o 3-1 do Al-Shorta contra o Al-Taliya, as duas fecham (Al-Nawair 4-8-3, "
        "16-15; Al-Taliya 3-5-7, 12-21); os dois são de Hama e o Al-Nawair já tem o 1-1 com o Al-Shorta em casa"),
}
TABELA_RSSSF: dict = {
    "1979/80": "quadrangular final: a RSSSF dá 8 pontos ao Al-Horriya com 2 vitórias, 2 empates e 2 derrotas (seriam 6; os "
               "jogos da tabela de confrontos fecham as vitórias, os empates e os gols); fica o número da RSSSF, sem "
               "explicação (a ordem não muda)",
}
