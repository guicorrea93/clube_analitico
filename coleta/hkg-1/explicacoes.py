"""Correções e casos especiais da liga de Hong Kong, com a prova de cada um.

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
- REBAIXADO e NAO_REBAIXADO (revisão do rebaixamento, 30/12/2026): temporada -> {clube: nota com a prova}; o
  importar.py (rebaixamento) marca ou desmarca o "rebaixado" da classificação final.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1997/98", 1): ("\t4-0 (26/12)\t1-2 (24/11)", "\t0-4 (26/12)\t1-2 (24/11)",
                     "primeira fase, Yee Hope x Sing Tao (26/12/1997): a tabela de confrontos dá 4-0, com o placar virado; "
                     "a tabela da RSSSF só fecha com 0-4 (Sing Tao 8-2-4, 28-12; Yee Hope 4-3-7, 13-18; com o 4-0, 7-2-5, "
                     "24-16 e 5-3-6, 17-14)"),
    ("1999/00", 1): ("Kitchee \t4-0 (30/4)", "Kitchee \t0-4 (30/4)",
                     "grupo do rebaixamento, Kitchee x Instant-Dict (30/04/2000): a tabela de confrontos dá 4-0, com o placar "
                     "virado; a tabela da RSSSF só fecha com 0-4 (Instant-Dict 6-0-0 e 29-13 com o bônus de 10-10, ou seja, "
                     "19-3 nos jogos; Kitchee 3-0-3; com o 4-0, 5-0-1 e 4-0-2)"),
    ("2000/01", 1): ("South China   3-0 Happy Valley ", "South China   0-3 Happy Valley ",
                     "primeira fase, rodada 7, South China x Happy Valley (28/09/2000): a página dá 3-0, com o placar virado; "
                     "a tabela da RSSSF só fecha com 0-3 (Happy Valley 9-4-1, 49-15; South China 8-4-2, 27-20; com o 3-0, "
                     "8-4-2, 46-18 e 9-4-1, 30-17)"),
    ("2000/01", 2): ("\nnstant-Dict   2-0 Kitchee", "\nInstant-Dict  2-0 Kitchee",
                     "primeira fase, rodada 11: \"nstant-Dict\" sem o I"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
# temporadas retomadas no ano seguinte (2019/20: parada em março de 2020 pela covid-19; as rodadas 11 a 18 foram de
# setembro a outubro de 2020, e a página da RSSSF não diz o ano): temporada -> (primeira rodada da retomada, motivo)
RETOMADA: dict = {
    "2019/20": (11, "a liga parou em março de 2020 pela covid-19 e voltou em 19/09/2020 (rodadas 11 a 18, até outubro; a "
                    "página da RSSSF dá as datas sem o ano; as caixas de jogo da Wikipédia e o ogol confirmam 2020)"),
}
AWD_SEM_GOLS: set = set()
SEM_DATA_RODADA: dict = {}
VICE: dict = {
    "1993/94": ("Double Flower", "a lista da RSSSF dá o South China, mas a tabela final da própria RSSSF e a lista de "
                                 "campeões da Wikipédia dão o Instant-Dict em 2º (39 pontos; o South China fez 30, em 3º)"),
}
# a lista de campeões da Wikipédia diferente da da RSSSF (fica a da RSSSF): temporada -> nota
LISTA_WIKI: dict = {
    "1911/12": "a lista de campeões da Wikipédia dá \"King's Own Rifles\"; fica o King's Own Yorkshire Light Infantry da RSSSF",
    "1922/23": "a lista de campeões e o artigo da temporada na Wikipédia dão \"King's Own Rifiles\"; fica The King's "
               "Liverpool Regiment da RSSSF",
    "1931/32": "a lista de campeões da Wikipédia dá o South Wales Borderers; o artigo da temporada na Wikipédia e a RSSSF "
               "dão o Royal Navy, que fica",
    "1989/90": "a lista de campeões da Wikipédia dá o Eastern em 2º; a tabela da RSSSF e a da Wikipédia dão o Lai Sun (Po "
               "Chai Pills), 31 pontos, que fica",
    "1999/00": "a lista de campeões da Wikipédia dá o Sun Hei em 2º (o 2º do grupo do título); fica o Happy Valley, que "
               "perdeu a final, como na RSSSF",
}
TABELA_RSSSF: dict = {
    "1936/37": "a RSSSF dá ao Police 26 jogos com 2 vitórias, 5 empates e 18 derrotas (somam 25; os pontos, 9, fecham com "
               "eles); a Wikipédia dá 25 jogos; fica a linha da RSSSF",
    "1973/74": "a RSSSF dá ao Telephone 26 jogos com 4 vitórias, 7 empates e 17 derrotas (somam 28; os 15 pontos fecham com "
               "4 e 7); a Wikipédia dá 4-6-16; fica a linha da RSSSF",
    "1995/96": "a tabela da primeira fase da RSSSF dá 16 gols contra ao Golden (Sun Hei); a metade de cima da tabela de "
               "confrontos soma 14, e a tabela só fecha com 14 (com 16, os gols contra da fase somam 162 e os pró, 160)",
    "1996/97": "na primeira fase a tabela da RSSSF dá ao Instant-Dict 36 gols pró e ao Golden 30 contra; a tabela de "
               "confrontos dá 35 e 29 (um gol a menos num dos dois Instant-Dict x Golden, 4-0 e 2-1; não se sabe qual); na "
               "segunda fase a RSSSF dá ao Sing Tao 1 empate em 12 jogos (3-1-6, somam 10; os 12 pontos e a tabela de "
               "confrontos dão 3 empates); três datas da tabela de confrontos põem um clube em dois jogos no mesmo dia "
               "(Instant-Dict em 20/10/1996, South China e Rangers em 15/04/1997): ficam como estão",
    "1997/98": "a tabela da primeira fase da RSSSF dá ao Golden (Sun Hei) 3 vitórias, 2 empates e 8 derrotas em 14 jogos "
               "(somam 13; os 11 pontos fecham com 3 e 2); a tabela de confrontos dá 9 derrotas",
    "1998/99": "a tabela da primeira fase da RSSSF dá ao South China 6-4-4, 24-15, e ao Instant-Dict 4-4-6, 22-28; a tabela "
               "de confrontos dá 5-5-4, 23-17, e 4-5-5, 24-27: a diferença é o Instant-Dict x South China de 30/08/1998, "
               "2-2 na tabela de confrontos, que a tabela conta como vitória do South China por 3-0 (talvez um jogo dado, "
               "sem a marca); fica o 2-2",
    "2000/01": "na primeira fase a lista da RSSSF põe o mesmo mandante nos dois jogos do Instant-Dict com o Orient & Yee Hope "
               "Union e nos dois do South China com o Orient & Yee Hope Union; fica a lista (a Wikipédia não tem a "
               "matriz de resultados)",
    "2003/04": "a lista da RSSSF põe o Nancheng Real Estate como mandante nos dois jogos com o Sunray Cave (0-0 e 3-0); "
               "fica a lista",
    "2009/10": "a tabela e a caixa de jogo da Wikipédia dão Tai Chung (Resources Capital) 0-3 South China em 16/05/2010 "
               "(South China 13-3-2, 51-21; Tai Chung 4-6-8, 14-27); a RSSSF, o ogol e a matriz de resultados da "
               "Wikipédia dão 1-1, que fica (talvez um jogo dado depois; nenhuma fonte diz)",
    "2010/11": "jogos da matriz de resultados da Wikipédia: a tabela da RSSSF dá ao Tai Po 37-21 e ao Tuen Mun 16-30; a "
               "matriz dá 36-22 e 17-29 (um gol a mais para o Tuen Mun num dos dois Tai Po x Tuen Mun, sem mudar o "
               "resultado); fica a matriz",
}
# linhas da tabela da RSSSF sem as vitórias, os empates e as derrotas: temporada -> [(posição, nome, jogos, v, e, d, gols
# pró, gols contra, pontos, observação)]
LINHAS_EXTRA: dict = {
    "1925/26": [(7, "Royal Garrison Artillery", 14, None, None, None, 18, 34, 9,
                 "a RSSSF não dá as vitórias, os empates e as derrotas (\"RGA's W-D-L record listed as 3 4 7, which is "
                 "clearly incorrect and should read either 3 3 8 or 2 5 7\"; a Wikipédia copia o 3-4-7)")],
}

# Revisão do rebaixamento (30/12/2026): o importar.py só marcava quem tinha "Relegated" na linha da tabela; ficavam de
# fora o "Relegated: X" escrito depois da tabela, o último do grupo do rebaixamento (parte2.py) e as temporadas em que
# só a Wikipédia dá o rebaixado. Fica rebaixado só quem a página prova, conferido contra a 1ª divisão do ano seguinte
# (nenhum destes está nela). Os que caíram e foram readmitidos saem (NAO_REBAIXADO). Não entram: os que desistiram ou
# não pediram a licença ("withdrew", "resigned", "did not apply"; ex.: Frankwell e Mansion em 1995/96, Metro Gallery em
# 2015/16), a descida voluntária do Eastern à 3ª divisão em 2009 (só a Wikipédia; 9º de 13, a RSSSF não marca) e o
# Hong Kong 08 de 2006/07 ("originally relegated, retained by HKFA", e depois desistiu).
_R_DEPOIS = "rebaixado (RSSSF {arq}: \"Relegated: {txt}\", depois da tabela; Wikipédia: \"relegated = {wiki}\")"
_R_GRUPO = ("rebaixado: último do grupo do rebaixamento (RSSSF {arq}: \"Relegated\" na tabela do \"Relegation "
            "Playoff\"{mais}; Wikipédia: \"relegated = {wiki}\")")
_R_WIKI = ("rebaixado (Wikipédia, artigo da temporada: \"relegated = {wiki}\", status \"R\"; a RSSSF {arq} não marca; "
           "não está na 1ª divisão de {seg})")
REBAIXADO: dict = {
    "1995/96": {"Hong Kong FC": _R_DEPOIS.format(arq="hk96", txt="Hong Kong FC", wiki="HKFC")},
    "1996/97": {"Eastern (Hong Kong)": _R_DEPOIS.format(arq="hk97", txt="Eastern", wiki="Eastern")},
    "1997/98": {"Five-One-Seven": _R_GRUPO.format(arq="hk98", mais=", abaixo da linha", wiki="Five-One-Seven")},
    "2000/01": dict.fromkeys(["Po Chai Pills", "Kitchee"], _R_GRUPO.format(
        arq="hk01", mais="; e \"Relegated: Po Chai Pills, Kitchee\"", wiki="Po Chai Pills, Kitchee").replace(
        "último do grupo do rebaixamento", "um dos 2 últimos do grupo do rebaixamento")),
    "2002/03": dict.fromkeys(["Double Flower", "Hong Kong FC"], _R_WIKI.format(
        wiki="Double Flower, HKFC", arq="hk03", seg="2003/04")),
    "2006/07": {"Hong Kong FC": _R_WIKI.format(wiki="HKFC", arq="hk07", seg="2007/08")},
    "2013/14": dict.fromkeys(["Southern District", "Sun Hei", "Citizen (Hong Kong)"],
                             "rebaixado: não entrou na Premier League nova (RSSSF hk2014: \"NB: Southern, Sun Hei and "
                             "Citizen all relegated to the second level 2014/15\"; Wikipédia: status \"R\")"),
}
NAO_REBAIXADO: dict = {
    "1990/91": {"Sing Tao": "a RSSSF (hk91) marca \"Relegated\", mas o Sing Tao ficou na 1ª divisão de 1991/92 (4º; o Lai Sun "
                            "desistiu: \"NB: Lai Sun withdrew for 1991/92\"); a Wikipédia dá status \"N\" (não rebaixado)"},
}
