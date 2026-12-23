"""Correções e casos especiais da liga do Iêmen, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a RSSSF não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada#assunto" para uma segunda nota).
- WIKI_CORRIGE: casas da matriz de resultados da Wikipédia com o clube trocado (o Iêmen não tem matriz: vazio).
- ARTILHEIRO_RSSSF: o artilheiro publicado na página da RSSSF de cada temporada.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1997/98", 1): ("[5-4 pen]\n  [NB: referee ordered penalty shoot-out 'in order to avoid trouble between fans' (?!)]",
                     "[5-4 pen; NB: referee ordered penalty shoot-out 'in order to avoid trouble between fans']",
                     "1ª rodada, Al-Ahli de Sanaa 1-1 Al-Sha'ab de Ibb: a nota da disputa de pênaltis (sem valor na tabela) "
                     "vem na linha de baixo, entre colchetes, no lugar dos autores; passa para a observação do jogo"),
    ("2005", 1): ("Sha'ab I  2-1 Shabab H", "Sha'ab I  2-1 Sha'ab H",
                  "17ª rodada: \"Shabab H\" é o Al-Sha'ab Hadramaut (\"Sha'ab H\" nas outras rodadas); com o \"Shabab\", o "
                  "Shabab Al-Jeel ficaria com 27 jogos e o Al-Sha'ab Hadramaut com 25, e com o Al-Sha'ab Hadramaut as duas "
                  "linhas da tabela da RSSSF fecham (26 jogos cada)"),
    ("2013/14", 1): ("[Mar301]", "[Mar 30]",
                     "\"[Mar301]\" é a data 30 de março (erro de digitação): sem a troca, ela virava os autores do jogo de "
                     "cima e o Al-Ahli de Sanaa 2-1 Al-Yarmuk Al-Rawda ficava com a data de 29 de março"),
    ("2002/03", 1): ("Anis al_Yafai", "Anis al-Yafai", "o nome do autor com \"_\" no lugar do hífen (erro de digitação)"),
    ("1999/00", 1): ("Ittihad I  1-0 Sha'ab  S ", "Ittihad I  1-0 Sha'ab S  ",
                     "4ª rodada, grupo 1: \"Sha'ab  S\" com dois espaços (o Al-Sha'ab de Sanaa, o único Sha'ab do grupo 1)"),
}
OGOL_CORRIGE: dict = {
    ("2021", "Al Ahli Hudayda"): {"clube": "Al-Hilal de Hodeida",
                                  "motivo": "o ogol chama o Al-Hilal de Hodeida de \"Al Ahli Hudayda\": o Al-Ahli de Hodeida não "
                                            "jogou a liga de 2021 (a tabela da RSSSF do grupo 2 tem o Al-Hilal), e os jogos do "
                                            "\"Al Ahli Hudayda\" no ogol são os do Al-Hilal na RSSSF (mesmos dias e adversários)"},
}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
RETOMADA: dict = {}
AWD_SEM_GOLS: set = set()
SEM_DATA_RODADA: dict = {}
VICE: dict = {}
ARTILHEIRO_RSSSF: dict = {}
WIKI_CORRIGE: dict = {}
TABELA_RSSSF: dict = {
    "2002/03": "a tabela da RSSSF do Al-Ahli de Sanaa (7-8-7, 22-20) e do Al-Ahli de Hodeida (5-9-8, 22-29) fecha com os "
               "jogos se o Al-Ahli de Hodeida x Al-Ahli de Sanaa da 15ª rodada for 1-0; a lista da rodada dá 0-1 (o placar "
               "invertido) e não há outra fonte com o jogo: fica o placar da lista",
    "1997/98#wiki": "a tabela da Wikipédia difere em 10 das 12 linhas (outra versão da tabela final, que põe o Al-Shula "
                    "em 3º, como a lista de campeões dela; a RSSSF põe o Al-Sha'ab de Ibb): fica a da RSSSF, a fonte das "
                    "tabelas de todas as temporadas; a RSSSF não tem os jogos para decidir",
    "2007#wiki": "a tabela da Wikipédia difere em 1 gol em 4 linhas: fica a da RSSSF, que fecha com os jogos",
    "2010/11#wiki": "a tabela da Wikipédia difere em 1 gol em 2 linhas (o Al-Ahli de Sanaa e o Al-Sha'ab de Ibb): fica a "
                    "da RSSSF (sem jogos para decidir)",
    "2013/14#wiki": "a tabela da Wikipédia difere em 7 linhas (de 1 a 2 resultados): fica a da RSSSF, que fecha com os jogos",
    "2023/24#ogol": "o ogol dá 0-0 em quatro jogos que a RSSSF tem com outro placar (três da 12ª rodada, em 01/01/2024, e "
                    "a volta da semifinal Al-Wahda de Sanaa x Al-Tadamun Hadramaut, 1-1 e pênaltis): fica a RSSSF, cujos "
                    "placares fecham as tabelas dos dois grupos (o 0-0 do ogol parece o registro sem placar do jogo)",
}
