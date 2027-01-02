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
               "(South China 13-3-2, 51-21; Tai Chung 4-6-8, 14-27); o transfermarkt também dá 0-3 (20ª rodada); a RSSSF, "
               "o ogol, a matriz de resultados da Wikipédia e o Soccerway (int.soccerway.com, premier-league-2009-2010) "
               "dão 1-1, que fica (a tabela da RSSSF fecha com ele; talvez um jogo dado depois; nenhuma fonte diz)",
    "2010/11": "jogos da matriz de resultados da Wikipédia, com a data e a rodada do transfermarkt (HKG1-004); o Tuen Mun x "
               "Tai Po de 25/09/2010 é 0-3 pelo transfermarkt (a matriz dá 1-2), e com ele os jogos fecham a tabela da "
               "RSSSF (Tai Po 37-21, Tuen Mun 16-30; HKG1-003); o Tai Po x Hong Kong FC é 0-0 no transfermarkt, mas o "
               "1-1 da matriz fecha a tabela da RSSSF e fica",
}
# o placar de um jogo da matriz de resultados da Wikipédia (sem data) corrigido por outra fonte: (temporada, mandante,
# visitante) -> (gm, gv, nota)
WIKI_CORRIGE: dict = {
    ("2010/11", "Tuen Mun", "Tai Po"): (0, 3, "placar do transfermarkt (0-3, 25/09/2010, 4ª rodada); a matriz da Wikipédia "
                                              "dá 1-2; com o 0-3 os jogos fecham a tabela da RSSSF (Tai Po 37-21, Tuen "
                                              "Mun 16-30)"),
}
# a data (e a rodada) do transfermarkt nos jogos sem data (HKG1-004, recado da revisão de 02/01/2027): temporada ->
# (saison_id do transfermarkt, {nome no transfermarkt: clube}); casa pelo par (um jogo por par e mando na temporada)
TM_DATAS: dict = {
    "2010/11": (2010, {"Biu Chun Rangers": "Fourway Rangers"}),
}
# D-75 (HKG1-002, recado da revisão de 02/01/2027): o artilheiro só com duas fontes que batem no nome e nos gols. A soma
# dos gols com autor (as caixas de jogo da Wikipédia en) só entra com a 2ª fonte: temporada -> texto
_ZH_JIA = "a lista 歷屆神射手 da Wikipédia zh (artigo 香港甲組足球聯賽)"
_ZH_PREM = "o 射手榜 da Wikipédia zh (artigo da temporada, com a referência do hkfa.com)"
ARTILHEIRO_CONFERE: dict = {
    "2007/08": f"confere com {_ZH_JIA}: 迪天奴 (Detinho), 南華, 19",
    "2009/10": f"confere com {_ZH_JIA}: 卡爾 (Cahê), 晨曦, 14",
    "2012/13": f"confere com {_ZH_JIA}: 麥基 (McKee), 太陽飛馬, 16",
    "2015/16": f"confere com {_ZH_PREM}: 基奧雲尼 (Giovane) e Adrović, 10",
    "2017/18": f"confere com {_ZH_PREM}: 盧卡斯 (Lucas), 傑志, 15",
    "2019/20": f"confere com {_ZH_PREM}: Déblé e Sartori, 6",
    "2020/21": f"confere com {_ZH_PREM}: Damjanović, 傑志, 17",
    "2021/22": f"confere com {_ZH_PREM}: Pereira e Bazán, 7",
}
# o artilheiro pelas listas, quando a soma não tem o artilheiro todo (as Wikipédias en e zh batem nestas temporadas e
# divergem em outras, como 2011/12, Sandro 11 na en e 12 na zh: duas fontes, D-312): temporada -> [(jogador, clube, gols,
# fonte)]; a lista troca a da soma. 2011/12 fica sem artilheiro (en 11, zh 12)
_EN_ZH = "a tabela \"Top scorers\" da Wikipédia en (artigo da temporada, com a referência do hkfa.com) e {zh} (D-312)"
ARTILHEIRO: dict = {
    "2006/07": [("Tales Schutz", "South China", 17, _EN_ZH.format(zh=_ZH_JIA) + ": Tales Schütz / T·史高斯, 17")],
    "2008/09": [("Giovane", "Sun Hei", 18, "soma dos gols com autor (502 de 516); confere com " + _ZH_JIA +
                 " (基奧雲尼, 18) e com a tabela \"Top scorers\" da Wikipédia en"),
                ("Detinho", "South China", 18, _EN_ZH.format(zh=_ZH_JIA) + ": Detinho / 迪天奴, 18; a soma dos gols com "
                                                                             "autor dá 17 (502 de 516)")],
    "2010/11": [("Jordi Tarrés", "Kitchee", 12, _EN_ZH.format(zh=_ZH_JIA) + ": Jordi Tarrés / 佐迪, 12"),
                ("Makhosonke Bhengu", "Fourway Rangers", 12, _EN_ZH.format(zh=_ZH_JIA) + ": Makhosonke Bhengu / 馬高遜, "
                                                                                          "12")],
    "2014/15": [("Giovane", "Eastern (Hong Kong)", 17, "a Wikipédia en (\"top_goalscorer = Giovane (17 goals)\") e " + _ZH_PREM
                 + " (基奧雲尼, 17), D-312; a soma dos gols com autor dá 15 (228 de 240)")],
    "2018/19": [("Bleda", "Eastern (Hong Kong)", 12, "soma dos gols com autor (325 de 330); confere com " + _ZH_PREM +
                 " (洛迪古斯, 12) e com a Wikipédia en"),
                ("Lucas Silva", "Kitchee", 12, _EN_ZH.format(zh=_ZH_PREM) + ": Lucas Silva / 盧卡斯, 12; a soma dos gols com "
                                                                            "autor dá 11 (325 de 330)")],
    "2022/23": [("Damjanović", "Kitchee", 17, "soma dos gols com autor (286 de 286); confere com " + _ZH_PREM +
                 " (丹恩奴域, 17) e com a Wikipédia en"),
                ("Everton", "Lee Man", 17, "soma dos gols com autor (286 de 286, com a grafia \"*Everton\" junta); "
                                           "confere com " + _ZH_PREM + " (艾華頓, 17) e com a Wikipédia en (Everton Camargo)"),
                ("Mingazov", "Kitchee", 17, "soma dos gols com autor (286 de 286, com a grafia \"Mingazow\" junta; RC5-667); "
                                            "confere com " + _ZH_PREM + " (明加索夫, 17) e com a tabela \"Top scorers\" da "
                                            "Wikipédia en (Ruslan Mingazov, 17)")],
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
# recado da revisão de 02/01/2027 (HKG1-006, D-319): quem caiu no campo e ficou na 1ª divisão pela vaga de outro clube fica
# com a marca e a nota; só o salvo pela ampliação da liga fica sem a marca, com a nota (HKG1-007)
REBAIXADO["1982/83"] = {"South China": "rebaixado: caiu no campo (o último); ficou na 1ª divisão de 1983/84 porque o Police "
                                       "recusou o acesso (RSSSF hk83: \"NB: South China not relegated after Police refused "
                                       "promotion\"); a marca fica (D-319)"}
REBAIXADO["1990/91"] = {"Sing Tao": "rebaixado: caiu no campo (RSSSF hk91: \"Relegated\"); ficou na 1ª divisão de 1991/92 (4º) "
                                    "pela desistência do Lai Sun (\"NB: Lai Sun withdrew for 1991/92\"; a Wikipédia dá status "
                                    "\"N\"); a marca fica (D-319)"}
NAO_REBAIXADO: dict = {
    "2005/06": {"South China": "seria rebaixado (o último dos que contam; o Hong Kong 08 era isento); ficou pela ampliação "
                               "da liga (RSSSF hk06: \"South China were originally relegated (Hong Kong 08 being exempt from "
                               "relegation) but reprieved due to the extension\")"},
    "2012/13": {"Metro Gallery": "seria rebaixado (abaixo da linha de corte); ficou pela ampliação da liga (RSSSF hk2013: "
                                 "\"NB: Yokohama FC not relegated as top level extended to 12 clubs\"; o Yokohama FC é o "
                                 "Metro Gallery)"},
}

# RC5-667 (recado 3 da revisão de 02/01/2027; D-313, regra comum d): as grafias a uma letra do mesmo jogador no mesmo
# clube e temporada (erros de digitação das caixas de jogo da Wikipédia), aplicadas depois da junção automática
# (importar.grafias, que vem depois de tirar o "*" do começo do nome). Fica a grafia mais usada; no empate, a sem erro de
# digitação. Exceção: no Hong Kong 08 de 2006/07 fica "Au Yeung Yiu Chung" (1 gol), e não "Au Yeung Yiu Chungg" (2), a
# letra dobrada (o romanizado cantonês não termina em "ngg"). (temporada, clube, grafia) -> grafia que fica
GRAFIA_UMA_LETRA: dict = {
    ("2006/07", "Citizen (Hong Kong)", "Ju Yingxhi"): "Ju Yingzhi",
    ("2006/07", "Hong Kong 08", "Au Yeung Yiu Chungg"): "Au Yeung Yiu Chung",
    ("2006/07", "Kitchee", "Wilfed Ndzedzeni Bamnjo"): "Wilfred Ndzedzeni Bamnjo",
    ("2012/13", "Citizen (Hong Kong)", "Featus"): "Festus",
    ("2013/14", "Citizen (Hong Kong)", "Makamura"): "Nakamura",
    ("2013/14", "Kitchee", "Beloncoso"): "Belencoso",
    ("2013/14", "South China", "Weijl"): "Weiji",
    ("2018/19", "Tai Po", "Satori"): "Sartori",
    ("2022/23", "Kitchee", "Mingazow"): "Mingazov",   # (com ele a soma dá 17, o artilheiro das Wikipédias en e zh)
}
