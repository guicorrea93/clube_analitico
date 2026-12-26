"""Correções e explicações da coleta do campeonato nacional de Burkina Faso, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1963/64, ida da final: "USFRAN  (Bobo-Dioulasso)   2-0  Etoile Filante (Ouagadougou)": os dois espaços antes da
    # cidade faziam o leitor tomar "(Bobo-Dioulasso)" pelo mandante
    ("burkf64", 17): ("USFRAN  (Bobo-Dioulasso)", "USFRAN (Bobo-Dioulasso)",
                      "os dois espaços entre o nome e a cidade faziam a cidade virar o nome do mandante"),
    # 2004/05, tabela final (no topo e no fim da página): "10.Association Sportive SONABEL26 10  2 14 22-45 32", sem o
    # espaço antes dos jogos: a linha não era lida e a tabela se partia em duas
    **{("burkf05", n): ("SONABEL26", "SONABEL 26", "faltava o espaço entre o nome e os jogos na linha da tabela")
       for n in (27, 336)},
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2005/06, rodada 26: "ASFA/Y  abd EFO  [1-0 awarded; EFO players abd 0-0 at 90+3']": os jogadores do Etoile Filante
    # abandonaram o campo e o jogo foi dado ao ASFA-Yennenga por 1-0 (a tabela conta o 1-0 nas duas linhas)
    ("2005/06", "burkf06:289"): {"oficial": (1, 0), "motivo": "jogo abandonado pelos jogadores do Etoile Filante no 0-0, "
                                                              "aos 90+3', e dado ao ASFA-Yennenga por 1-0 (a tabela conta "
                                                              "o 1-0 nas linhas dos dois)"},
    # 2009/10, rodada 25: "US Comoé  2-0 Etoile Filante [apparently awarded; reported 0-2]": o leitor comum tomava o "0-2"
    # do campo pelo placar dado; a tabela conta o 2-0 para o US Comoé nas linhas dos dois
    ("2009/10", "burkf2010:299"): {"oficial": (2, 0), "motivo": "jogo dado ao US Comoé por 2-0 (\"apparently awarded; "
                                                                "reported 0-2\": o 0-2 é o do campo); a tabela conta o 2-0 "
                                                                "nas linhas dos dois"},
    # 2016/17, rodada 27: "RC Bobo  awd Santos  [awarded as win to Santos but original score of 1-0 apparently stood]": a
    # vitória foi dada ao Santos e os gols do campo (1-0) ficaram; a tabela conta assim (o Santos com a vitória e um gol
    # contra, o RC Bobo com a derrota e um gol pró)
    ("2016/17", "burkf2017:349"): {"esp": "wo_v", "gm": 1, "gv": 0,
                                   "motivo": "vitória dada ao Santos FC com o placar do campo (1-0 para o RC "
                                             "Bobo-Dioulasso) mantido (\"awarded as win to Santos but original score of "
                                             "1-0 apparently stood\"); a tabela conta assim"},
    # 2025/26, rodada 10: "[Nov 23]" / "USFA  2-0 Sonabel": o ogol e o gioscore dão o jogo em 24/11/2025; pesquisa de
    # fontes de 25/12/2026 (confiança média-alta)
    ("2025/26", "burkf2026:179"): {"data": "2025-11-24",
                                   "motivo": "data de 23/11/2025 (a do \"[Nov 23]\" da página) trocada por 24/11/2025, "
                                             "a do ogol e a do gioscore (pesquisa de fontes de 25/12/2026)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
# as tabelas por cidade (2007 a 2008/09): o mesmo campeonato, só com os clubes de Ouagadougou (ou os outros), para a cota
# de rebaixamento por cidade; a classificação é a tabela geral
_CIDADE = ("tabela só com os clubes de {c}, tirada da tabela geral, para a cota de rebaixamento por cidade (\"the "
           "worst club from Ouagadougou is also relegated\"): fica a tabela geral")
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2000", "burkf00:168"): "tabela depois da 19ª rodada (de 22): não é a final",
    ("2000", "burkf00:207"): "linha da tabela final incompleta (a classificação é a tabela final da página, lida inteira)",
    ("2000", "burkf00:209"): "linha da tabela final incompleta (a classificação é a tabela final da página, lida inteira)",
    ("2007", "burkf07:357"): _CIDADE.format(c="Ouagadougou") + "; a linha do 5º vem com vírgula (\"5,AS de la SONABEL\")",
    ("2007", "burkf07:362"): _CIDADE.format(c="Ouagadougou"),
    ("2007", "burkf07:373"): _CIDADE.format(c="fora de Ouagadougou (\"Rest-Table\")"),
    ("2007/08", "burkf08:72"): _CIDADE.format(c="Ouagadougou"),
    ("2007/08", "burkf08:397"): _CIDADE.format(c="Ouagadougou") + " (repetida no fim da página)",
    ("2008/09", "burkf09:78"): _CIDADE.format(c="Ouagadougou") + ("; nela o Rail Club du Kadiogo tem 11-12-3, 21-13 e 45 "
                                                                   "pontos, e na geral 10-13-3, 20-13 e 43, como os jogos"),
    ("2008/09", "burkf09:414"): _CIDADE.format(c="Ouagadougou") + " (repetida no fim da página)",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
_PLAYOFF = "O play-off {q} fica de fora (com clubes da 2ª divisão, como o acesso)."
# pesquisa de fontes de 25/12/2026 (as "pendências de fonte"): o que ela não achou fica registrado na edição
_SEM_FONTE = "Pesquisa de fontes de 25/12/2026: {q}; fica como está."
EXPLICACOES: dict[str, list[str]] = {
    "1988/89": ["O \"ASRAN (Ouagadougou)\" é o Rail Club du Kadiogo (\"Founded in 1967 as ASFRAN. In 1989 was renamed to RC "
                "Kadiogo\", páginas de 2007/08 e 2008/09); a página diz que o ASRAN e o USFRAN não entraram em 1989/90 e "
                "dá o Rail Club Kadiogo como promovido: a revisão deve conferir a identidade."],
    "1989/90": ["O \"BPS Bouloumpoukou\" é o Bouloumpoukou FC (\"BPS later known as BPFC\"). A tabela não fecha nos gols "
                "(\"NB: total goal difference -7\", da própria página)."],
    "1990/91": ["O \"AS Forces Armees Ouagadougou (ASFA)\", 10º e rebaixado, é o US Forces Armées (o ASFA-Yennenga é o 5º). "
                "A tabela não fecha nos gols por 1 (\"NB: total GD -1\", da própria página)."],
    "1997/98": ["O campeão é o USFA (o \"Top Final Table\": 1. USFA, 2. Etoile Filante); a lista e a Wikipédia en dizem "
                "USFAN, o mesmo clube (\"USFA [includes ASFAN and USFAN]\"). Na poule B, o \"Bongo Sports "
                "(Bobo-Dioulasso)\" da tabela (\"Bongo\" nos jogos) é o Bobo Sport e o \"JC Boulkiende (Koudougou)\" é o "
                "\"JCB\" dos jogos; na poule A, \"UFSA\" é o USFA (ver clubes_bfa.py). Dois jogos do torneio final "
                "empatados foram decididos nos pênaltis (\"ASFB won on pen\", \"USFA 6-5 on pen\"): ficam como empate.",
                "O vice (Etoile Filante) é deduzido pela vaga na Copa da CAF: a versão de 2003 da página dizia "
                "\"Apparently USFA won the title and Etoile Filante qualified for the CAF Cup (so finished second)\", e a "
                "página da Copa da CAF de 1999 da RSSSF (afcup99) tem o Etoile Filante; não há tabela final completa que "
                "o confirme.",
                "Para a revisão: o \"JC Boulkiende (Koudougou)\" da poule B (\"JCB\" nos jogos) pode ser o Jeunesse Club "
                "de Bobo-Dioulasso, o \"JCB\" dos outros anos; nenhuma fonte achada na pesquisa de 25/12/2026 decide "
                "(fica o JC Boulkiende, como a tabela da página).",
                _SEM_FONTE.format(q="nenhuma fonte com os jogos que faltam (só a 9ª rodada das poules e quatro "
                                    "rodadas do torneio final)")],
    "1998/99": ["O \"USC Ouagadougou\" da tabela (\"USCO\" nos jogos) é o US Comoé: os 12 de 2000 são os de 1998/99 sem o "
                "Boulgou (rebaixado) e com o US Ouagadougou (promovido), e a tabela de 2000 dá \"US de la Comoé (Banfora) "
                "[USCO]\". " + _PLAYOFF.format(q="de rebaixamento do Jeunesse Club com o Olympic de Pô (\"JCB bt Pô\"; o "
                                                 "JCB ficou)"),
                _SEM_FONTE.format(q="a página não fecha (jogos sem resultado ou só com o vencedor) e nenhuma fonte "
                                    "traz os jogos que faltam; a classificação continua a tabela final da página")],
    "2000": ["A Wikipédia fr chama o campeão de USFAN (o mesmo USFA). " +
             _PLAYOFF.format(q="de acesso do US Comoé (11º) com o Olympic de Pô (\"Olympic won 2nd leg and promotion\")") +
             " O US Comoé e o Jeunesse Club (12º) caíram (nenhum dos dois está na 2001).",
             _SEM_FONTE.format(q="a página não fecha (jogos sem resultado ou só com o vencedor, tabela final "
                                 "incompleta) e nenhuma fonte traz os jogos que faltam; a classificação continua a "
                                 "tabela final da página")],
    "2001": [_PLAYOFF.format(q="de rebaixamento do ASEC Koudougou (11º; o ASECK ficou: está na 2002)")],
    "2002": [_PLAYOFF.format(q="de acesso do US Comoé (11º) com o AS Sonabel (\"USCO remained in 1st division\")")],
    "2002/03": [_PLAYOFF.format(q="de acesso do US Comoé (11º) com o Olympic Nahouri (o acesso do Olympic foi anulado "
                                  "num protesto do USCO, que ficou)")],
    "2003/04": [_PLAYOFF.format(q="de acesso do US Comoé (11º) com o ASEC Koudougou (três jogos; o USCO ficou)"),
                "Artilheiros (decisão do Guilherme, 26/12/2026): os dois da RSSSF (burkf04 e burkftops: \"Hyacinthe "
                "Hermann P. Ouédraogo (USO) and Mamadou Kanté (ASFA-Y) 13 goals\"). A 2ª fonte (national-football-"
                "teams) confirma o Ouédraogo, do US Ouagadougou, e os 13 gols; o Kanté, com 13, está também na caixa do "
                "artigo fr da temporada, que dá o Jonathan Pitroipa no lugar do Ouédraogo."],
    "2004/05": ["Divergência que fica: a linha do ASEC Koudougou na tabela tem 41 gols contra e a soma dos jogos dá 39; "
                "todas as outras linhas fecham com os jogos, e a tabela não fecha nos gols (406 pró, 408 contra): erro "
                "na linha da tabela da RSSSF (a Wikipédia fr a copia). " +
                _PLAYOFF.format(q="da cota de Bobo-Dioulasso (Jeunesse Club x AS Maya, três jogos; o JCB ficou)"),
                _SEM_FONTE.format(q="nenhuma fonte dos jogos além da RSSSF para achar o jogo dos 2 gols contra do "
                                    "ASEC Koudougou")],
    "2005/06": ["O USFRAN (13º) foi ao play-off da cota de Bobo-Dioulasso, que não está na página, e jogou a 2ª divisão em "
                "2007 (\"USFRAN won the second level promotion playoff\"): rebaixado."],
    "2007": ["A página diz que outras fontes dão 32 pontos ao Santos e 23 ao US Comoé; a tabela da página (33 e 22) fecha "
             "com os jogos: fica ela. O Santos, 8º dos clubes de Ouagadougou, caiu direto pela cota da cidade; o ASEC "
             "Koudougou, último, também. " + _PLAYOFF.format(q="da cota de Bobo-Dioulasso (Bobo Sport x USFRAN; o Bobo "
                                                               "Sport ficou)")],
    "2007/08": ["As linhas do US Forces Armées (9-9-8, 35 pontos) e do Rail Club du Kadiogo (7-10-9, 32) não fecham com os "
                "próprios pontos; os jogos dão 9-8-9 e 7-11-8, que fecham com os 35 e os 32: erro nas colunas da tabela "
                "(a classificação usa os números dos jogos). O AS Sonabel, pior dos clubes de Ouagadougou, caiu pela cota "
                "da cidade. " + _PLAYOFF.format(q="da cota de Bobo-Dioulasso (Jeunesse Club x Bobo Sport; o Bobo Sport "
                                                  "ficou)"),
                _SEM_FONTE.format(q="nenhuma outra tabela da temporada para conferir as colunas do US Forces Armées e "
                                    "do Rail Club du Kadiogo")],
    "2008/09": ["O US Ouagadougou, pior dos clubes de Ouagadougou, caiu pela cota da cidade, e o Commune FC perdeu o "
                "play-off de Ouagadougou (\"AS Sonabel promoted, CF Ouagadougou relegated\"). " +
                _PLAYOFF.format(q="de Ouagadougou (Commune FC x AS Sonabel)")],
    "2009/10": ["US Comoé x Etoile Filante (15/5/2010) foi dado ao US Comoé por 2-0 (o 0-2 foi o do campo): ver "
                "CORRIGE. O Rail Club du Kadiogo, pior dos clubes de Ouagadougou (5º), perdeu o "
                "play-off da cidade (\"USO promoted, RCK relegated\"), que fica de fora."],
    "2011/12": ["A decisão do Guilherme (opção A) supunha os grupos regionais só com a tabela; a página traz também a tabela "
                "de confrontos de cada grupo, e os 180 jogos entram (sem datas nem rodadas; as tabelas dos dois grupos "
                "fecham com eles). A tabela de confrontos da Super Division repete os jogos das rodadas, que valem."],
    "2016/17": ["RC Bobo-Dioulasso x Santos FC (19/5/2017): vitória dada ao Santos, com os gols do campo (1-0 para o RC "
                "Bobo) mantidos, como a tabela conta: ver CORRIGE. O ogol dá outro placar em dois jogos (Rahimo x "
                "ASFA-Yennenga e Majestic x US Forces Armées, o resultado oposto); a tabela da RSSSF fecha com os da "
                "RSSSF: fica a RSSSF.",
                _INV.format(n="1 jogo", q=" (AJEB x Majestic SC)")],
    "2014/15": [_INV.format(n="2 jogos", q=" (Majestic SC x Rail Club du Kadiogo e Etoile Filante x US Ouagadougou, que "
                                         "o ogol chama de \"Ouagadougou\")"),
                "O ogol dá a AS Sonabel x KOZAF (1-0) a data 28/12/2015, um ano depois da da RSSSF (28/12/2014): o jogo "
                "fica sem par no ogol."],
    "2015/16": [_INV.format(n="2 jogos", q=" (os dois turnos de US Forces Armées x Majestic SC)"),
                "O ogol dá como adiados (\"ADI\", 14/5/2016) três jogos que a RSSSF tem, com placar, em 25/5/2016 "
                "(Bouloumpoukou x RC Bobo-Dioulasso, Majestic x AS Sonabel e US Comoé x Rail Club du Kadiogo): fica a "
                "RSSSF."],
    "2018/19": ["O ogol dá outra data, de 11 dias a dois meses antes, a seis jogos do Salitas FC (as datas marcadas de "
                "jogos adiados): fica a data da RSSSF."],
    "2021/22": [_INV.format(n="13 jogos", q=" (quase todos do turno, de outubro de 2021 a janeiro de 2022)"),
                "O ogol tem outro placar em seis jogos da última rodada (21/5/2022); a tabela da RSSSF fecha com os "
                "placares da RSSSF: fica a RSSSF."],
    "2022/23": [_INV.format(n="3 jogos", q=" (da última rodada)"),
                "Em cinco jogos da última rodada (31/3 a 2/4/2023) o ogol troca os dois clubes e deixa o placar na "
                "mesma ordem (o resultado fica o oposto); a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF."],
    "2023/24": ["O ogol dá outra data, cerca de um mês antes, a onze jogos (as datas marcadas de jogos adiados) e 0-0 a "
                "dois jogos de fevereiro de 2024 que a RSSSF tem com outro placar; a tabela da RSSSF fecha com os jogos "
                "da RSSSF: fica a RSSSF."],
    "2024/25": ["O ogol tem outro placar em sete jogos (seis deles 0-0 em novembro de 2024, provavelmente sem o resultado); "
                "a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF."],
    "2020/21": ["O jogo ASF Bobo-Dioulasso x Salitas FC foi dado como derrota por 0-3 para os dois (\"neither club "
                "showed\"): a tabela conta um jogo, uma derrota e 3 gols contra para cada um (\"NB: two more losses than "
                "wins and overall goal difference -6\")."],
    "2025/26": ["O Etoile Filante (14º) perdeu o play-off de rebaixamento para o US Comoé, da 2ª divisão, e caiu; o AS "
                "Sonabel (13º) ganhou o dele. " + _PLAYOFF.format(q="(Etoile Filante x US Comoé e AS Sonabel x KOZAF)"),
                "O ogol desta temporada não serve de 2ª fonte para boa parte do returno: só 189 dos 240 jogos casam; o "
                "ogol troca o mando em 6 jogos, troca os dois clubes deixando o placar na mesma ordem em 16 (o "
                "resultado fica o oposto) e tem outros jogos ou outros placares nos demais; a tabela da RSSSF fecha com "
                "os jogos da RSSSF: fica a RSSSF. O ogol de 2025/26 não é confiável.",
                "2ª fonte desta temporada: o gioscore (gioscore.com, Burkina Faso Premier League, season=26540; "
                "pesquisa de fontes de 25/12/2026), conferido à mão: a tabela final é idêntica à da RSSSF nas 16 "
                "linhas e 232 dos 235 jogos são iguais. Das diferenças, US Forces Armées x AS Sonabel (rodada 10) "
                "passa a 24/11/2025, a data do ogol e do gioscore (ver CORRIGE); ASFA-Yennenga x ASF Bobo-Dioulasso "
                "fica em 25/10 (RSSSF e ogol; o gioscore dá 24/10)."],
}
