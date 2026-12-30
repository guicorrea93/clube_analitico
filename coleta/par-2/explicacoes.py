"""Correções e explicações da coleta da 2ª divisão paraguaia (par-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # 2012: a página da Wikipédia traz o jogo da rodada 26 sem placar ("-"); as duas tabelas (Wikipédia e RSSSF) contam uma
    # vitória do 3 de Febrero sem gols para nenhum lado: W.O.
    "2012": [{"mandante": "3 de Febrero", "visitante": "Sportivo Iteño", "gm": None, "gv": None, "esp": "wo_m",
              "fonte_id": "wikipedia:es_2012:2093", "data": "2012-09-16", "rodada": 26,
              "obs": "sem placar na Wikipédia (data e rodada do Soccerway, que dá 3-0: PAR2-011); as tabelas da Wikipédia e da RSSSF contam "
                                                       "vitória do 3 de Febrero sem gols (W.O.)"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("para01", 602): ("  [reported 1-0 but win 3 de Febrero]", "",
                      "resultado sem placar (\"lt\": o 3 de Febrero ganhou) com uma nota que o leitor tomava por nomes de "
                      "clubes; sem a nota, a linha fica fora como as outras \"lt\"/\"drw\" da página"),
    ("para02", 1013): ("First Leg", "First Leg [Nov 16]",
                       "a ida da promoção não tem data na página (herdava a da final, 8/11, dia em que o Presidente Hayes também "
                       "jogou); 16/11 pela Wikipédia em espanhol, que dá o mando ao contrário nos dois jogos (fica o da RSSSF)"),
    # PAR2-021: "11.3 Corrales" (o R.I. 3 Corrales) era lido como posição "11.3" e a linha ficava fora da tabela
    ("para2018", 1022): ("11.3 Corrales", "11.R.I. 3 Corrales", "nome do R.I. 3 Corrales sem o \"R.I.\": a linha não era lida"),
    ("para2019", 1059): ("13.3 Corrales", "13.R.I. 3 Corrales", "nome do R.I. 3 Corrales sem o \"R.I.\": a linha não era lida"),
}
_SW = "Soccerway (feed da página de resultados): "
_C11 = ("2011: o Deportivo Caaguazú perdeu os pontos de quatro jogos (um jogador irregular; \"ganó uno y empató tres\", nota da "
        "tabela da Wikipédia em espanhol); os jogos são os das rodadas 12 a 16 em que ele pontuou, a única sequência que fecha com "
        "as notas e com os gols da tabela (que zera os gols do Caaguazú nesses jogos)")
CORRIGE: dict[tuple[str, str], dict] = {
    ("2011", "wiki-es_2011-anexo:622"): {"esp": "wo_m", "motivo": _C11 + "; Sport Colombia 1-1 Deportivo Caaguazú (rodada 12)"},
    ("2011", "wiki-es_2011-anexo:683"): {"esp": "wo_v", "motivo": _C11 + "; Deportivo Caaguazú 1-1 Sportivo Carapeguá (rodada 13)"},
    ("2011", "wiki-es_2011-anexo:2083"): {"esp": "wo_m", "motivo": _C11 + "; River Plate 1-2 Deportivo Caaguazú (rodada 15)"},
    ("2011", "wiki-es_2011-anexo:2137"): {"esp": "wo_v", "motivo": _C11 + "; Deportivo Caaguazú 1-1 Cerro Porteño PF (rodada 16)"},
    # 2013 e 2014: a página da Wikipédia repete um confronto e deixa outro de fora (adversário trocado numa linha); o adversário
    # certo é o do confronto que falta, e só ele fecha vitórias, derrotas e gols das duas tabelas (Wikipédia e RSSSF)
    ("2013", "wiki-es_2013:1027"): {"v": "Resistencia", "motivo": "a página dá Sport Colombia (o Martín Ledesma x Sport Colombia já "
                                    "está na rodada 9 e falta o Martín Ledesma x Resistencia); 3-1 contra o Resistencia fecha as tabelas"},
    ("2013", "wiki-es_2013:2052"): {"v": "Sportivo Trinidense", "motivo": "a página dá Fernando de la Mora (o 3 de Febrero x Fernando "
                                    "de la Mora já está na rodada 25 e falta o 3 de Febrero x Sportivo Trinidense); 3-1 contra o "
                                    "Trinidense fecha as tabelas"},
    ("2014", "wiki-es_2014:1128"): {"v": "Sportivo Carapeguá", "motivo": "a página dá Sport Colombia (o Deportivo Santaní x Sport "
                                    "Colombia já está na rodada 13 e falta o Deportivo Santaní x Sportivo Carapeguá); 1-0 contra o "
                                    "Carapeguá fecha a tabela"},
    ("2014", "wiki-es_2014:1138"): {"v": "River Plate de Asunción", "motivo": "a página dá Deportivo Caaguazú (o Caacupé x Caaguazú já "
                                    "está na rodada 12 e faltam o Caacupé x River Plate e o Caacupé x Cerro Porteño PF); 2-0 contra o "
                                    "River Plate fecha a tabela"},
    ("2014", "wiki-es_2014:1424"): {"v": "Cerro Porteño PF", "motivo": "a página dá General Caballero (o Caacupé x General Caballero "
                                    "já está na rodada 18 e falta o Caacupé x Cerro Porteño PF); 3-1 contra o Cerro Porteño PF fecha a tabela"},
    # protestos e W.O. das notas da tabela da Wikipédia em espanhol (rodada e clubes dados pela nota)
    ("2015", "wiki-es_2015:1481"): {"esp": "wo_m", "motivo": "o 3 de Febrero ganhou um protesto contra o Fernando de la Mora "
                                    "(rodada 19): os três pontos são dele (nota da tabela da Wikipédia)"},
    ("2015", "wiki-es_2015:1529"): {"esp": "wo_v", "motivo": "o Sportivo Iteño ganhou um protesto contra o Fernando de la Mora "
                                    "(rodada 20): os três pontos são dele (nota da tabela da Wikipédia)"},
    ("2016", "wiki-es_2016:2070"): {"esp": "wo_m", "motivo": "o Caacupé ganhou um protesto contra o Sport Colombia (rodada 29): "
                                    "vitória do Caacupé (nota da tabela da Wikipédia: +2 para ele, -1 para o Sport Colombia)"},
    ("2018", "wiki-es_2018:706"): {"esp": "awd", "obs": "W.O.: 3-0 dado ao Resistencia",
                                   "motivo": "W.O. do General Caballero ZC (rodada 5); o 3-0 é o placar dado (nota da tabela da Wikipédia)"},
    ("2018", "wiki-es_2018:840"): {"esp": "wo_v", "motivo": "o Deportivo Caaguazú ganhou um protesto contra o Fulgencio Yegros "
                                   "(rodada 8): três pontos para o Caaguazú e os 2 gols do Yegros fora da tabela (nota da Wikipédia)"},
    ("2019", "wiki-es_2019:1298"): {"esp": "awd", "obs": "protesto ganho pelo Ovetense: 3-0 dado (o placar de campo não está na página)",
                                    "motivo": "o Ovetense ganhou um protesto contra o Atyrá (rodada 16; +2 para ele e -1 para o "
                                              "Atyrá: em campo foi empate); a página dá o 3-0 dado (nota da tabela da Wikipédia)"},
    ("2019", "wiki-es_2019:1311"): {"esp": "awd", "obs": "protesto ganho pelo Resistencia: 3-0 dado (o placar de campo não está na página)",
                                    "motivo": "o Resistencia ganhou um protesto contra o R.I. 3 Corrales (rodada 16); a página dá o "
                                              "3-0 dado (nota da tabela da Wikipédia)"},
    # Soccerway (3ª fonte, feed da página de resultados; coleta/par-2/soccerway.py): placares que fecham a tabela publicada
    # que hoje não bate (PAR2-008, PAR2-010) e o jogo do protesto de 2011 (PAR2-009)
    ("2015", "wiki-es_2015:2074"): {"gm": 2, "gv": 0, "motivo": _SW + "2-0 (a página da Wikipédia dá 0-4); o 2-0 fecha as linhas "
                                    "do Fernando de la Mora e do Sport Colombia na tabela da Wikipédia (PAR2-008)"},
    ("2011", "wiki-es_2011-anexo:2595"): {"gm": 1, "gv": 0, "motivo": _SW + "1-0 (a Wikipédia dá 0-1); fecha as linhas do "
                                          "Colegiales (7-12-7 23-28) e do Fernando de la Mora (7-10-9 28-29) na tabela da RSSSF (PAR2-010)"},
    ("2012", "wiki-es_2012:1544"): {"gm": 0, "gv": 0, "motivo": _SW + "0-0 (a Wikipédia dá 1-1); fecha as linhas do General Díaz "
                                    "(48-23) e do Paranaense (31-39) na tabela da Wikipédia (PAR2-010)"},
    ("2014", "wiki-es_2014:1331"): {"gm": 1, "gv": 2, "motivo": _SW + "1-2 (a Wikipédia dá 2-3); fecha as linhas do San Lorenzo "
                                    "(40-20) e do Trinidense (39-34) na tabela da Wikipédia (PAR2-010)"},
    ("2023", "wiki-es_2023:2228"): {"gm": 2, "gv": 1, "motivo": _SW + "2-1 (a Wikipédia dá 1-0); fecha as linhas do Sol de América "
                                    "(46-25) e do Atyrá (32-58) na tabela da Wikipédia (PAR2-010)"},
    ("2011", "wiki-es_2011-anexo:2299"): {"esp": "wo_v", "motivo": "o Deportivo Capiatá ganhou o protesto do jogo da rodada 19 "
                                          "(nota da tabela da Wikipédia: \"tras ganar la protesta de su derrota contra Cerro Porteño "
                                          "PF\"); o Soccerway dá vitória do Capiatá (1-2) e só assim fecha a tabela da RSSSF (Capiatá "
                                          "12-8-6 39-26) (PAR2-009)"},
    # datas do Soccerway (PAR2-011): a rodada 24 de 2014 estava um mês antes (14/08) e a rodada 28 de 2012 sem data
    **{("2014", f"wiki-es_2014:{n}"): {"data": "2014-09-14", "motivo": "data do Soccerway (14/09/2014; a Wikipédia dá 14/08, um "
                                       "mês antes das rodadas 23 e 25) (PAR2-011)"} for n in (1633, 1639, 1644, 1649)},
    **{("2012", f"wiki-es_2012:{n}"): {"data": "2012-09-29", "motivo": "data do Soccerway (a Wikipédia não dá data na rodada 28) "
                                       "(PAR2-011)"} for n in (2190, 2198, 2204, 2210, 2216, 2222, 2228, 2234)},
}
# pontos tirados ou dados fora de campo sem jogo identificável: temporada -> clube -> (pontos, motivo)
AJUSTE_PONTOS: dict[str, dict[str, tuple[int, str]]] = {
    # (2011: o jogo do protesto é o da rodada 19, pelo Soccerway; vai como W.O. no CORRIGE: PAR2-009)
}
_T2000 = "tabela do grupo depois da 7ª rodada (só o 1º turno; a página não traz a do grupo inteiro), sem como conferir"
TABELAS_FORA: dict[tuple[str, str], str] = {
    **{("2000", k): _T2000 for k in ("para00:545", "para00:558", "para00:657", "para00:670", "wiki-es_2000:185", "wiki-es_2000:301")},
}
# observação de cada edição no pacote (edicoes.csv): decisões D-68 e D-69 (respondidas em 10/12/2026) e identidade (PAR2-015)
_PH = "a página histórica da RSSSF (parahist, com jornais da época)"
OBS_EDICAO: dict[str, str] = {
    # D-68 A (PAR2-001): campeões pelas listas (RSSSF para2champ e Wikipédia), com a versão da parahist
    "1929": f"campeão C.A.L.T. pelas listas (RSSSF e Wikipédia); {_PH} diz que o C.A.L.T. ganhou a final de 3-1, mas a liga "
            "deu o título ao Presidente Hayes porque o C.A.L.T. não tinha campo (decisão D-68 A)",
    "1930": f"campeão Fernando de la Mora pelas listas (RSSSF e Wikipédia); {_PH} dá o Sastre Sport (decisão D-68 A)",
    "1931": f"campeão Sastre Sport pelas listas (RSSSF e Wikipédia); {_PH} diz que não houve Intermedia em 1931 e dá o "
            "Atlético Tembetary como campeão de 1932 (ano sem torneio nas listas; não subiu, Guerra do Chaco) (decisão D-68 A)",
    "1937": f"campeão 12 de Octubre de Villa Aurelia pelas listas (RSSSF e Wikipédia); {_PH} diz que não houve Intermedia em "
            "1937 (a de 1938 foi a primeira depois da Guerra do Chaco) e põe o 12 de Octubre de Villa Aurelia como campeão da "
            "Tercera de 1943 (decisão D-68 A)",
    # D-69 (PAR2-016)
    "1917": f"vice Cerro Porteño (reservas), o finalista: {_PH} dá a final Villa del Salto 3-2 Cerro Porteño B; a lista da "
            "Wikipédia dá o Olimpia B (decisão D-69 a)",
    "1940": "sem vice: a lista da Wikipédia dá \"Club Olimpia\", que jogava a 1ª divisão (decisão D-69 b)",
    "1954": "sem vice: a lista da Wikipédia dá dois, Recoleta e General Caballero (decisão D-69 b)",
    "1967": "sem vice: a lista da Wikipédia dá dois, Silvio Pettirossi e General Caballero (decisão D-69 b)",
    "1977": "sem vice: a lista da Wikipédia dá dois, Recoleta e Oriental (decisão D-69 b)",
    # PAR2-015 (D-29 a): troca só de nome na mesma cidade = mesmo clube, com o nome da época (D-03)
    "1923": "campeão Deportivo Meilicke, nome da época do General Caballero Sport Club (Zeballos Cué; fundado em 1918 como "
            "Deportivo Meilicke, Wikipédia em espanhol; RSSSF parahist: \"later changed name to General Caballero\")",
}
# observação na linha da classificação final: temporada -> clube -> texto
NOTA_CLASSIF: dict[str, dict[str, str]] = {
    # PAR2-019: o -3 está na tabela da Wikipédia (ajustar_puntos) e no futbol24; nenhuma das fontes achadas dá o motivo
    "2024": {"Guaireña": "3 pontos a menos na tabela da Wikipédia em espanhol (e no futbol24), sem motivo nas fontes achadas "
                         "(Wikipédia, futbol24, ABC Color)"},
}
_W = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol)"
_HIST = "a página histórica da RSSSF (parahist.html)"
EXPLICACOES: dict[str, list[str]] = {
    "1910": ["Campeão: Nacional (B), o time de reservas do Nacional; subiu o vice, Sol de América (RSSSF e Wikipédia)."],
    "1913": ["Campeão River Plate pela lista da RSSSF (e por {0}); a lista da Wikipédia em espanhol diz que o torneio não foi "
             "disputado. Fica a RSSSF.".format(_HIST)],
    "1914": ["Campeão 10 de Agosto, de San Lorenzo, antecessor do Sportivo San Lorenzo (RSSSF): clube à parte."],
    "1917": ["Vice Cerro Porteño (reservas), o finalista (decisão D-69 a): a lista da Wikipédia dá o Olimpia B, mas {0} diz que "
             "a final foi Villa del Salto 3-2 Cerro Porteño B. O Villa del Salto não subiu (razões econômicas).".format(_HIST)],
    "1920": ["Campeão Cerro Porteño (B) pela lista da RSSSF (e por {0}); a lista da Wikipédia dá o Olimpia B. Fica a RSSSF. "
             "Subiu o Atlético Triunfo (vice).".format(_HIST)],
    "1923": ["Campeão Deportivo Meilicke, nome da época do General Caballero Sport Club (Wikipédia): mesmo clube, com o nome "
             "da época (PAR2-015; D-29 a e D-03)."],
    "1929": ["Campeão C.A.L.T. (nome da época do Atlético Corrales, mesmo cadastro: PAR2-015) pelas duas listas; {0} diz que o C.A.L.T. ganhou a final de 3-1 do "
             "Presidente Hayes, mas a liga deu o título ao Presidente Hayes porque o C.A.L.T. não tinha campo. Ficam as listas "
             "(decisão D-68 A); vice Presidente Hayes (Wikipédia).".format(_HIST)],
    "1930": ["Campeão Fernando de la Mora pelas duas listas (a da Wikipédia linka o Club Fernando de la Mora); {0} dá o Sastre "
             "Sport.".format(_HIST)],
    "1931": ["{0} não traz a Intermedia de 1931 e dá o Atlético Tembetary como campeão de 1932, ano sem torneio nas duas listas. "
             "Ficam as listas.".format(_HIST[0].upper() + _HIST[1:])],
    "1937": ["Campeão 12 de Octubre de Villa Aurelia (bairro de Asunción; extinto), não o de Itauguá (Wikipédia). {0} diz que "
             "não houve Intermedia em 1937 e põe esse clube como campeão da Tercera de 1943; ficam as listas (decisão D-68 A)."
             .format(_HIST[0].upper() + _HIST[1:])],
    "1939": ["Campeão 24 de Septiembre, do bairro Mburicaó de Asunción, não o de Valle Pucú (Wikipédia); idem em 1942 e 1943."],
    "1940": ["Vice fora: a lista da Wikipédia dá \"Club Olimpia\", que jogava a 1ª divisão (seria o time B?)."],
    "1954": ["Vice fora: a lista da Wikipédia dá dois (Recoleta e General Caballero)."],
    "1967": ["Vice fora: a lista da Wikipédia dá dois (Silvio Pettirossi e General Caballero)."],
    "1977": ["Vice fora: a lista da Wikipédia dá dois (Recoleta e Oriental)."],
    "1994": ["A \"Promotion Final\" da RSSSF é a final do título: San Lorenzo e Resistencia (o vice da Wikipédia), três jogos "
             "(o último 1-1, 4-2 nos pênaltis)."],
    "2001": ["4 clubes com um jogo a menos que a tabela: dois jogos da página não têm placar (\"River Plate lt Gen. Caballero\", "
             "\"Rubio Ñu lt 3 de Febrero\": só quem perdeu) e ficam fora; as tabelas contam os dois."],
    "2003": [f"Deportivo Recoleta: a tabela da RSSSF tem 1 gol a mais para cada lado que os jogos da página."],
    "2011": ["Fase regular pelo anexo de resultados da Wikipédia (a página da temporada só tem a matriz, sem data); o anexo e a "
             "matriz dão os mesmos placares. As duas tabelas (Wikipédia e RSSSF) contam os jogos decididos fora de campo cada uma "
             "de um jeito (a da Wikipédia zera os gols de quem perdeu os pontos); o Colegiales 0-1 Fernando de la Mora da "
             "rodada 25 fica 1-0 pelo Soccerway (fecha a tabela da RSSSF); o Sportivo Iteño tem 1 gol de diferença, de uma tabela só.",
             "Protesto do Deportivo Capiatá contra o Cerro Porteño PF: é o jogo da rodada 19 (Soccerway: 1-2), que vai como "
             "decidido fora de campo, com o placar da Wikipédia (2-1) na observação (antes, o ajuste ia só na classificação).",
             "Cerro Porteño PF e Sportivo Carapeguá terminaram empatados em pontos: dois jogos de desempate pelo título.",
             "Datas (D-258, 29/12/2026; RC5-404; como a col-2 2011): o título de cada rodada do anexo dá só o intervalo "
             "(\"Fecha 1 (19 y 20 de marzo)\") e a coluna \"Día\" de cada jogo dá o dia da semana (\"Sab\", \"Dom\", \"Lu\", "
             "com rowspan). Dentro do intervalo de dois dias, cada dia da semana cai num dia só: 154 jogos ganham a data, com "
             "a nota \"dia pela coluna Día da página\" (antes sem data, pela D-228). Os outros 30 já tinham a data: 28 de "
             "rodadas de um dia só e os 2 do desempate do título (ler_rsssf.dia_pela_coluna)."],
    "2012": [f"Sport Colombia e River Plate: {_W}. O General Díaz 1-1 Paranaense da rodada 18 fica 0-0 pelo Soccerway (fecha "
             "a tabela). Rodada 28 com a data do Soccerway (29/09); o W.O. 3 de Febrero x Sportivo Iteño em 16/09 (rodada 26).",
             "Ficam os placares da Wikipédia (D-13) em que o Soccerway diverge e a tabela não decide: Sportivo Trinidense 1-0 "
             "General Caballero (Soccerway 3-0), Sport Colombia 1-2 2 de Mayo (1-1), Sport Colombia 4-1 River Plate (5-1), "
             "Sportivo Iteño 3-0 General Díaz (2-0, e 22/08 em vez de 11/08) (PAR2-020)."],
    "2013": ["Falta na página o River Plate x 12 de Octubre (as tabelas contam). Independiente CG e River Plate: um resultado "
             f"diferente (1-0 para um lado ou para o outro) e Paranaense: 1 gol — {_W}.",
             "Fica o placar da Wikipédia (D-13) do General Caballero 0-3 Sport Colombia (rodada 25, 21/09/2013), que o "
             "Soccerway dá 0-2: a tabela da Wikipédia (wiki-es_2013:264) fecha com o 0-3 nos dois clubes, mas é da mesma página; sem 3ª fonte (PAR2-020)."],
    "2014": [f"Tacuary e General Caballero: {_W}. O San Lorenzo 2-3 Trinidense da rodada 18 fica 1-2 pelo Soccerway (fecha a "
             "tabela); a rodada 24 em 14/09 pelo Soccerway (a Wikipédia dá 14/08).",
             "Ficam os placares da Wikipédia (D-13) em que o Soccerway diverge e a tabela não decide: Olimpia de Itá 1-2 Cerro "
             "Porteño PF (Soccerway 2-1) e River Plate 1-2 Deportivo Caaguazú (2-1) (PAR2-020)."],
    "2015": ["Fernando de la Mora 0-4 Sport Colombia (rodada 29, Wikipédia) fica 2-0 pelo Soccerway: fecha as duas linhas da "
             "tabela da Wikipédia (PAR2-008). Ficam os placares da Wikipédia (D-13) em que o Soccerway diverge e a tabela não "
             "decide: Liberación 3-1 River Plate (Soccerway 3-0), Cristóbal Colón 3-1 3 de Febrero (2-1), Deportivo Caaguazú "
             "3-0 Sportivo Carapeguá (2-0) (PAR2-020); e a data do 3 de Febrero x Resistencia (rodada 21: Wikipédia 15/08, "
             "Soccerway 17/09). A tabela conta os "
             "dois protestos do Fernando de la Mora (rodadas 19 e 20) pelo resultado de campo."],
    "2016": ["A tabela da Wikipédia conta o Caacupé x Sport Colombia (protesto) pelo resultado de campo e corrige só os pontos."],
    "2017": ["A página da Wikipédia só tem as 9 primeiras rodadas; as rodadas 17 a 30 (112 jogos) vêm do Soccerway; faltam as "
             "rodadas 10 a 16. A classificação é a tabela final publicada (RSSSF e Wikipédia)."],
    "2018": ["Fulgencio Yegros e Deportivo Caaguazú: a RSSSF conta o jogo do protesto (rodada 8) como vitória de campo do Yegros; "
             "a Wikipédia tira os 2 gols do Yegros."],
    "2019": ["A tabela conta os dois protestos da rodada 16 (Ovetense e Resistencia) pelo resultado de campo, que a página não "
             f"dá; Resistencia (1 gol), R.I. 3 Corrales e Fulgencio Yegros (2 gols): {_W} (a RSSSF dá a mesma tabela)."],
    "2021": [f"Tacuary e Sportivo Iteño: {_W}."],
    "2023": ["O Sol de América 1-0 Atyrá da rodada 23 fica 2-1 pelo Soccerway: fecha as duas linhas da tabela da Wikipédia "
             "(PAR2-010)."],
    "2025": [f"Sportivo Carapeguá: {_W}.",
             "Fica a data da Wikipédia (23/06/2025, a mesma célula com rowspan do Sportivo Carapeguá x Guaraní, rodada 14) do "
             "Independiente de Campo Grande 1-2 Deportivo Capiatá, que o Transfermarkt dá em 25/06 (achado da revisão; sem 3ª "
             "fonte, D-13) (PAR2-020)."],
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "Iteno       drw Nacional":
        "para00:597: empate sem placar na página (\"drw\"): fica fora, como os outros \"drw\" da coleta",
    "P Hayes     drw 12 Octubre":
        "para00:598: empate sem placar na página (\"drw\"): fica fora, como os outros \"drw\" da coleta",
    "Tacuary     drw Resistencia":
        "para00:602: empate sem placar na página (\"drw\"): fica fora, como os outros \"drw\" da coleta",
}
