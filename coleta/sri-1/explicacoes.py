"""Correções e casos especiais da liga do Sri Lanka, com a prova de cada um.

- CONSERTA_TEXTO: o texto da página da RSSSF que o leitor não entende ou que tem erro de digitação, corrigido antes da
  leitura: chave (temporada, nº) -> (texto da página, texto corrigido, motivo).
- JOGO_FORA: linhas de jogo da RSSSF que não entram: (temporada, mandante, visitante, placar "g-g") -> motivo.
- REPETIDOS: temporada -> (nº da linha a partir da qual o jogo do mesmo par com o mesmo placar é repetição, motivo).
- JOGO_CORRIGE: jogos da RSSSF com placar, mando ou data a corrigir (ou só a divergência anotada): chave (temporada,
  mandante, visitante, placar da RSSSF "g-g") -> {"gm", "gv", "data", "mandante", "visitante" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos ou as outras fontes que ficam (explicadas), por temporada.
- MANUAL: as tabelas finais parciais, digitadas da página (a RSSSF só dá parte dos números).
- ARTILHEIRO: o artilheiro publicado (o "Topscorer" da RSSSF), só com duas fontes que se conferem (D-75).
- REBAIXADO: a marca de rebaixado que a leitura da linha da tabela ("Relegated") não dá ou dá a mais, com a prova:
  (temporada, clube) -> (rebaixado?, nota da classificação). Conferido em todas as edições em 30/12/2026 contra a
  temporada seguinte (RSSSF): 1985 a 1998/99 sem nenhuma nota de rebaixamento nas páginas; 2002, 2006/07 ("Relegations
  not effective"), 2013 e 2014/15 ("eventually no clubs were relegated") sem rebaixado; os outros pela linha da tabela.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1997/98", 1): ("Saunders SC (Colombo) \nRatnams SC (Colombo) won 3-0 on penalties",
                     "Saunders SC (Colombo)   [3-0 pen]",
                     "final de 1997/98: a linha \"Ratnams SC (Colombo) won 3-0 on penalties\", embaixo do 0-0, vira a nota "
                     "\"[3-0 pen]\" do jogo (só a forma: o leitor lia a linha como outro jogo)"),
}
JOGO_FORA: dict = {
    ("2002", "Blue Eagles SC (Colombo)", "Sri Lanka Police SC", "1-0"):
        "a lista \"[Dec ?]\" do fim da página dá \"Police 1-0 Air Force\" e, oito linhas depois, \"Air Force 1-0 Police\"; o "
        "primeiro encontro foi o Air Force 2-1 Police da 6ª rodada, e o segundo (adiado em setembro, \"Police ppd Air Force\") "
        "é o Police 1-0 Air Force; o \"Air Force 1-0 Police\" é a mesma partida com os lados trocados e fica de fora",
    ("2002", "Negombo Youth SC", "Navy Sea Hawks FC", "2-0"):
        "na lista \"[Oct 7?]\" a RSSSF dá \"Negombo Y. 2-0 Navy\" e, quatro linhas depois, \"Navy 2-0 Negombo Youth\" (o mesmo "
        "2-0, com o vencedor trocado), e em 28/10 ainda \"Negombo Y. 1-0 Navy\": seriam três jogos do par num turno e "
        "returno; os dois 2-0 ficam de fora (um deles está errado, e a página não diz qual) e fica o 1-0",
    ("2002", "Navy Sea Hawks FC", "Negombo Youth SC", "2-0"): "ver Negombo Youth x Navy (o mesmo 2-0 com o vencedor trocado)",
}
# temporada -> (a linha da página depois da qual o jogo do mesmo par com o mesmo placar é repetição, motivo)
REPETIDOS: dict = {
    "2002": ("1.Negombo Youth 16   12   2   2   38",
             "a lista \"[Dec ?]\" do fim da página (depois do \"Top of table: 1.Negombo Youth 16 12 2 2 38\") repete jogos já "
             "listados com a data (\"Negombo Y. 2-1 Renown\", \"Java Lane 3-3 Saunders\", \"Army 3-1 Old Bens\", \"Navy 1-1 "
             "Saunders\", \"Ratnams 5-1 Old Bens\", \"Java Lane 1-0 Air Force\", \"Air Force 1-0 Victory\", \"Blue Star "
             "0-0 Java Lane\"): o jogo do mesmo par com o mesmo placar fica uma vez só, o de antes; os outros jogos da lista "
             "entram, sem a data"),
}
JOGO_CORRIGE: dict = {
    ("2011/12", "Navy Sea Hawks FC", "Don Bosco SC (Negombo)", "1-0"): {
        "gm": 3, "gv": 0, "awd": True, "campo": (1, 0),
        "motivo": "o jogo de 14/01/2012 em Welisara foi abandonado aos 35' com 1-0 para o Navy (os jogadores do Don Bosco "
                  "saíram de campo depois de um cartão vermelho) e a vitória foi dada ao Navy (Sunday Times de 15/01/2012, "
                  "\"Army, Blue Star victorious, Navy awarded win\": \"the match official awarded the win to the hosts\"); o "
                  "ogol dá o 1-0 de campo; o placar dado 3-0 é o que fecha a tabela da RSSSF (Navy 31-12, Don Bosco 27-20)"},
}
TABELA_RSSSF: dict = {
    "1988": "a RSSSF anota na tabela do grupo B \"total GD +4; presumably error at CTB\" (os gols pró passam os contra em 4); "
            "ficam os números da RSSSF",
    "1998/99": "a tabela da RSSSF não fecha: \"8 more wins than losses; 12 more goals conceded than scored (Java Lane's goal "
               "record must be wrong)\" (o Java Lane, 3-13-3 e 15-58, tem \"[?? - cf. Hyline]\": os gols repetem os do "
               "Hyline); ficam os números da RSSSF; dos jogos da fase de liga a RSSSF só tem uns 30 (\"[others unknown]\")",
    "2006/07": "a RSSSF dá entre colchetes o saldo de gols da federação, diferente em 4 clubes (Blue Star \"[26-21?]\", Negombo "
               "Youth \"[36-19?]\", Saunders \"[23-16?]\", Army \"[23-23?]\"); fica o número principal, que fecha com os 72 "
               "jogos",
    "2010/11": "a RSSSF dá a tabela final duas vezes: a primeira, do começo da página, com o New Young's 40-34 e o Blue Star "
               "21-18, e a segunda, do fim, com 43-38 e 25-21; a diferença é o Blue Star 4-5 New Young's da 22ª rodada (a "
               "primeira tabela corresponde a um 0-2, o placar do ogol); fica a segunda, que fecha com os 132 jogos e é igual "
               "à da Wikipédia; o ogol dá outro placar em mais 4 jogos (Police 6-1 New Young's: 6-0; New Young's 0-2 Kalutara "
               "Park: 1-2; Jupiters 2-5 Ratnam e Saunders 1-2 Police: o vencedor trocado), e a tabela da RSSSF e a da "
               "Wikipédia confirmam a RSSSF; o ogol grava a data um dia antes em 112 jogos (e a data da rodada programada em "
               "outros 17); fica a da RSSSF",
    "2011/12": "os 132 jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 2 clubes: Air Force 6-10-6 e "
               "22-24 (RSSSF 7-10-5 e 24-20) e New Young's 4-8-10 e 26-40 (3-8-11 e 22-42); a diferença bate com um New "
               "Young's x Air Force de 16/10/2011 que o ogol dá 4-1 e teria sido 0-3 (um jogo dado?), mas nenhuma fonte diz "
               "(o Sunday Times de 16 e 23/10/2011 não tem o jogo); ficam os jogos do ogol e a tabela da RSSSF na "
               "classificação; o Navy x Don Bosco de 14/01/2012 (o ogol dá 1-0) foi dado ao Navy (Sunday Times de "
               "15/01/2012) e entra com o 3-0, que fecha a tabela dos dois",
    "2013": "a tabela da Wikipédia (\"2013–14 Sri Lanka Football Premier League\") é diferente da RSSSF em 12 dos 20 clubes "
            "(Colombo 11-4-3, Army 11-4-3, Don Bosco 10-3-5...); a da RSSSF fecha com os 184 jogos dela, e fica; a lista de "
            "campeões da Wikipédia dá o Ratnam como vice, mas a final foi Renown 0-1 Air Force (22/12/2013, RSSSF): o vice é o "
            "Renown",
    "2014/15": "a tabela da Wikipédia conta como jogados os 6 jogos que a RSSSF dá sem placar (\"-\", não jogados: Kalutara "
               "Park x Air Force, Saunders x Super Sun, Army x Upcountry Lions, Pelicans x Colombo, Upcountry Lions x Super "
               "Sun e o replay Kalutara Park x New Young's), quase todos como vitória de 3-0, e por isso difere em 9 clubes "
               "(Colombo 20 jogos e 48-24; RSSSF 19 e 45-24); a tabela da RSSSF, sem esses jogos, fecha com os 203 jogos dela, "
               "e fica",
    "2016/17": "a tabela do Super 8 da Wikipédia dá ao Army 25-9 de gols (a RSSSF 25-12, que fecha com os jogos); na matriz da "
               "Wikipédia, Saunders 3-2 Super Sun é o placar de campo do jogo dado ao Super Sun (\"awarded 0-3; originally "
               "3-2\"), Super Sun 0-0 Police (RSSSF 0-1) e Renown 0-2 Blue Star com o mando trocado; fica a RSSSF",
    "2017/18": "a tabela da Wikipédia dá ao Solid 26-18 (RSSSF 26-28) e ao Upcountry Lions 32-51 (RSSSF 36-51); a da RSSSF fecha "
               "com os 153 jogos; o ogol tem os 144 jogos jogados com os mesmos placares (os 9 dados ficam de fora da conta), "
               "mas grava a data da rodada programada (96 datas diferentes) e o ano 2017 nos 9 jogos de janeiro de 2018; fica "
               "a data da RSSSF",
    "2018/19": "o ogol tem os 136 jogos com os mesmos placares, mas grava a data da rodada programada (97 datas diferentes, até "
               "50 dias); fica a data da RSSSF",
    "2021": "a matriz de resultados da Wikipédia não tem o mando (cada par uma vez, na linha do clube que vem antes na ordem "
            "alfabética; todos os jogos em Colombo, no Sugathadasa e no Racecourse); pelo par e pelo placar, 43 de 45 batem: "
            "o Navy 1-0 Upcountry Lions é o placar de campo do jogo dado ao Upcountry Lions (\"awarded 0-3; originally 1-0\") "
            "e o Blue Eagles 3-2 Blue Star tem o vencedor trocado (a RSSSF dá Blue Star 3-2 Blue Eagles em 11/01/2022, e a "
            "tabela da RSSSF e a da Wikipédia dão 0 vitórias ao Blue Eagles); as caixas de jogo dão o mesmo placar em 43 "
            "jogos (um com o mando trocado); os autores dos gols vêm das caixas, quando o placar é o mesmo e a caixa tem o "
            "autor de todos os gols; o ogol grava a data da rodada programada em 21 jogos",
}

def _l(pos, nome, jogos=None, v=None, e=None, d=None, gp=None, gc=None, pontos=None, nota="", so_pub=False) -> dict:
    return {"pos": pos, "nome": nome, "jogos": jogos, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pontos": pontos,
            "obs": "", "nota": nota, "so_pub": so_pub, "titulo": "Final Table"}


MANUAL: dict = {
    # "Top of Table (just before end of season)": só a linha do Police tem os números
    "1996": [_l(1, "Police SC (Colombo)", 16, 12, 2, 2, None, None, 38), _l(2, "Saunders SC (Colombo)"),
             _l(3, "Jupiter SC (Negombo)")],
    # a segunda "Final Table" da página (a primeira é anterior: o Jupiter com 12 jogos); as duas colunas "+27" e "+22"
    # do Negombo Youth e do Air Force não são o saldo (o Saunders, 1º, tem 24-10) e ficam de fora
    "2001/02": [_l(1, "Saunders SC", 13, 9, 4, 0, 24, 10, 31), _l(2, "Negombo Youth SC", 13, 6, 6, 1, None, None, 24),
                _l(3, "Jupiters SC Negombo", 13, 6, 6, 1, None, None, 24), _l(4, "Air Force SC", 13, 7, 3, 3, None, None, 24),
                _l(5, "Blue Star SC Kalutara", 13, 6, 4, 3, None, None, 22), _l(6, "Renown SC", 13, pontos=20),
                _l(7, "Java Lane SC", 13, pontos=17), _l(8, "Victory SC", 13, pontos=16), _l(9, "Navy SC", 13, pontos=16),
                _l(10, "Pettah United SC", 13, pontos=12), _l(11, "Old Bens SC", 13, pontos=12),
                _l(12, "Army SC", 13, pontos=10), _l(13, "Cooray SC", 13, pontos=10, nota="foi ao playoff do rebaixamento e caiu"),
                _l(14, "Ratnam SC", 13, pontos=9, nota="foi ao playoff do rebaixamento e ficou")],
    # "Top of Final Table": o Negombo Youth e o Police; o Pettah United sem a posição (fica só em tabelas_publicadas)
    "2002": [_l(1, "Negombo Youth", 26, 18, 3, 5, None, None, 57),
             _l(2, "Police", 26, pontos=51, nota="a RSSSF dá \"51 (41?)\""),
             _l(None, "Pettah United", 26, 2, 12, 12, None, None, 18, so_pub=True)],
    # "Final Table": só o Blue Star completo; do 10º ao 13º sem a ordem ("10-13.Java Lane SC, Old Bens SC, Renown SC
    # and Victory SC"), na ordem da página
    "2003": [_l(1, "Blue Star SC (Kalutara)", 28, 16, 9, 3, 44, 25, 57), _l(2, "Ratnam SC", 28, pontos=53),
             _l(3, "Negombo Youth SC", 28, 15, 5, 8, None, None, 50), _l(4, "Air Force SC", 28, pontos=50),
             _l(5, "Police SC"), _l(6, "Army SC"), _l(7, "Navy SC"), _l(8, "Jupiters SC (Negombo)"), _l(9, "Saunders SC"),
             _l(10, "Java Lane SC", nota="do 10º ao 13º lugar a RSSSF não dá a ordem"),
             _l(11, "Old Bens SC", nota="do 10º ao 13º lugar a RSSSF não dá a ordem"),
             _l(12, "Renown SC", nota="do 10º ao 13º lugar a RSSSF não dá a ordem"),
             _l(13, "Victory SC", nota="do 10º ao 13º lugar a RSSSF não dá a ordem"),
             _l(14, "Matara SC", 28, pontos=21, nota="rebaixado"), _l(15, "Hyline SC (Dangolla)", 28, pontos=21, nota="rebaixado")],
}
ARTILHEIRO: dict = {
    "2003": [{"jogador": "M.A.M. Farzeen", "clube": "Blue Star SC",
              "gols": 19, "fonte": "RSSSF (srilanka04: \"Topscorer: M.A.M. Farzeen (Blue Stars) 19\"; a Wikipédia também)"}],
    "2006/07": [{"jogador": "Kasun Jayasuriya", "clube": "Ratnam SC", "gols": 24,
                 "fonte": "RSSSF (srilanka07: \"24 Kasun Jayasooriya (Ratnam) (also reported with 23 goals)\"; a Wikipédia dá 24)"}],
    "2007": [{"jogador": "Kasun Jayasuriya", "clube": "Ratnam SC", "gols": 12,
              "fonte": "RSSSF (srilanka08: \"12 Kasun Jayasuriya (Ratnam)\"; a Wikipédia também)"}],
    "2008": [{"jogador": "Kasun Jayasuriya", "clube": "Renown SC (Colombo)", "gols": 13,
              "fonte": "RSSSF (srilanka08a: \"13 Kasun Jayasuriya (Renown)\"; a Wikipédia também; na mesma página ele marca "
                       "pelo Ratnam na semifinal de 10/12/2008)"}],
    "2009": [{"jogador": "Mohamed Fazal", "clube": "Renown SC (Colombo)", "gols": 14,
              "fonte": "RSSSF (srilanka2010: \"14 Mohamed Fazal (Renown)\"; a Wikipédia também)"}],
    "2014/15": [{"jogador": "Mohamed Izzadeen", "clube": "Defenders FC", "gols": 26,
                 "fonte": "RSSSF (srilanka2014: \"26 M. Issadeen (Army)\"; a Wikipédia: Mohamed Izzadeen, Army SC, 26)"}],
    "2015": [{"jogador": "M.C.M. Rifnaz", "clube": "Renown SC (Colombo)", "gols": 9,
              "fonte": "Wikipédia (\"Top scorers\" do artigo da liga) e Sunday Times de 06/12/2015 (\"Colombo FC wins Dialog "
                       "Champions League\": \"The award for the highest goal scorer went to M.C.M. Rifnaz of Renown. He scored "
                       "nine goals in the competition\")"}],
    # 2016/17 fora (D-75, 02/01/2027): o número (18) só pelo Sunday Times; o artigo da temporada da Wikipédia dá os dois
    # nomes sem o número, e a lista do artigo da liga dá 11 ao Job Michael (ARTILHEIRO_FORA)
    "2021": [{"jogador": "Shenal Sandesh", "clube": "Blue Star SC", "gols": 10,
              "fonte": "RSSSF (srilanka2022: \"10 Shenal Sandesh (Blue Star SC)\"; a Wikipédia: Senal Sandesh Pingho, 10)"}],
}
# os artilheiros que saíram pela D-75 (uma fonte só para o nome e os gols): temporada -> a nota da edição, com as fontes
ARTILHEIRO_FORA: dict = {
    "2016/17": "artilheiro fora (D-75: uma fonte só para os gols): o Sunday Times de 05/03/2017 (\"Colombo FC for the second "
               "successive time\") dá Job Michael (Renown) e M.N.M. Izzadeen (Army) com 18 gols cada; o artigo da temporada "
               "da Wikipédia dá os dois nomes sem o número (\"Job Michael and M.N.M. Izzadeen\"), e a lista do artigo da liga "
               "dá 11 ao Job Michael; procurado em 02/01/2027 no Sunday Times de 12/03/2017, no Daily FT e na RSSSF "
               "(srilanka2017, sem artilheiro)",
}
# os rebaixados conhecidos fora da classificação (edição sem tabela ou clube excluído): temporada -> [(clube, nota)];
# entram sem posição e sem números, com a marca (código comum (e), 02/01/2027)
REBAIXADO_FORA: dict = {
    "1997": [(c, "posição desconhecida; rebaixado: RSSSF (srilanka97: \"Relegated: Super Beach SC, Sunny Mount SC, "
                 "Colpetty United SC, Pelicans SC\")") for c in ("Super Beach SC", "Sunny Mount SC", "Colpetty United SC",
                                                                  "Pelicans SC")],
    "2001/02": [("Wanathamulla Youth SC", "posição desconhecida; excluído no fim de janeiro de 2002 (\"league reduced to 14 "
                                          "teams after Wanathamulla Youth SC were thrown out\") e rebaixado pelo playoff "
                                          "(\"SC Cooray and Wanathamulla YSC were relegated\", srilanka02)")],
}
# (temporada, clube) -> (rebaixado?, nota). A linha da tabela da RSSSF diz "Relegated" (ou "Segment B") nas outras.
_RED_2000 = ("não ficou na 1ª divisão de 2001/02, reduzida de 22 para 16 clubes (os 14 primeiros, o Victory e o Premil): "
             "está na 2ª divisão de 2001/02 na página seguinte da RSSSF (srilanka02, \"Second Level 2001/02, Division One\"")
_REF_2019 = ("rebaixado pela reforma da liga: \"due to a league reform (a 10-team Super League will be the top level "
             "competition in 2020), eventually only the top-8, Air Force (as Blue Eagles) and New Young's remained at the top "
             "level\" (RSSSF srilanka2019); jogou o Champions League de 2022, que \"served as second level competition\" "
             "(srilanka2022)")
REBAIXADO: dict = {
    **{("2000/01", c): (True, _RED_2000 + g + ")") for c, g in (
        ("Sri Lanka Police SC", ", grupo A: \"Police SC\"; \"Division One Champions: Police SC\", e voltou pelo playoff"),
        ("Maligawatte Youth SC", ", grupo B"), ("New Young's FC", ", grupo B: \"New Youngs SC Wennappuwa\""),
        ("Red Diamonds SC", ", grupo A: \"Red Diamond SC Kandy\""), ("Pelicans SC", ", grupo B: \"Pelicans SC Kurunegela\""),
        ("Hyline SC", ", grupo A: \"Hyline SC Kandy\""), ("Youngsters SC", ", grupo B"),
        ("York SC (Kandy)", ": \"Kandy York SC\" no grupo A e \"York SC\" no grupo B; os dois York na 2ª divisão"))},
    # D-319 (02/01/2027, SRI1-001): caiu no campo e ficou pela desistência de outro: fica a marca, com a nota (D-269)
    ("2003", "Matara City SC"): (True, "rebaixado (\"14.Matara SC ... Relegated\", srilanka04; a página não diz que o "
                                       "rebaixamento foi anulado); ficou na 1ª divisão de 2004/05 (srilanka05: \"13.Matara "
                                       "SC\" no \"Kit Premier League\" de 16 clubes): a liga foi a 16 e o Pettah United "
                                       "desistiu (\"withdrew for financial reasons\"); D-319"),
    ("2011/12", "Civil Security SC"): (True, "rebaixado (\"Relegated\", como Nandimithra SC); jogou a 2ª divisão de 2012/13 e "
                                              "voltou para a 1ª divisão ampliada de 2013 (RSSSF srilanka2013: \"2 clubs promoted "
                                              "in 2012/13 (both had been relegated in 2011/12)\", \"second level 2012/13 "
                                              "runners-up\")"),
    ("2011/12", "Java Lane SC"): (True, "rebaixado (\"Relegated\"); jogou a 2ª divisão de 2012/13 e voltou para a 1ª divisão "
                                         "ampliada de 2013 (RSSSF srilanka2013: \"2 clubs promoted in 2012/13 (both had been "
                                         "relegated in 2011/12)\", \"second level 2012/13 winners\")"),
    **{("2018/19", c): (True, _REF_2019) for c in ("Matara City SC", "Solid SC", "Java Lane SC", "Pelicans SC",
                                                     "Saunders SC")},
}
# o nome do autor nas caixas de jogo da Wikipédia -> o do artilheiro, quando o link da caixa confirma (D-313; D-324,
# 02/01/2027): (temporada, clube, nome na caixa) -> o que fica. 2021: "[[Senal Sandesh Pingho|Sandesh Pingho]]" nas caixas
# é o "[[Senal Sandesh Pingho]] (10 goals)" do artigo e o "10 Shenal Sandesh (Blue Star SC)" da RSSSF (srilanka2022)
NOME_CAIXA: dict = {
    ("2021", "Blue Star SC", "Sandesh Pingho"): "Shenal Sandesh",
    ("2021", "Blue Star SC", "Sandesh Pingo"): "Shenal Sandesh",
}
