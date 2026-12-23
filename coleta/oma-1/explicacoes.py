"""Correções e casos especiais da liga omanita, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a fonte dos jogos não marca: chave (temporada, mandante, visitante) -> {"gm",
  "gv" (o placar dado), "campo" (o de campo, quando a fonte tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- EXTRAS: jogos que a página não deixa ler (o desempate do título de 1994/95, com o placar do intervalo no meio e os
  autores em colunas; a decisão de 1975/76, só numa nota da lista de campeões): temporada -> [jogos].
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2015/16", 1): ("\nRoud 4", "\nRound 4", "o título da 4ª rodada escrito \"Roud 4\" (os 7 jogos ficavam sem a rodada)"),
    ("1998/99", 1): ("Yasser Saeed 90,Mustaph Al-Haddaoui 5", "Yasser Saeed 90; Mustaph Al-Haddaoui 5",
                     "Fanja 2-2 Al-Suwaiq (5ª rodada): falta o \";\" entre os lados (Yasser Saeed é do Fanja: o gol dele "
                     "na 2ª rodada, Fanja 1-2 Zofar; 2 autores de cada lado)"),
    ("1998/99", 2): ("Khaled Jassem 53,Jassem Ibrahim 66", "Khaled Jassem 53; Jassem Ibrahim 66",
                     "Al-Suwaiq 3-1 Sohar (12ª rodada): falta o \";\" antes do autor do Sohar (Jassem Ibrahim marcou pelo "
                     "Sohar na 1ª e na 11ª rodadas)"),
    ("1998/99", 3): ("[Shoaib Mohamed 68, Dawood Suleyman 69; Tareq Thani 8, Akbar Eid 30, Sharafeddine Ramadan 52]",
                     "[Tareq Thani 8, Akbar Eid 30, Sharafeddine Ramadan 52; Shoaib Mohamed 68, Dawood Suleyman 69]",
                     "Ittihad 3-2 Sohar (8ª rodada): os lados dos autores vêm trocados (2 antes do \";\" e 3 depois; Dawood "
                     "Suleyman é do Sohar: os gols dele na 1ª, 3ª e 5ª rodadas)"),
    ("1999/00", 1): ("Fouad Samhan (26']", "Fouad Samhan (26')]",
                     "Oruba 4-2 Sohar (9ª rodada): falta o \")\" do minuto do último autor"),
}
OGOL_CORRIGE: dict = {
    ("2019/20", "Al-Ahli Muscat"): {
        "clube": "Muscat",
        "motivo": "o ogol chama o Muscat Club de \"Al-Ahli Muscat\" em 2019/20 (os 26 jogos do Muscat da RSSSF, com o mesmo "
                  "adversário e a mesma data: \"Muscat 1-3 Saham\" na 1ª rodada, em 15/09/2019); o Ahli Sidab não jogou a "
                  "1ª divisão em 2019/20"},
    **{(tp, "Al-Shabab Seeb"): {
        "clube": "Al-Seeb",
        "motivo": f"em {tp} o ogol põe o Al-Seeb com o nome e o id do Al-Shabab (\"Al-Shabab Seeb\", 56419): o Al-Shabab não "
                  "jogou a 1ª divisão nesse ano (a tabela da RSSSF tem o Seeb e não o Al-Shabab) e os 26 jogos do "
                  "\"Al-Shabab Seeb\" são os do Seeb na RSSSF (mesmos adversários, datas e placares)"}
       for tp in ("2019/20", "2021/22", "2022/23")},
}
AWD: dict = {}
JOGO_CORRIGE: dict = {
    ("2025/26", "2026-05-23", "Ibri", "Al-Seeb"): {
        "mandante": "Al-Seeb", "visitante": "Ibri", "gm": 7, "gv": 1,
        "motivo": "o ogol dá \"Ibri Club 7-1 Al-Seeb\" na 26ª rodada; o Sportytrader dá \"Al-Seeb vs Ibri\", 7-1, em 23/05/2026 "
                  "(o turno em Ibri foi o 1-0 do Ibri em 07/02/2026), e a tabela da RSSSF (Al-Seeb 59-14 e uma derrota; "
                  "Ibri 27-52) só fecha com a vitória do Al-Seeb por 7-1: mando e placar invertidos no ogol"},
    ("2025/26", "2025-09-20", "Al-Rustaq", "Bahla"): {
        "gm": 0, "gv": 1, "data": "2025-09-25",
        "motivo": "o ogol dá Al-Rustaq 0-0 Bahla em 20/09/2025; o Sportradar (statshub, 3ª rodada) e o Planet Sport dão "
                  "Al-Rustaq 0-1 Bahla em 25/09/2025 (0-1 no intervalo), e a tabela da RSSSF (Bahla 12-4-10 39-32, Al-Rustaq "
                  "3-6-17 24-46) só fecha com a vitória do Bahla"},
}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
EXTRAS: dict = {
    "1975/76": [{"mandante": "Fanja", "visitante": "Rowi", "gm": 4, "gv": 0, "fase": "Final", "fonte": "RSSSF",
                 "fonte_id": "omanchamp",
                 "motivo": "a decisão do título, da nota da lista de campeões da RSSSF (\"Fanja defeated Rowi 4-0 to claim "
                           "the title\"), sem a data; o mando não é conhecido (fica a ordem da nota)"}],
    "1994/95": [{"mandante": "Sur", "visitante": "Al Seib", "gm": 2, "gv": 1, "fase": "Desempate do título",
                 "fonte": "RSSSF", "fonte_id": "oman95", "data_ogol": "F", "publico": 15000,
                 "gols": [(0, "Mohamed Khamis", 82, "normal"), (0, "Yousef Saleh", 87, "normal"),
                          (1, "Hammoud Khalfan", 90, "normal")],
                 "motivo": "desempate do título entre os dois primeiros, empatados com 58 pontos (RSSSF: \"Championship "
                           "Playoff: Sur 2-1 (0-0) Al Seib [Att: 15,000]\", com os autores em colunas; a data é a do ogol, "
                           "que tem o mesmo jogo e o mesmo placar)"}],
}
TABELA_RSSSF: dict = {
    "1996/97": "a RSSSF avisa que o saldo de gols da tabela está errado (\"Note: goal difference incorrect\": 317 gols pró e "
               "310 contra); sem outra fonte, ficam os números dela; os 24 jogos das 4 rodadas não bastam para conferir",
    "1997/98": "a linha do Al-Oruba na RSSSF (16 jogos, 9-6-3, 25-20, 27 pontos) não fecha (9-6-3 são 18 jogos e 33 "
               "pontos); a Wikipédia dá 9-6-1; 6-9-1 fecharia os 16 jogos e os 27 pontos (a ordem da tabela, 3º atrás do "
               "Sur com 28), mas a tabela inteira também não fecha (59 a 62 vitórias para 56 a 58 derrotas, 249 gols pró "
               "e 247 contra): ficam os números da RSSSF, sem o ajuste de pontos (SEM_AJUSTE)",
    "1999/00": "a 14ª rodada é \"[Mar 10-13]\": os jogos dela ficam em 10/03/2000, o primeiro dia; o Al-Nasr e o Sohar "
               "aparecem com dois jogos nesse dia (o Al-Nasr 3-1 Sohar da 10ª rodada, adiado para 10/03, e os da 14ª, "
               "jogados entre 10 e 13/03)",
    "2010/11": "a matriz de resultados da Wikipédia (a única fonte dos jogos) não fecha a tabela da RSSSF em 3 clubes "
               "(Al-Oruba de Sur 14-4-4 nos jogos e 12-4-6 na tabela, Ahli Sidab e Al-Tali'aa): uns dois ou três "
               "placares errados na matriz, que a tabela da própria Wikipédia também não confirma; sem outra fonte dos "
               "jogos, ficam os da matriz e a tabela da RSSSF; a tabela da Wikipédia dá ao Al-Nasr 5-7-10 (a RSSSF, 4-7-11, "
               "que fecha com os 19 pontos)",
    "2018/19": "o calendário do ogol tem só 90 dos 182 jogos e 51 placares diferentes dos da RSSSF (16 invertidos); a "
               "RSSSF fecha a tabela final com os seus jogos: fica ela",
    "2025/26": "só o ogol tem os jogos (a RSSSF só a tabela; a Wikipédia não tem o artigo): com o 7-1 do Al-Seeb sobre o "
               "Ibri corrigido (JOGO_CORRIGE), a tabela da RSSSF ainda não fecha em 10 clubes (uma vitória a mais ou a "
               "menos e 1 ou 2 gols cada um: uns 5 ou 6 placares invertidos no ogol, como o do Al-Seeb, que só uma "
               "terceira fonte com os jogos pode apontar); ficam os placares do ogol e a tabela da RSSSF",
}
# linhas da tabela da RSSSF sem o ajuste de pontos (os números não fecham por erro da fonte, não por punição)
SEM_AJUSTE: set = {("1997/98", "Al-Oruba de Sur")}
