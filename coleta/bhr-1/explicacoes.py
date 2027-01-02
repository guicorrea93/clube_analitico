"""Correções e casos especiais da liga do Bahrein, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- SW_FORA, SW_PLACAR, KOOORA_JOGOS: o Soccerway e o kooora nas pendências de fonte de 26/12/2026 (soccerway.py; o
  kooora em data/cache/kooora-bhr-1/noticia_<id>.html).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1999/00", 1): ("East Riffa   abd Muharraq      [abandoned at 0-2 in 77']",
                     "East Riffa   0-2 Muharraq      [abandoned at 0-2 in 77'; result stood]",
                     "Championship Playoff, grupo A, 6ª rodada: o jogo abandonado aos 77 minutos com 0-2 conta na tabela da "
                     "RSSSF com esse placar (Muharraq 6 jogos, 4-2-0, 15-8; East Riffa 6 jogos, 3-1-2, 11-8; sem ele os "
                     "dois ficam com 5 jogos e 2 gols a menos): o resultado foi mantido"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {
    ("2025/26", "2025-10-05", "Al-Khaldiya", "Al-Najma de Manama"): {
        "gm": 3, "gv": 0, "data": None,
        "motivo": "o ogol põe o jogo da 11ª rodada (os outros dessa rodada são de 8 a 10/01/2026) em 05/10/2025, às 13:00 e "
                  "com 1-3, o dia, a hora e o placar do Al-Khaldiya 1-3 Malkiya da 4ª rodada (cópia); a matriz de "
                  "resultados da Wikipédia dá 3-0, que fecha a tabela da RSSSF; a data do ogol não serve"},
}
# temporadas retomadas no ano seguinte (2019/20: parada em março de 2020 pela covid-19; as rodadas 12 a 18 foram de
# agosto a outubro de 2020, e a página da RSSSF não diz o ano): temporada -> (primeira rodada da retomada, motivo)
RETOMADA: dict = {
    "2019/20": (12, "a temporada parou em março de 2020 pela covid-19 e as rodadas 12 a 18 foram jogadas de 7/8 a "
                    "19/10/2020 (a página da RSSSF dá as datas sem o ano; a matriz da Wikipédia e o ogol, até março, "
                    "conferem os placares)"),
}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o vice da lista de campeões trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1999/00": "a tabela da 1ª fase da RSSSF dá 11 pontos ao Qalali com 2 vitórias, 4 empates e 4 derrotas (seriam 10; os "
               "jogos fecham com as vitórias, os empates e os gols); a Wikipédia copia com \"1 bonus point?\"; fica o "
               "número da RSSSF, sem explicação",
    "2011/12": "a RSSSF só tem a tabela; a matriz de resultados da Wikipédia tem 86 dos 90 jogos. Os 4 que faltam: Al-Hidd "
               "0-0 Al-Ahli de Manama e Al-Hala 1-2 East Riffa (Soccerway, 17/03/2012), Al-Hala 3-1 Al-Ahli de Manama e "
               "Al-Hidd 1-0 Manama Club (kooora, 11/02/2012, abertura da 10ª rodada). East Riffa x Busaiteen fica 0-0 "
               "(Soccerway; a matriz dá 1-1). Com os 90 jogos, a tabela da RSSSF fecha nos 10 clubes. A data vem do "
               "Soccerway (o mesmo par e placar)",
    "2007/08": "a RSSSF dá 56 pontos ao Al-Muharraq com 16 vitórias, 4 empates e 2 derrotas (seriam 52; os jogos fecham "
               "com as vitórias, os empates e os gols); a Wikipédia copia com \"+4?\"; fica o número da RSSSF, sem "
               "explicação (o título não muda: o 2º tem 42)",
}
# jogos do Soccerway que ficam fora: (temporada, mandante, visitante) -> motivo
SW_FORA: dict = {
    ("2010/11", "Al-Hala", "Al-Najma de Manama"): (
        "o Soccerway (e a tabela da Wikipédia, copiada dele) tem Al-Hala 1-0 Al-Najma de Manama em 24/05/2011 (14ª "
        "rodada), que a tabela da RSSSF não conta (13 jogos para os dois; sem ele os 8 clubes fecham, com ele o Al-Hala e "
        "o Al-Najma não fecham): fica de fora"),
}
# placares do Soccerway no lugar da matriz da Wikipédia (fecham a tabela da RSSSF): (temporada, mandante, visitante) ->
# {"gm", "gv", "data", "motivo"}
SW_PLACAR: dict = {
    ("2011/12", "East Riffa", "Busaiteen"): {
        "gm": 0, "gv": 0, "data": "2012-02-13",
        "motivo": "placar do Soccerway (0-0, 13/02/2012, com o Busaiteen na frente; a matriz da Wikipédia dá East Riffa "
                  "1-1 Busaiteen): com o 0-0 a tabela da RSSSF fecha no East Riffa e no Busaiteen (com o 1-1, os dois têm "
                  "1 gol pró e 1 contra a mais); o mando é o da matriz, que tem os dois jogos do par (o outro, Busaiteen "
                  "2-2 East Riffa, 02/12/2011, também no Soccerway)"},
}
# jogos das notícias do kooora (data/cache/kooora-bhr-1/noticia_<id>.html): temporada -> [jogo]
KOOORA_JOGOS: dict = {
    "2011/12": [
        {"mandante": "Al-Hala", "visitante": "Al-Ahli de Manama", "gm": 3, "gv": 1, "data": "2012-02-11", "rodada": 10,
         "id": "155892",
         "motivo": "kooora, notícia 155892 de 11/02/2012 (\"الحالة يعمق جراح الاهلي بثلاثية\"): 3-1 no estádio da "
                   "Cidade Esportiva Khalifa, na abertura da 10ª rodada (o 1º jogo do par, Al-Ahli 1-0 Al-Hala, foi na 1ª)"},
        {"mandante": "Al-Hidd", "visitante": "Manama Club", "gm": 1, "gv": 0, "data": "2012-02-11", "rodada": 10,
         "id": "155892",
         "motivo": "kooora, notícia 155892 de 11/02/2012 (\"والحد يتخطى عقبة المنامة\"): 1-0, no mesmo dia e "
                   "estádio, 10ª rodada (o 1º jogo do par, Manama Club 1-1 Al-Hidd, foi na 1ª)"},
    ],
}

# 2º parecer da revisão de 30/12/2026 (BHR1-001 a BHR1-004). O leitor só marca a linha com "Relegated"; a repescagem
# ("Relegation Playoff") e as notas depois da tabela ficam aqui, cada uma com a prova (a página da RSSSF e a temporada
# seguinte do pacote; a Wikipédia en quando tem o campo "relegated")
# rebaixado que a linha da tabela não marca: temporada -> {clube: prova}
REBAIXADO: dict = {
    "2003/04": {"Al-Hidd": "abaixo da linha cheia da tabela da RSSSF (bah04: \"10.Al-Sahel 18 2 4 12 16-45 10\", a "
                           "única linha abaixo do \"-----\"; o 9º, Al-Najma, foi à repescagem e ficou: \"Al-Najma remain at "
                           "1st level\"); fora de 2004/05"},
    "2004/05": {"Manama Club": "perdeu a repescagem (RSSSF bah05: \"NB: Manama lost playoff against Malikiya\"); fora de "
                               "2005/06"},
    "2006/07": {"Malkiya": "perdeu a repescagem (RSSSF bah07: \"Relegation Playoff [May 21] Malikiya 1-2 Manama [aet]\" e "
                           "\"Malikiya relegated along with Setra\"; Wikipédia en: \"relegated = Sitra, Al-Malkiya\"); fora "
                           "de 2007/08"},
    "2008/09": {"Al-Hidd": "perdeu a repescagem (RSSSF bah09: \"Relegation Playoff [May 27] Hala 1-0 Hadd\" e \"NB: Hadd "
                           "relegated\"); fora de 2009/10"},
    "2023/24": {"Al-Hidd": "3º do grupo de acesso e rebaixamento (RSSSF bah2024: \"Promotion/Relegation Playoff ... 3.Al-Hadd "
                           "3 1 0 2 4- 6 3 Relegated\"; Wikipédia en: \"relegated = Busaiteen, Al-Hala, Al-Hidd\"); fora de "
                           "2024/25"},
}
# rebaixado pela tabela e readmitido (sem a marca, com a nota): temporada -> {clube: prova}
READMITIDO: dict = {
    "1998/99": {"Al-Najma de Manama": "rebaixamento anulado, a liga cresceu para 12 (RSSSF bah99: \"10.Al-Hilal ... "
                                      "Relegated\" e \"Later the relegation of Al-Hilal was revoked and Qalali were also "
                                      "admitted into the first division, extending it to 12 teams\"); joga 1999/00"},
    "2005/06": {"Bahrain Club": "rebaixamento anulado, a liga cresceu para 12 (RSSSF bah06: \"NB: eventually Bahrain's "
                                "relegation was annulled and the top level extended to 12 clubs\"); joga 2006/07"},
}
# nota na linha da classificação: temporada -> {clube: nota}
NOTA_LINHA: dict = {
    "2000/01": {"Qalali": "fora de 2001/02: fundiu-se com o Al-Hidd no Al-Sahel (RSSSF bah02: \"Al-Sahel are an "
                          "amalgamation of Qalali and Hadd\")"},
    "2009/10": {"Al-Shabab de Manama": "desistiu de 2010/11 (RSSSF bah2011: \"9.Al-Shabab withdrew, results annulled\")",
                "Malkiya": "ficou na repescagem (RSSSF bah2010: \"NB: Malikiya remain at 1st level, Setra at 2nd\"), mas desistiu "
                           "de 2010/11 (RSSSF bah2011: \"10.Malikiya withdrew, results annulled\")"},
}
# o mando do Soccerway nos jogos da RSSSF em que o par tem o mesmo mandante nos dois jogos (BHR1-004; cópia da página em
# data/cache/sw-bhr-1/<temporada>.html): (temporada, data, mandante, visitante na RSSSF) -> motivo
_SW = "o Soccerway dá o {} em casa no mesmo dia e com o mesmo resultado; a RSSSF (e o ogol) põem o {} em casa nos dois jogos do par"
MANDO_SW: dict = {
    ("2014/15", "2015-02-07", "Busaiteen", "Al-Hala"): _SW.format("Al-Hala", "Busaiteen"),
    ("2015/16", "2016-04-23", "Manama Club", "Al-Ahli de Manama"): _SW.format("Al-Ahli de Manama", "Manama Club"),
    ("2015/16", "2015-10-27", "Al-Riffa", "East Riffa"): _SW.format("East Riffa", "Al-Riffa"),
    ("2022/23", "2023-04-27", "Al-Ahli de Manama", "Al-Shabab de Manama"): _SW.format("Al-Shabab de Manama", "Al-Ahli de Manama"),
    ("2022/23", "2023-04-19", "Bahrain Club", "Al-Muharraq"): _SW.format("Al-Muharraq", "Bahrain Club"),
}
# D-312 (BHR1-005, 02/01/2027): o artilheiro pelas duas Wikipédias (en e ar), que contam como duas fontes (D-75) nas
# temporadas em que batem no jogador e nos gols; elas divergem em 2015/16, 2022/23 e 2023/24 (prova de que uma não copia
# a outra), e essas ficam sem artilheiro. O clube, onde as duas divergem, pelo artigo do jogador na Wikipédia en (cópias
# em data/coleta/bhr-1/wikipedia/: ar_الدوري_البحريني_الممتاز.txt, en_bahraini_premier_league.txt, temporadas/,
# jogadores/). temporada -> (jogador, clube, gols, fonte)
_D312 = ("Wikipédia en (artigo da temporada e lista \"Top scorers\" do artigo da liga) e Wikipédia ar (lista "
         "\"الهدافين\" do artigo da liga) batem nesta temporada e divergem em outras (2015/16, 2022/23, 2023/24): duas "
         "fontes (D-312, D-75)")
ARTILHEIRO_FONTE: dict = {
    "2006/07": ("Rico", "Al-Muharraq", 25, _D312 + "; o clube: a ar dá o Al-Muharraq e a lista da en o Al-Riffa; fica o "
                "Al-Muharraq pelo artigo do jogador na en (\"Rico (footballer)\": Al-Muharraq de 2005 a 2010)"),
    "2019/20": ("Kamil Al-Aswad", "Al-Riffa", 14, _D312 + "; o clube: a en dá o Al-Riffa (artigo da temporada e da liga) e a "
                "ar o Manama; fica o Al-Riffa pelo artigo do jogador na en (\"Kamil Al Aswad\": Al-Riffa de 2013 a 2024)"),
    "2020/21": ("Mahdi Abduljabbar", "Manama Club", 12, _D312),
    "2021/22": ("Mahdi Abduljabbar", "Manama Club", 17, _D312),
}
