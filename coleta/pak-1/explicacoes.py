"""Correções e casos especiais da 1ª divisão do Paquistão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e de diagramação da página da RSSSF, corrigidos antes da leitura: chave (temporada,
  nº) -> (texto da página, texto corrigido, motivo).
- FORA_RSSSF: jogos do trecho da RSSSF que não são do campeonato: chave (temporada, nome do mandante, nome do visitante
  na RSSSF) -> motivo.
- WIKI_CORRIGE: placares das fichas da Wikipédia trocados pelo da RSSSF, com a prova: chave (temporada, mandante,
  visitante) -> (gm, gv, motivo).
- WIKI_FORA: fichas da Wikipédia repetidas ou no lugar errado: chave (temporada, grupo, mandante, visitante) -> motivo.
- CORRIGE_RSSSF: placares da lista da RSSSF trocados, com a prova: chave (temporada, mandante, visitante, data) -> (gm,
  gv, motivo).
- OGOL_CORRIGE, AWD, JOGO_CORRIGE: o ogol e os jogos dados fora de campo que a RSSSF não marca (nenhum).
- EXTRAS: jogos a mais das edições só com o campeão (nenhum: a final da lista entra pelo campeoes.py).
- TABELA_RSSSF: diferenças entre a tabela publicada e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- VICE: o vice da lista trocado por outra fonte (nenhum).
- ARTILHEIROS: o artilheiro da edição pela lista da fonte (a soma dos autores das fichas da Wikipédia não serve: o mesmo
  jogador aparece com o nome inteiro numa ficha e só com o sobrenome em outra): temporada -> [(jogador, clube, gols,
  fonte)]. Só com duas fontes que se conferem (D-75; revisto em 30/12/2026): a lista da RSSSF e a da Wikipédia com o
  mesmo jogador e o mesmo número. Só as listas finais: a de 2004 da RSSSF é do começo de setembro ("early Sep": Imran
  Hussain 20) e não bate com a final da Wikipédia (Arif Mehmood 20); a de 2007/08 da RSSSF é de 29/1/2008, depois do
  último jogo do WAPDA (só o Afghan x KPT de 30/1 vem depois), e bate com a da Wikipédia. Ficaram fora por ter uma
  fonte só: 1997-1 (Zahid Niaz, PIA, 7: só a RSSSF; a Wikipédia não tem o artigo), 2001 (Allah Nawaz, KRL, e Gohar
  Zaman, Allied Bank, 6: só a Wikipédia; a RSSSF não tem a lista e os autores dela, em 31 dos 37 jogos, dão 2 ao Gohar
  Zaman), 2006/07, 2014/15 e 2018/19 (só a Wikipédia).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2007/08", 1): ("Afghan          awd NBP                      [not played due to heavy\nWAPDA           2-1 Army"
                     "                      snowfall; awarded 0-0]",
                     "Afghan          awd NBP                      [not played due to heavy snowfall; awarded 0-0]\n"
                     "WAPDA           2-1 Army",
                     "o fim da nota do Afghan x NBP de 28/1/2008 (\"not played due to heavy snowfall; awarded 0-0\") vem na "
                     "coluna da direita da linha de baixo, a do WAPDA 2-1 Army: a nota volta para o jogo dela"),
    ("2005", 1): ("[Oct 13]\nwAPDA                   1-2 PTCL", "[Oct 13]\nWAPDA                   1-2 PTCL",
                  "o WAPDA 1-2 PTCL de 13/10/2005 vem com a sigla em minúscula (\"wAPDA\") e não era lido: é o segundo "
                  "PTCL x WAPDA, que faltava (com ele a lista tem os 132 jogos e a tabela da RSSSF fecha nas linhas dos "
                  "dois clubes); o mando é o da lista (os dois jogos do par com o WAPDA na frente; nenhuma outra fonte "
                  "tem o jogo)"),
}
FORA_RSSSF: dict = {
    ("2001", "KMC", "PIA"): "jogo antes da fase de grupos (RSSSF: \"Matches scheduled before actual group stage "
                            "(demonstration matches?)\"); o KMC desistiu do campeonato",
}
WIKI_CORRIGE: dict = {
    ("1984", "WAPDA", "Pakistan Railways"): (0, 1, "a ficha da Wikipédia dá 0-2 na final; a página da RSSSF (\"WAPDA  0-1 "
                                                   "Pakistan Railways\") e a lista de campeões (\"Railways  1-0 W.A.P.D.A.\") "
                                                   "dão 1-0 para o Railways: fica o placar da RSSSF, sem os autores da "
                                                   "ficha"),
}
WIKI_FORA: dict = {
    ("1984", "Grupo A", "Karachi B", "Malakand Division"):
        "a ficha Karachi Greens 3-1 Malakand Division aparece duas vezes, no grupo A e no grupo B; os dois são do grupo B "
        "(a tabela da RSSSF e a da Wikipédia): fica só a do grupo B",
}
CORRIGE_RSSSF: dict = {
    ("2004", "KRL", "Pakistan Army", "2004-06-08"):
        (1, 0, "a lista da RSSSF dá KRL 0-1 Army em 8/6, sem autores; a matriz de resultados da Wikipédia dá 1-0 para o "
               "KRL, e com 1-0 a tabela da própria RSSSF fecha nas linhas dos dois clubes (KRL 23-4-3, 98-24; Army 23-5-2, "
               "98-16; com 0-1 seriam 22-4-4 e 24-5-1)"),
    ("2004", "PTCL", "Young Eleven", "2004-08-12"):
        (4, 2, "a lista da RSSSF dá PTCL 4-1 Young XI DIK em 12/8, sem autores; a matriz da Wikipédia dá 4-2, e com 4-2 a "
               "tabela da RSSSF fecha nas linhas dos dois clubes (PTCL 63-29, Young XI 38-90; com 4-1 seriam 63-28 e 37-90)"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
SEM_DATA_RODADA: dict = {}
VICE: dict = {}
EXTRAS: dict = {}
TABELA_RSSSF: dict = {
    "2004": "a RSSSF tem 189 dos 240 jogos; os 51 que faltam vêm da matriz de resultados da Wikipédia, sem a data (2 deles, "
            "o Pakistan Army 6-0 Afghan Club e o Mardan FC 2-5 Naka Muhammadan, com o dia 7/9/2004 pelo Dawn). A tabela "
            "da RSSSF não fecha em quatro clubes, por 1 gol ou 1 resultado: o Pakistan Navy 2-0 KPT de 17/9 (a RSSSF dá os "
            "dois autores do Navy, Nomi Martin e Abdul Khalid; a matriz da Wikipédia dá 1-1, que fecharia a tabela: Navy "
            "14-11-5, 62-28; KPT 18-7-5, 68-34) e os gols do Naka Muhammadan x Mardan FC (a tabela dá um gol a mais ao "
            "Naka, 32-154, e um sofrido a mais ao Mardan, 20-116; a RSSSF dá 2-1 em 6/8 com os três autores, e a matriz dá "
            "3-1 nesse jogo e 2-5 no outro, que a RSSSF não tem): ficam os placares da RSSSF, com os autores; a matriz da "
            "Wikipédia também erra o Wohaib 1-0 Panther Club de 6/6 (dá 5-0, e a tabela fecha com 1-0)",
    "2005": "a RSSSF tem os 132 jogos (o segundo PTCL x WAPDA, de 13/10, entrou em 30/12/2026: a sigla \"wAPDA\" em "
            "minúscula impedia a leitura; com ele a tabela da RSSSF fecha com os jogos); o Afghan Club x Panther Club (\"bt\", \"missing goals of 1 match\") entra só com o vencedor; a tabela da "
            "Wikipédia dá 24-26 de gols ao Habib Bank (a RSSSF 24-36)",
    "2007/08": "a tabela da Wikipédia dá ao Pakistan Railways 4-7-15, 22-51 (a RSSSF 5-6-15, 23-49, que fecha com os jogos)",
    "2009": "a matriz de resultados da Wikipédia difere da RSSSF em 5 placares; em três deles dá 0-3 (Baloch Nushki x "
            "Habib Bank, Baloch Nushki x Pak Elektron, Afghan x PMC Athletico), onde a RSSSF dá o placar de campo (0-0, 1-0 "
            "e 2-1); a tabela da RSSSF fecha com os jogos da RSSSF, que ficam",
    "2010": "a matriz da Wikipédia difere da RSSSF em 3 placares e a tabela da Wikipédia dá 20-36 de gols ao Sui Southern "
            "Gas (a RSSSF 36-72); a tabela da RSSSF fecha com os jogos da RSSSF, que ficam",
    "2011": "a RSSSF só tem a tabela; a da Wikipédia difere em 6 clubes por 1 ou 2 gols (KRL 56-10 x 54-9, WAPDA 41-25 x "
            "40-23...); fica a da RSSSF",
    "2012/13": "a tabela da Wikipédia dá 22-29 de gols ao Zarai Taraqiati (a RSSSF 22-39, que fecha com os jogos)",
    "2013/14": "a tabela da Wikipédia difere da RSSSF em 11 clubes (1 a 3 gols ou um resultado); a da RSSSF fecha com os "
               "240 jogos da RSSSF e fica",
    "2014/15": "a matriz de resultados da Wikipédia difere da RSSSF em 12 placares e a tabela da Wikipédia dá 29-28 ao KPT e "
               "13-25 ao Pakistan Railways (a RSSSF 29-38 e 13-45); a tabela da RSSSF fecha com os 132 jogos da RSSSF, que "
               "ficam",
    "2018/19": "a matriz de resultados da Wikipédia difere da RSSSF em 6 placares: em três pares (KRL x Navy, NBP x Afghan e Army x Baloch "
               "Nushki, em 16/11/2018 e em 1 e 2/1/2019) a RSSSF e o ogol dão os dois jogos com o mesmo mandante, e a "
               "matriz põe um deles no outro mando; nos outros três a matriz erra (a tabela da RSSSF e o ogol fecham com a "
               "RSSSF)",
    "1960": "grupo 1: a tabela da Wikipédia dá ao Punjab 2 vitórias, 0 empate e 1 derrota, 10-8; as fichas do grupo dão 1-1-1 "
            "e 10-9 (Punjab 5-1 NWFP, Karachi 5-2 Punjab e Punjab 3-3 Balochistan), e as linhas dos outros três clubes fecham "
            "com as fichas: a linha do Punjab da tabela está errada (os 3-3 com o Balochistan viram 3-2 na linha dele, mas não "
            "na do Balochistan); ficam as fichas",
    "2000": "grupo A: a tabela da RSSSF (e a da Wikipédia, que a copia) dá 3-4 de gols ao Police e 3-9 ao Punjab Reds; os três "
            "jogos do grupo (ABL 6-1 Police, ABL 2-0 Punjab Reds, Police 3-2 Punjab Reds) dão 4-8 e 2-5, e a linha do ABL "
            "(8-1) fecha com eles: ficam os jogos",
}
ARTILHEIROS: dict = {
    "2000": [("Gohar Zaman", "Allied Bank", 7, "RSSSF (paki00: \"Topscorer: Gohar Zaman (ABL) 7 goals\") e Wikipédia "
                                               "(artigo da temporada: \"top_goal_scorer\", 7 gols)")],
    "2003": [("Imran Hussain", "Pakistan Army", 7, "RSSSF (paki03: \"Topscorers\") e Wikipédia; a soma dos autores das "
                                                   "fichas da Wikipédia (105 dos 105 gols, os 42 jogos) também dá 7 (D-324)")],
    "2005": [("Imran Hussain", "Pakistan Army", 21, "RSSSF (paki05: \"Topscorers\") e Wikipédia (\"Top scorers\")")],
    "2007/08": [("Arif Mehmood", "WAPDA", 21, "RSSSF (paki07: \"Topscorers (Jan 29)\", depois do último jogo do WAPDA) "
                                             "e Wikipédia (\"Top scorers\")")],
    "2008": [("Muhammad Rasool", "KRL", 22, "RSSSF (paki08: \"Topscorer\") e Wikipédia (\"Top scorer\")")],
    "2009": [("Arif Mehmood", "WAPDA", 20, "RSSSF (paki09: \"Topscorers\") e Wikipédia (\"Top goalscorers\")")],
    "2010": [("Arif Mehmood", "WAPDA", 21, "RSSSF (paki2010: \"Topscorers\") e Wikipédia (\"Top goalscorers\")")],
    "2012/13": [("Kaleemullah", "KRL", 35, "RSSSF (paki2012: \"Topscorer\") e Wikipédia (\"Top scorers\")")],
}
# artilheiro de uma fonte só, fora (D-75, código comum (c) de 02/01/2027): a nota vai na observação da edição, com as
# fontes: temporada -> texto
ARTILHEIRO_FORA: dict = {
    "1997-1": "a RSSSF dá \"Topscorer: Zahid Niaz (PIA) 7\" (paki97); a Wikipédia não tem o artigo da edição",
    "2001": "a Wikipédia dá Allah Nawaz (KRL) e Gohar Zaman (Allied Bank), 6 cada; a RSSSF não tem a lista, e os autores "
            "dela (31 dos 37 jogos) dão 2 ao Gohar Zaman; a soma dos autores do pacote (106 dos 106 gols) também dá 6 aos "
            "dois, mas vem das fichas do mesmo artigo da Wikipédia: uma fonte só (D-324)",
    "2004": "a Wikipédia dá Arif Mehmood (WAPDA), 20 gols; a RSSSF só dá \"Eventual topscorer: Arif Mehmood (WAPDA)\", "
            "sem o número (a lista dela é do começo de setembro: \"Topscorers (early Sep)\", Imran Hussain 20)",
    "2006/07": "só a Wikipédia (Arif Mehmood, WAPDA, 14 gols); a RSSSF não tem a lista",
    "2011": "só a Wikipédia (Jadeed Khan, Afghan Chaman, 22 gols); a RSSSF só tem a tabela final",
    "2013/14": "só a Wikipédia (Muhammad Bin Younus, Karachi Port Trust, 27 gols); a RSSSF não tem a lista",
    "2014/15": "só a Wikipédia (Muhammad Rasool, 22 gols); a RSSSF não tem a lista",
    "2018/19": "só a Wikipédia (Ansar Abbas, 15 gols, com a tabela \"updated 13 January 2019\"); a RSSSF não tem a lista",
}
# o nome curto das fichas da Wikipédia -> o nome do jogador, quando o link da ficha confirma (D-313: a fonte com o id
# do jogador; D-324, 02/01/2027: o artilheiro com o mesmo nome dos gols): (temporada, clube, nome na ficha) -> o que fica
NOME_LINK: dict = {
    ("2000", "Allied Bank", "Zaman"): "Gohar Zaman",        # "[[Gohar Zaman|Zaman]]" nas 4 fichas (5 gols)
    ("2001", "Allied Bank", "Zaman"): "Gohar Zaman",        # "[[Gohar Zaman|Zaman]]" nas 3 fichas (6 gols)
    ("2003", "Pakistan Army", "Hussain"): "Imran Hussain",  # "[[Imran Hussain (footballer)|Hussain]]" nas 3 fichas (5 gols)
}
