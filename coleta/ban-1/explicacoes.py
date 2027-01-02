"""Correções e casos especiais da liga de Bangladesh, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- ANULADOS_RSSSF: jogos da página que não contam (anulados e repetidos): chave (temporada, mandante, visitante, data)
  -> motivo.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2001", 1): ("Sep 3]\nAbahani         1-0     Mohammedan", "[Sep 3]\nAbahani         1-0     Mohammedan",
                  "o cabeçalho da data do Abahani 1-0 Mohammedan do grupo do título está sem o colchete de abrir "
                  "(\"Sep 3]\"): sem a correção, o jogo herdava a data de cima (31/08, a do jogo repetido)"),
    ("2001", 2): ("[Sep ?]\nFarashganj      1-1     Agrani Bank", "[?]\nFarashganj      1-1     Agrani Bank",
                  "o último jogo da repescagem, Farashganj 1-1 Agrani Bank, tem só o mês (\"[Sep ?]\"): fica sem a "
                  "data (em setembro, depois de 10/09), em vez de herdar a do jogo de cima"),
    ("1987", 1): ("  {Samrat Hossain Emily 19, Emeka Ezeugo 55]", "  [Samrat Hossain Emily 19, Emeka Ezeugo 55]",
                  "o colchete dos autores do jogo extra do título abre com \"{\""),
    ("1986", 1): ("19.Dhanmondi Club ", "10.Dhanmondi Club ",
                  "a posição do Dhanmondi Club na tabela está como \"19.\" (é a 10ª: a \"Single Round League\" vai do 9º "
                  "ao 12º)"),
    ("1986", 2): ("10.East End Club ", "16.East End Club ",
                  "a posição do East End Club na tabela está como \"10.\" (é a 16ª, a última da \"Relegation League\", do "
                  "13º ao 16º)"),
    ("1994", 1): (" 5.Wari SC               18   7  4  7  16-29  18", " 5.Wari SC               18   7  4  7  16-20  18",
                  "os gols sofridos do Wari Club estão como 29; a própria RSSSF avisa \"[total GD -9]\" (a soma dos saldos "
                  "dá -9), e a Wikipédia dá 16-20, que zera a soma"),
    ("1996", 1): (" 1.Mohammedan SC         18  15  3  0  30- 6  48", " 1.Mohammedan SC         18  15  3  0  36- 9  48",
                  "os gols do Mohammedan estão como 30-6 e os do Abahani como 31-11; a própria RSSSF avisa \"7 more goals "
                  "conceded than scored\", e a Wikipédia dá 36-9 e 36-12, que fecham a soma (205 a 205)"),
    ("1996", 2): (" 2.Abahani KC            18  13  4  1  31-11  43", " 2.Abahani KC            18  13  4  1  36-12  43",
                  "os gols do Abahani (ver a correção anterior)"),
    ("1999", 1): ("        Replay   2-2", "Badda Jagarani   2-2   Rahmatganj      [replay]",
                  "grupo do rebaixamento, 12ª rodada: o jogo repetido do Badda Jagarani com o Rahmatganj (o primeiro foi "
                  "abandonado com 1-1 pela chuva) está numa linha só com \"Replay 2-2\", sem os clubes"),
    ("2005", 1): ("[Sep m6]", "[Sep 6]", "a data da 18ª rodada está como \"[Sep m6]\""),
    ("2003/04", 1): ("Mohammedan             awd      Muktijoddha        [abandoned at 1-1 in 84';\n"
                     "   Mohammedan walked off protesting Mutkijoddha's equaliser; awarded 0-2,\n"
                     "   with an additional 1-point deduction for Mohammedan]",
                     "Mohammedan             awd      Muktijoddha        [awarded 0-2; abandoned at 1-1 in 84', Mohammedan "
                     "walked off protesting Muktijoddha's equaliser, with an additional 1-point deduction for Mohammedan]",
                     "8ª rodada: o placar dado (\"awarded 0-2\") está na 2ª linha da nota do jogo abandonado; juntadas numa "
                     "linha só para o leitor achar o placar dado"),
    ("2007", 1): ("11.Abahani Ltd. (Chittagong)", "10.Abahani Ltd. (Chittagong)",
                  "a posição do Abahani de Chittagong está como \"11.\" (é o 10º; o Rahmatganj é o 11º)"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
# jogos da página que não contam: (temporada, mandante, visitante, data) -> motivo
ANULADOS_RSSSF: dict = {
    ("1987", "Abahani de Dhaka", "Mohammedan de Dhaka", "1987-09-09"):
        "o jogo do título de 09/09/1987 (0-0) foi anulado: os dois clubes se recusaram a jogar a prorrogação e se "
        "declararam campeões juntos; a federação e o comitê da liga não aceitaram, suspenderam os dois capitães por um "
        "ano e mandaram repetir o jogo de portões fechados (RSSSF); fica só o jogo extra de 26/10/1987",
}
# temporadas retomadas no ano seguinte: temporada -> (primeira rodada da retomada, motivo)
RETOMADA: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o vice da lista de campeões trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {
    "1962": ("Dhaka Wanderers", "a lista da RSSSF dá o Mohammedan, mas a tabela da Wikipédia (do Pakistan Observer, que "
                                "fecha com as fichas dos jogos) tem o Dhaka Wanderers em 2º com 35 pontos e o Mohammedan em "
                                "3º com 34, e a lista de campeões da Wikipédia também dá o Dhaka Wanderers"),
}
# placares da matriz de resultados da Wikipédia trocados (1997/98, a primeira fase): (temporada, mandante, visitante) ->
# (gm, gv, motivo)
MATRIZ_CORRIGE: dict = {
    ("1997/98", "Abahani de Dhaka", "Agrani Bank SC"): (
        1, 0, "a matriz da Wikipédia dá 0-0, o placar do jogo de 10/12/1997, abandonado aos 87 minutos (RSSSF: \"[abd 87' "
              "min]\"); o jogo foi repetido em 13/12/1997, 1-0 para o Abahani (RSSSF: \"[replay 10-12 match]\"), e com ele "
              "a tabela da RSSSF fecha (Abahani com 11 vitórias e 6 empates)"),
}
# grafias do mesmo autor nas listas da RSSSF de 2008/09 e 2009/10 (o mesmo clube, o mesmo jogador): grafia -> a mais
# usada; com elas o artilheiro de 2008/09 é o Alamu Bukola Olalekan, 18 gols, como na lista de campeões da Wikipédia
GRAFIA_AUTOR: dict = {
    "Alamu Bukola Olaleken": "Alamu Bukola Olalekan", "Alamu Bukola Olalelkan": "Alamu Bukola Olalekan",
    "Alamu Bukola": "Alamu Bukola Olalekan", "Emeka Christian": "Emeka Christian Jbe",
    "Zahid Hassan Emily": "Zahid Hasan Emily", "Henry Quae": "Henry Quaye", "Emeka Lucky": "Emeka Lucky Uti",
    "Mohamed Rokunuzzaman Kanchan": "Mohamed Rokonuzzaman Kanchan", "Imtiaz Hossein Zitu": "Imtiaz Hossain Zitu",
    "Sheriff Din Mohammed": "Sheriff Deen Mohammed", "Eugene Jiah Gray": "Eugene Gray",
    "Towhidul Alam Sonuj": "Towhidul Alam Sobuj",
}
# BAN1-009 e regra comum (d), D-313 (revisão de 02/01/2027): as grafias do mesmo jogador no mesmo clube e temporada
# (letra trocada, dobrada ou a mais: "Shankar"/"Shanker", "Sakhawat"/"Shakhawat", "Mahmood"/"Mahmud", "Touati
# Youness"/"Youness Touati") e entre temporadas seguidas no mesmo clube (1962 a 1966 "Mahmood"/"Mahmud", 1963 a 1965
# "Amin"/"Ameen" e "Hussain Ali"/"Hossain Ali", 1964/1965 "Gazi"/"Ghazi" e "Mohammad"/"Muhammad Hussain", 2008/09 e
# 2009/10 "Azmal Hossain Biddyut"/"Almol Hossain Bidyut", "Rokonuzzaman"/"Rokonozzaman Kanchan" e "Zakir"/"Jakir
# Hossain"): fica a grafia mais usada. Ficam separados, na dúvida: os dois jogadores de mesmo nome ("Yousuf
# Jr."/"Yousuf Sr.", "Selim Jr."/"Selim Sr."), os nomes curtos sem prova ("Akhtar"/"Jamil"/"Jamil Akhtar", "Haque",
# "Nasir", "Murad", "Imam", "Barman", "Hossain"/"M. Hossain", "Abdullah"), "Abdul"/"Abdullah"/"Abul Hussain" (Fire
# Service 1965, três nomes), "Pashbon"/"Pusban Mollah" e "Samad"/"Samir Omari" (2009/10), "Manju"/"Manjur" (PWD
# 1963/1964) e "Moosa"/"Musa" (BJMC 1966/1969, temporadas não seguidas).
# (temporada, clube, grafia da fonte) -> grafia que fica (vale para os gols da RSSSF e das fichas da Wikipédia)
GRAFIA_AUTOR_ED: dict = {
    ("2008/09", "Abahani de Chittagong", "Sakhawat Hossain Rony"): "Shakhawat Hossain Rony",
    ("2009/10", "Abahani de Chittagong", "Sakhawat Hossain Rony"): "Shakhawat Hossain Rony",
    ("2009/10", "Abahani de Chittagong", "Suman Barua"): "Sumon Barua",
    ("2008/09", "Abahani de Dhaka", "Awadu Ibrahim"): "Awudu Ibrahim",
    ("2009/10", "Abahani de Dhaka", "Awadu Ibrahim"): "Awudu Ibrahim",
    ("2009/10", "Abahani de Dhaka", "Sherrif Deen Mohammed"): "Sheriff Deen Mohammed",
    ("1966", "BG Press", "Shibili"): "Shibli",
    ("1969", "BG Press", "Shubash"): "Subash",
    ("1969", "BG Press", "Subhash"): "Subash",
    ("1963", "Bangladesh Railway", "Shankar"): "Shanker",
    ("1966", "Bangladesh Railway", "Wasiur Rahman"): "Waisur Rahman",
    ("1964", "Central Printing Press", "Hossain Ali"): "Hussain Ali",
    ("1966", "Central Printing Press", "Kambil"): "Kamil",
    ("1969", "East End Club", "Amolesh"): "Amalesh",
    ("1969", "East End Club", "Shahabuddin"): "Sahabuddin",
    ("2008/09", "Farashganj SC", "Anamul Haque"): "Enamul Haque",
    ("2009/10", "Farashganj SC", "Kalou Johnson"): "Kalu Johnson",
    ("2009/10", "Farashganj SC", "Touhidul Alam Sabuj"): "Towhidul Alam Sobuj",
    ("1966", "Fire Service AC", "Abul Hossain"): "Abul Hussain",
    ("1966", "Fire Service AC", "Sarfuddin"): "Sharfuddin",
    ("1966", "Fire Service AC", "Sova"): "Shova",
    ("1963", "Ispahani Club", "Bistoo"): "Bishtoo",
    ("2008/09", "Mohammedan de Chittagong", "Tauhidul Islam"): "Touhidul Islam",
    ("2008/09", "Mohammedan de Dhaka", "Hedeyatullah Robin"): "Hedayetullah Robin",
    ("2009/10", "Mohammedan de Dhaka", "Mamanul Islam"): "Mamunul Islam",
    ("2009/10", "Mohammedan de Dhaka", "Zahad Hasan Emily"): "Zahid Hasan Emily",
    ("2009/10", "Muktijoddha Sangsad KC", "Fuard Ali"): "Furad Ali",
    ("1969", "Rahmatganj MFS", "Ghafur"): "Gafur",
    ("2008/09", "Rahmatganj MFS", "Niche Francis"): "Nche Francis",
    ("2009/10", "Rahmatganj MFS", "Jakir Hossain"): "Zakir Hossain",
    ("2008/09", "Sheikh Russel KC", "Maksudum Alam Bulbul"): "Maksudul Alam Bulbul",
    ("2008/09", "Sheikh Russel KC", "Youness Touati"): "Touati Youness",
    ("2009/10", "Sheikh Russel KC", "Mohammed Rony"): "Mohammad Rony",
    ("2009/10", "Sheikh Russel KC", "Salah Maslouh"): "Salah Maflouh",
    ("1962", "Wari Club", "Mahmood"): "Mahmud",
    ("1963", "Wari Club", "Mahmood"): "Mahmud",
    ("1965", "Rahmatganj MFS", "Mahmood"): "Mahmud",
    ("1966", "BG Press", "Mahmood"): "Mahmud",
    ("1965", "Dhaka Wanderers", "Hasheem Deen"): "HashimDeen",
    ("1964", "Dhaka Wanderers", "Ameen"): "Amin",
    ("1965", "Dhaka Wanderers", "Ameen"): "Amin",
    ("1963", "Central Printing Press", "Hossain Ali"): "Hussain Ali",
    ("1965", "Central Printing Press", "Hossain Ali"): "Hussain Ali",
    ("2008/09", "Rahmatganj MFS", "Jakir Hossain"): "Zakir Hossain",
    ("1965", "BG Press", "Gazi"): "Ghazi",
    ("1965", "Wari Club", "Muhammad Hussain"): "Mohammad Hussain",
    ("2009/10", "Muktijoddha Sangsad KC", "Almol Hossain Bidyut"): "Azmal Hossain Biddyut",
    ("2008/09", "Muktijoddha Sangsad KC", "Almol Hossain Bidyut"): "Azmal Hossain Biddyut",
    ("2009/10", "Muktijoddha Sangsad KC", "Rokonozzaman Kanchan"): "Rokonuzzaman Kanchan",
    ("2008/09", "Muktijoddha Sangsad KC", "Rokonozzaman Kanchan"): "Rokonuzzaman Kanchan",
}
TABELA_RSSSF: dict = {
    "1969": "a tabela da Wikipédia (124 jogos) não fecha com as 121 fichas do mesmo artigo: faltam fichas de alguns "
            "jogos e há diferenças de placar em 11 clubes (o Mohammedan, 19-1-0 e 107-15 na tabela, 18-2-0 e 101-14 nas "
            "fichas); ficam as duas como estão, a classificação pela tabela",
    "1997/98": "a tabela da 1ª fase da RSSSF não fecha em si (61 vitórias e 60 derrotas): o Abahani tem 11-6-1, com a "
               "vitória do jogo repetido contra o Agrani Bank (13/12/1997), e o Agrani 2-8-8, com o empate do jogo "
               "abandonado (10/12/1997); os jogos ficam com o repetido. Brothers Union, Rahmatganj e Fakirerpool têm 1 ou 2 "
               "gols de diferença entre a matriz da Wikipédia e a tabela. Na 2ª fase, a RSSSF avisa que os gols do "
               "Brothers Union e do Farashganj não batem com a 1ª fase (\"[17-24]\", \"[18-33]\"), e o grupo do "
               "rebaixamento só tem 6 dos 10 jogos (o \"Fakirerpool draw Agrani Bank\" entra como empate sem placar, regra "
               "comum de 02/01/2027; o \"Rahmatganj - Victoria\", sem resultado, fica de fora)",
    "1999": "o grupo do rebaixamento: a RSSSF tem a tabela depois da 12ª rodada e mais dois jogos de 18/09/1999 "
            "(Rahmatganj 3-1 Fakirerpool e Mirpur Chalantika 3-2 Fakirerpool, os dois no mesmo dia), com os pontos finais "
            "de só três clubes (\"Rahmatganj MFS 17 23\", \"Fakirerpool SC 17 14\", \"Mirpur Chalantika SC 17 4\"); a "
            "classificação do 5º ao 10º é a da tabela da 12ª rodada",
    "2000": "a RSSSF põe dois jogos do Rahmatganj em 06/09/2000 (a 2ª rodada contra o Abahani e a 3ª contra o Mohammedan; "
            "a 3ª rodada vai de 6 a 11/09) e dois do Brothers Union em 24/11/2000 (\"[Nov 24]\" e \"[Nov 24?]\" na fase "
            "final do rebaixamento); as datas ficam como estão. O jogo da 12ª rodada Farashganj x Arambagh (\"drw\", "
            "\"Farashganj on pen\") entra sem placar: a tabela conta o empate sem os gols (\"[*12] w/o goals rd 12\")",
    "2003/04": "a vitória do Arambagh sobre o Dhaka Wanderers na 8ª rodada é uma vitória sem placar conhecido (\"bt\", "
               "\"[*] w/o goals rd 8\"; vit_m, não W.O.): a tabela da RSSSF não conta gols e a da Wikipédia conta 1-0",
    # BAN1-005: o vice de uma fonte só ou de fontes que divergem fica como está, com a nota
    "1953/vice": "sem vice: a lista de campeões da Wikipédia en dá o Azad como vice, mas é uma fonte só (a lista da RSSSF "
                 "não tem o vice de 1953; a Wikipédia bn só lista os campeões)",
    "1954/vice": "sem vice: a lista de campeões da Wikipédia en dá o EBG Press como vice, mas é uma fonte só (a lista da "
                 "RSSSF não tem o vice de 1954; a Wikipédia bn só lista os campeões)",
    "1960/vice": "vice: o Victoria, pela lista da RSSSF; a lista de campeões da Wikipédia en dá o Mohammedan, e não há uma "
                 "3ª fonte (a Wikipédia bn só lista os campeões)",
    "1986/pontos": "o Brothers Union perdeu 1 ponto por indisciplina (RSSSF: \"1 point deducted for disciplinary "
                   "reasons\")",
    "1989/90/pontos": "o Dhaka Wanderers e o Sadharan Bima perderam 1 ponto cada por combinar o resultado (2-2) do jogo "
                      "entre eles (RSSSF: \"1 point deducted for fixing the result\")",
    "1996/pontos": "a RSSSF dá 33 pontos ao Muktijoddha com 10 vitórias e 2 empates (seriam 32); a Wikipédia também; fica "
                   "o número da fonte, sem explicação",
    "1997/98/pontos": "a RSSSF dá 36 pontos ao Abahani na 1ª fase com 11 vitórias e 6 empates (seriam 39) e 42 na tabela "
                      "final (seriam 45); a Wikipédia também; sem explicação (talvez uma punição)",
    "2003/04/pontos": "o Mohammedan perdeu 1 ponto além do jogo dado ao Muktijoddha, por abandonar o campo na 8ª rodada "
                      "(RSSSF: \"with an additional 1-point deduction for Mohammedan\")",
    "2017/18/pontos": "o Mohammedan e o Sheikh Russel perderam 3 pontos cada depois do fim da temporada, por ordem da FIFA "
                      "(RSSSF: \"3 points deducted after the end of the season due to directions from FIFA\")",
    "2013/14": "três turnos (27 rodadas, cada par se enfrenta três vezes): o mesmo mando aparece duas vezes em cada par",
    "2013/14/ogol": "os 4 placares do ogol diferentes da RSSSF são de pares que se enfrentam três vezes, com os placares "
                    "trocados entre os jogos; a RSSSF fecha a tabela final",
    "2017/18/ogol": "os 10 placares do ogol diferentes da RSSSF são de jogos de ida e volta com os placares trocados entre "
                    "os dois turnos (Muktijoddha x Rahmatganj 3-2 em agosto e 2-2 em novembro; o ogol dá 2-2 e 2-3); a "
                    "RSSSF fecha a tabela final",
}


# a conferência do rebaixamento (parecer da revisão de 30/12/2026): o leitor só via "relegated" na linha da tabela; aqui,
# por prova, quem entra ou sai da marca, conferido contra a temporada seguinte: (temporada, clube) -> (rebaixado, nota)
REBAIXAMENTO = {
    # BAN1-001 (revisão de 02/01/2027; D-113, D-290): a reforma de 1993 deixou a Premier Division nova com os 10 primeiros
    # da 1991/92 e fez da First Division o 2º nível: os 10 de baixo (11º a 20º) caíram pela reforma
    **{("1991/92", _c): (True, "rebaixado pela reforma de 1993: a Premier Division nova, o 1º nível, ficou com os 10 "
                               "primeiros da 1991/92 e a First Division passou a ser o 2º nível (Wikipédia en, \"Dhaka "
                               "Premier Division Football League\": \"featured the ten highest-placed clubs from the "
                               "1991–92 First Division\"; RSSSF: \"Following the introduction of the Premier Division as "
                               "the new top level league in 1993, the First Division became the second level\"); D-113, "
                               "D-290")
       for _c in ("Fakirerpool YMC", "Farashganj SC", "Dhanmondi SC", "Dhaka Wanderers", "BRTC SC", "Eskaton Sabuj Sangha", "Adamjee SSC", "Sadharan Bima CSC", "Bangladesh Police", "Team BJMC")},
    # D-319: salvo pela ampliação da liga, sem a marca, com a nota
    ("1989/90", "Dhaka Wanderers"): (False, "sem a marca de rebaixado: perdeu a repescagem para o BJMC (empate e pênaltis, "
                                            "\"BJMC drw Dhaka Wanderers [4-3 pen]\"), mas foi salvo pela ampliação da "
                                            "liga (RSSSF: \"Dhaka Wanderers later reprieved from relegation; top level "
                                            "extended to 20 clubs\"); D-319"),
    ("1999", "Fakirerpool YMC"): (True, "rebaixado: a RSSSF (\"Fakirerpool SC and Mirpur Chalantika SC relegated.\", depois "
                                        "da repescagem) e a Wikipédia (\"relegated = Fakirerpool, Mirpur Chalantika\"; "
                                        "\"status_FYMC=R\"); não está em 2000"),
    ("1999", "Mirpur Chalantika"): (True, "rebaixado: a RSSSF (\"Fakirerpool SC and Mirpur Chalantika SC relegated.\", "
                                          "depois da repescagem) e a Wikipédia (\"relegated = Fakirerpool, Mirpur "
                                          "Chalantika\"; \"status_MCS=R\"); não está em 2000"),
    ("2016", "Feni SC"): (True, "rebaixado: empatou em pontos com o Uttar Baridhara na vaga do rebaixamento, nenhum dos dois "
                                "foi à repescagem e a BFF rebaixou os dois (RSSSF: \"the BFF have relegated both clubs to the "
                                "second tier Bangladesh Championship League\"; Wikipédia: \"relegated = Uttar Baridhara Club, "
                                "Feni SC\"); não está em 2017/18"),
    ("2016", "Uttar Baridhara"): (True, "rebaixado: empatou em pontos com o Feni na vaga do rebaixamento, nenhum dos dois foi "
                                        "à repescagem e a BFF rebaixou os dois (RSSSF: \"the BFF have relegated both clubs "
                                        "to the second tier Bangladesh Championship League\"; Wikipédia: \"relegated = "
                                        "Uttar Baridhara Club, Feni SC\"); não está em 2017/18"),
}


# a posição final dada pela fonte quando a tabela da página é de antes do fim (BAN1-002): (temporada, clube) -> (posição,
# nota); os números da linha ficam os da tabela
_P1999 = ("a posição final da RSSSF, depois dos dois jogos de 18/09/1999 do Fakirerpool (\"9.Fakirerpool SC 17 14\", "
          "\"10.Mirpur Chalantika SC 17 4\", logo depois de \"Fakirerpool SC and Mirpur Chalantika SC relegated.\"): o "
          "rebaixado fica abaixo de quem ficou; os números são os da tabela da 12ª rodada")
POSICAO_FINAL = {("1999", "Fakirerpool YMC"): (9, _P1999), ("1999", "Brothers Union"): (8, _P1999)}


def rebaixamento(tp: str, c: str, caiu: bool) -> tuple[bool, list[str]]:
    """A marca de rebaixado da linha, com a correção por prova (REBAIXAMENTO) e a nota dela."""
    if (tp, c) in REBAIXAMENTO:
        v, nota = REBAIXAMENTO[(tp, c)]
        return v, [nota]
    return bool(caiu), []


# D-75: a segunda fonte que confere o artilheiro da soma dos gols com autor (a RSSSF, jogo a jogo): temporada -> texto
ARTILHEIRO_CONFERE = {
    "2008/09": "confere com a Wikipédia (\"top_goalscorer = Alamu Bukola Olalekan (18 goals)\")",
    "2009/10": "confere com a Wikipédia (\"top_goalscorer = Enamul Haque (21 goals)\" e as tabelas \"Top scorers\" e "
               "\"Goalscorers\")",
}
# BAN1-004 (revisão de 02/01/2027; D-75): o artilheiro pela lista, onde a RSSSF e a Wikipédia en da temporada dão o
# mesmo nome com os mesmos gols: temporada -> (jogador, clube, gols, fonte), ou a lista deles no empate. Ficam sem: 1994
# (a RSSSF dá o Kazakov com 11, a Wikipédia com 12), 1996 (o Nakib com 13 e 14), as de uma fonte só (1962 a 1969, 1999,
# 2000, 2005 e de 2010/11 em diante, só a Wikipédia; 1986, 1988/89 e 1991/92, só a RSSSF).
ARTILHEIRO: dict = {
    "1987": ("Sheikh Mohammad Aslam", "Abahani de Dhaka", 14, "RSSSF (\"Top Scorers\": \"Sheikh Mohammad Aslam (Abahani KC) 14 goals\") e Wikipédia en da temporada (\"top_goalscorer = 14 <br/> Sheikh Mohammad Aslam (Dhaka Abahani)\"), que se conferem"),
    "1989/90": ("Sheikh Mohammad Aslam", "Abahani de Dhaka", 11, "RSSSF (\"Topscorers\": \"11 Sheikh Mohammad Aslam (Abahani Ltd)\") e Wikipédia en da temporada (\"top_goalscorer = 11 <br/> Sheikh Mohammad Aslam (Abahani)\"), que se conferem"),
    "1993": ("Oleg Zhivotnikov", "Mohammedan de Dhaka", 13, "RSSSF (\"Topscorer: Oleg Jivotnikov (Mohammedan) 13 goals\") e Wikipédia en da temporada (\"top_goalscorer = 13 goals <br/> Oleg Zhivotnikov (Mohammedan)\"), que se conferem"),
    "1995": ("Imtiaz Ahmed Nakib", "Muktijoddha Sangsad KC", 12, "RSSSF (\"Top scorers\": \"Naguib (Muktijoddha) 12 goals\") e Wikipédia en da temporada (\"top_goalscorer = 12 goals <br/> Imtiaz Ahmed Nakib (Muktijoddha)\"), que se conferem"),
    "1997/98": ("Imtiaz Ahmed Nakib", "Muktijoddha Sangsad KC", 13, "RSSSF (\"Leading Scorer: 13-Ahmad Nakib [Muktijoddah]\") e Wikipédia en da temporada (\"top_goalscorer = 13 goals <br/> Imtiaz Ahmed Nakib (Muktijoddha)\"), que se conferem"),
    "2001": [("Emeka Ochilifu", "Muktijoddha Sangsad KC", 10, "RSSSF (\"Topscorers\": \"10 goals: Emeka (Muktijoddha), Liton (Arambagh)\") e Wikipédia en da temporada (\"top_goalscorer = 10 goals <br/> Emeka Ochilifu (Muktijoddha) <br/> Rezaul Karim Liton (Arambagh)\"), que se conferem"),
              ("Rezaul Karim Liton", "Arambagh KS", 10, "RSSSF (\"Topscorers\": \"10 goals: Emeka (Muktijoddha), Liton (Arambagh)\") e Wikipédia en da temporada (\"top_goalscorer = 10 goals <br/> Emeka Ochilifu (Muktijoddha) <br/> Rezaul Karim Liton (Arambagh)\"), que se conferem")],
    "2002": ("Colly Barnes", "Abahani de Dhaka", 12, "RSSSF (\"Top scorers\": \"12 goals: Colly Barnes (Abahani)\") e Wikipédia en da temporada (\"top_goalscorer = 12 goals <br/> Colly Barnes (Dhaka Abahani)\"), que se conferem"),
    "2003/04": ("Etigo", "Mohammedan de Dhaka", 16, "RSSSF (\"Topscorer: Etigo (Mohammedan; Cameroon) 16 goals\") e Wikipédia en da temporada (\"top_goalscorer = 16 goals <br /> Etigo <br /> (Mohammedan)\"), que se conferem"),
    "2007": ("Junior Obagbemiro", "Brothers Union", 16, "RSSSF (\"Topscorers\": \"16 Junior (Brothers)\") e Wikipédia en da temporada (\"top_goalscorer = Junior Obagbemiro (16 goals)\"), que se conferem"),
}
