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
- ARTILHEIRO_CONFERE / ARTILHEIRO_FORA (30/12/2026, D-75: artilheiro só com duas fontes que se conferem): o artilheiro
  da lista de campeões da Wikipédia entra só quando outra fonte dá o mesmo jogador com os mesmos gols (temporada ->
  a segunda fonte); nas outras temporadas fica de fora, com o motivo na observação da edição.
- NOME_JOGADOR: duas grafias do mesmo jogador nos autores da RSSSF (2002/03, 2003/04 e 2005): chave (clube, nome na
  RSSSF) -> nome único. Só no mesmo clube, nas mesmas páginas, onde só a transliteração do nome árabe muda (o "y" ou
  "i" final, a consoante dobrada, "Omar"/"Umar", "Nassir"/"Nasir", a inicial do meio).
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
_TOPS = "RSSSF (yementops: lista de artilheiros, atualizada em 16/12/2003"
ARTILHEIRO_CONFERE: dict = {
    "1991/92": _TOPS + ", \"Sharaf Mahfud, Tilal, 30\")",
    "1993/94": _TOPS + ", \"Muhammad Al-Azazy, Zohra Sanaa, 19\")",
    "1994/95": _TOPS + ", \"Jiab Bashafaay, Hassan, 25\")",
    "1996/97": _TOPS + ", \"Jameel Maktry, Shamsan, 21\")",
    "1997/98": _TOPS + ", \"Adel Al-Salimi, Ahly Sanaa, 20\")",
    "1998/99": _TOPS + ", \"Fathi Jabir, Tilal, 22\")",
    "1999/00": _TOPS + ", \"Adel Al-Salimi, Ahly Sanaa, 17\"; e yemen00: \"Topscorer: Adel al-Salimi (al-Ahli Sana) 17 "
                       "goals\")",
    "2000/01": _TOPS + ", \"Ali Al-Nuno, Ahly Sanaa, 24\")",
    "2002": _TOPS + ", \"2001/02 Adel Al-Salimy, Ahly Sanaa, 18\": a temporada de janeiro a junho de 2002)",
    "2002/03": _TOPS + ", \"Fikri Al-Habishi, Shaab Ibb, 13\"; e yemen03: \"Topscorers: Fikri al-Habishi (Sha'ab I) "
                       "13\")",
    "2003/04": "RSSSF (yemen04: \"Topscorers: 15 Yourdanus (Saqr)\")",
    "2005": "national-football-teams.com (Al-Saqr Ta'izz 2005, Division 1 / 2nd Rank: \"Abay, Yordanos\", 16 gols; "
            "https://www.national-football-teams.com/club/3137/2005_2/Al_Saqr_Ta_Izz.html, consultado em 02/01/2027; a "
            "página bloqueia a cópia por robô) (D-324); a soma dos autores da RSSSF (yemen05) também dá 16 ao Yordanos "
            "Abay, o maior, mas cobre 457 dos 490 gols (93%, menos de 95%: não conta como fonte); a tabela \"Top scorers "
            "by season\" do mesmo artigo da Wikipédia dá 15",
    "2006": "national-football-teams.com (Al-Sha'ab Ibb 2006, Division 1: Fekri Al-Hubaishi, 26 gols; "
            "https://www.national-football-teams.com/club/2979/2006/Al_Sha_Ab_Ibb.html)",
}
_SO_WIKI = "artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada"
ARTILHEIRO_FORA: dict = {
    "1990/91": _SO_WIKI + "; a yementops começa em 1991/92)",
    "2007": _SO_WIKI + "; procurado em 30/12/2026 no national-football-teams.com, que não dá gols ao Al-Hilal de "
                       "Hodeida de 2007)",
    "2007/08": _SO_WIKI + "; o national-football-teams.com dá 15 gols ao Ali Al-Nono em 2007/08, e não 11: as fontes não "
                          "se conferem)",
    "2008/09": _SO_WIKI + "; o national-football-teams.com do Al-Ahli de Sanaa de 2008/09 não tem o Lomi Antita)",
    "2009/10": _SO_WIKI + "; o national-football-teams.com do Al-Saqr de 2009/10 não tem gols)",
    "2010/11": _SO_WIKI + ", com 14 gols ao Tesfaye Tafese; a tabela \"Top scorers by season\" do mesmo artigo e o "
                          "national-football-teams.com dão 15: as fontes não se conferem)",
    "2011/12": _SO_WIKI + "; o national-football-teams.com do Al-Urooba de 2011/12 não tem gols)",
}
NOME_JOGADOR: dict = {   # (clube, nome nos autores da RSSSF) -> nome único (a grafia mais usada nas páginas)
    ("22 May", "Assad al-Zubair"): "Asaad al-Zubair",
    ("22 May", "Dail al-Shamiri"): "Dayl al-Shamiri",
    ("22 May", "Muhammad al-Azazy"): "Muhammad al-Azazi",
    ("Al-Ahli de Sanaa", "Adil al-Salimy"): "Adil al-Salimi",
    ("Al-Ahli de Sanaa", "Ali al-Nono"): "Ali al-Nuno",
    ("Al-Ahli de Sanaa", "Ibrahim Hassan"): "Ibrahim Hasan",
    ("Al-Ahli de Sanaa", "Zaid al-Najar"): "Zaid al-Najjar",
    ("Al-Hilal de Hodeida", "Yasir Basahi"): "Yassir Basahi",
    ("Al-Ittihad de Ibb", "Taha M. al-Mahmoudi"): "Taha al-Mahmoudi",
    ("Al-Ittihad de Ibb", "Omar al-Aisos"): "Omar al-Aisus",
    # o "Yourdanus" da RSSSF é o Yordanos Abay do artilheiro (RSSSF yemen04 "15 Yourdanus (Saqr)" = Wikipédia "Yordanos
    # Abay", Al-Saqr, 15): um nome só nos gols e no artilheiros.csv (D-313, D-324, 02/01/2027)
    ("Al-Saqr", "Yordanos"): "Yordanos Abay",
    ("Al-Saqr", "Yourdanus"): "Yordanos Abay",
    ("Al-Sha'ab Hadramaut", "Khalid bin Brik"): "Khalid Bin Brik",
    ("Al-Sha'ab Hadramaut", "Salih bin Rabia'a"): "Salih Bin Rabia",
    ("Al-Sha'ab de Ibb", "Yasir al-Badaani"): "Yasir al-Badani",
    ("Al-Sha'ab de Sanaa", "Abdo al-Idrisi"): "Abdu al-Idrisi",
    ("Al-Sha'ab de Sanaa", "Omar al-Sadik"): "Umar Sadik",
    ("Al-Shabab de Al-Bayda", "Abdul al-Ghani al-Ghurabi"): "Abdul Ghani al-Ghurabi",
    ("Al-Shabab de Al-Bayda", "Muhammad al-Izzy"): "Muhammad al-Izzi",
    ("Al-Shula", "Mazin Abdul Raqeeb"): "Mazin Abdul Raqib",
    ("Al-Tilal", "Ambo"): "Ambu",
    ("Al-Tilal", "Fathi al-Jabir"): "Fathi al-Jabbir",
    ("Al-Wahda de Sanaa", "Ibrahim Arasi"): "Ibrahim al-Arasi",
    ("Al-Wahda de Sanaa", "Muhsin Abdul Raqib"): "Muhsin Abdul Raqeeb",
    ("Al-Wahda de Sanaa", "Nassir Ghazi"): "Nasir Ghazi",
    ("Al-Wahda de Sanaa", "Waleed Swaid"): "Walid Swaid",
    ("Al-Yarmuk Al-Rawda", "Abdul Razak Muhammad"): "Abdul Razzak Muhammad",
    ("Al-Yarmuk Al-Rawda", "Abdul Razak al-Ushbi"): "Abdul Razzak al-Ushbi",
    ("Al-Yarmuk Al-Rawda", "Muhamad al-Ansi"): "Muhammad al-Ansi",
    ("Hassan Abyan", "Majid Husain"): "Majid Hussain",
    ("Hassan Abyan", "Wasim al-Ka'ar"): "Wasim al-Kaar",
    ("Hassan Abyan", "Waseem al-Kaar"): "Wasim al-Kaar",
    ("Shabab Al-Jeel", "Muhammad al-Tahos"): "Muhammad al-Tahus",
    ("Shabab Al-Jeel", "Muhamad al-Tahus"): "Muhammad al-Tahus",
}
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
