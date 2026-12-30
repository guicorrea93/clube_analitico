"""Correções com prova e explicações da liga de Mianmar (mya-1), usadas pelo ler_rsssf.py, pelo fontes.py e pelo
importar.py.

- CONSERTA_TEXTO: {(temporada, n): (texto da página, texto certo, motivo)}: erro de digitação na página da RSSSF, com a
  prova no motivo.
- OGOL_CORRIGE: {(temporada, nome no ogol): {"clube": nome de exibição}}: o nome do ogol que não é o clube da regra.
- AWD: {(temporada, mandante, visitante): {"gm", "gv", "motivo", "campo"}}: jogo decidido fora de campo que a fonte não
  marca.
- JOGO_CORRIGE: {(temporada, data, mandante, visitante): {campos novos, "motivo"}}: o jogo do ogol corrigido com prova.
- RETOMADA, AWD_SEM_GOLS, SEM_DATA_RODADA: casos do modelo (vazios aqui).
- VICE: {temporada: (vice, motivo)}: o vice que não é o 2º da tabela.
- TABELA_RSSSF: {temporada: texto}: o que não fecha na tabela da RSSSF, explicado.
- LINHAS_EXTRA: {temporada: [(pos, nome, jogos, v, e, d, gp, gc, pontos, obs)]}: a linha que a RSSSF dá sem os números.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2014", 1): ("2-1 Nay Pyi Taw          \nGFA                  0-1 Magwe",
                  "2-1 Nay Pyi Taw          \nMagwe                1-0 GFA",
                  "rodada 20 (14/09/2014): a RSSSF dá \"GFA 0-1 Magwe\", o mesmo mando e o mesmo placar do jogo da rodada 8 "
                  "(23/03); a caixa de jogo da Wikipédia e o ogol dão Magwe 1-0 GFA, e a tabela da RSSSF fecha igual"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
RETOMADA: dict = {}
AWD_SEM_GOLS: set = set()
SEM_DATA_RODADA: dict = {}
VICE: dict = {}
LISTA_WIKI: dict = {}
TABELA_RSSSF: dict = {
    "2007/08": "a tabela da RSSSF é incoerente e entra como publicada (decisão do Guilherme de 23/12/2026): os clubes têm "
               "de 9 a 13 jogos, o total de jogos é ímpar (151 participações), e a própria RSSSF avisa \"1 more win than "
               "loss; odd number of matches; total goal difference +1\"; o Ministry of Commerce aparece com 5 pontos a "
               "menos (\"[-5]\"); o campeão é o Finance and Revenue, como na lista de campeões",
}
LINHAS_EXTRA: dict = {
    "2004/05": [(16, "Padamya Naga", 15, None, None, None, None, None, None,
                 "a RSSSF dá a linha sem os números (\"Padamya Naga (= Ruby Dragon) ?\"); pela nota da página (\"12 more "
                 "wins than losses, overall goal difference 48\"), 12 derrotas a mais que vitórias e saldo de -48")],
}
# REBAIXAMENTO (parecer da revisão de 30/12/2026): o rebaixado que a tabela não marca (a linha de corte, a nota depois
# da tabela) e o que ela marca mas a temporada seguinte desfaz; temporada -> {clube: (rebaixado ou não, a prova)}
REBAIXAMENTO: dict = {
    "2002/03": {c: (False, "a tabela da RSSSF dá \"Relegated\", mas o clube está na Premier League de 2003/04, que passou "
                           "de 14 para 16 clubes (com o Malikha e o Mining, os 2 primeiros da First Division)")
                for c in ("Tatmadaw", "Ministry of Electric Power")},
    "2012": {c: (True, "rebaixado: abaixo da linha de corte da tabela da RSSSF (\"-----\" depois do 12º), e o clube está "
                       "na MNL-2 de 2013 (RSSSF myan2013: \"MNL-2 New Holland League 2013\")")
             for c in ("Mawyawadi", "Chin United")},
}
# o artilheiro da Wikipédia en ("Myanmar National League", Golden Boot, lida em 30/12/2026), a segunda fonte da soma
# dos gols com autor (D-75): temporada -> (jogador, gols)
ARTILHEIRO_WIKI: dict = {
    "2009/10": ("Soe Min Oo", 12), "2010": ("Jean-Roger Lappé-Lappé", 20), "2011": ("Charles Obi", 18),
    "2012": ("Saša Ranković", 20), "2013": ("César Augusto", 20), "2014": ("César Augusto", 26),
    "2015": ("César Augusto", 28), "2018": ("Joseph Mpande", 18), "2019": ("Win Naing Soe", 18),
    "2020": ("Raphael Success", 16), "2022": ("Yan Kyaw Htwe", 14), "2023": ("Bello", 13),
    "2024/25": ("Yan Kyaw Htwe", 13), "2025/26": ("Sa Aung Pyae Ko", 17),
}
# a nota de um jogo (pendência de fonte de 30/12/2026): (temporada, data, mandante, visitante) -> nota; o Soccerway é o
# feed de resultados das páginas, guardado em data/coleta/mya-1/soccerway/<ano>.json (2010, 2011 e 2016)
NOTA_JOGO: dict = {
    ("2010", "2010-09-11", "Shan United", "Zeyar Shwe Myay"): (
        "o Soccerway (M-League 2010) dá o mando trocado (Zeyar Shwe Myay 1-0 Shan United), o que desfaria o par com o Shan "
        "United em casa nos dois jogos; fica o mando da RSSSF e do ogol (nos outros 11 pares repetidos de 2010 o Soccerway "
        "dá o mesmo mando da lista)"),
    ("2016", "2016-08-13", "Ayeyawady United", "Zeyar Shwe Myay"): (
        "placar 3-1 da RSSSF, que fecha a tabela, e do Soccerway (M-League 2016, 21ª rodada, \"Ayeyawady 3-1 Zeyar Shwe "
        "Myay\"); o ogol e a Wikipédia en dão 2-1"),
}
