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
              "fonte_id": "wikipedia:es_2012:2093", "obs": "sem placar na Wikipédia; as tabelas da Wikipédia e da RSSSF contam "
                                                       "vitória do 3 de Febrero sem gols (W.O.)"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("para01", 602): ("  [reported 1-0 but win 3 de Febrero]", "",
                      "resultado sem placar (\"lt\": o 3 de Febrero ganhou) com uma nota que o leitor tomava por nomes de "
                      "clubes; sem a nota, a linha fica fora como as outras \"lt\"/\"drw\" da página"),
    ("para02", 1013): ("First Leg", "First Leg [Nov 16]",
                       "a ida da promoção não tem data na página (herdava a da final, 8/11, dia em que o Presidente Hayes também "
                       "jogou); 16/11 pela Wikipédia em espanhol, que dá o mando ao contrário nos dois jogos (fica o da RSSSF)"),
}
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
}
# pontos tirados ou dados fora de campo sem jogo identificável: temporada -> clube -> (pontos, motivo)
AJUSTE_PONTOS: dict[str, dict[str, tuple[int, str]]] = {
    "2011": {"Cerro Porteño PF": (-3, "3 pontos a menos: jogador irregular numa vitória sobre o Deportivo Capiatá (Wikipédia em "
                                      "espanhol); o Cerro ganhou os dois jogos por 2-1 e nenhuma fonte diz qual foi: os placares "
                                      "ficam e o ajuste vai só na classificação"),
             "Deportivo Capiatá": (3, "3 pontos a mais: protesto ganho contra o Cerro Porteño PF (Wikipédia em espanhol); não "
                                      "se sabe qual dos dois jogos (os dois 1-2): os placares ficam e o ajuste vai só na classificação")},
}
_T2000 = "tabela do grupo depois da 7ª rodada (só o 1º turno; a página não traz a do grupo inteiro), sem como conferir"
TABELAS_FORA: dict[tuple[str, str], str] = {
    **{("2000", k): _T2000 for k in ("para00:545", "para00:558", "para00:657", "para00:670", "wiki-es_2000:185", "wiki-es_2000:301")},
}
_W = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol)"
_HIST = "a página histórica da RSSSF (parahist.html)"
EXPLICACOES: dict[str, list[str]] = {
    "1910": ["Campeão: Nacional (B), o time de reservas do Nacional; subiu o vice, Sol de América (RSSSF e Wikipédia)."],
    "1913": ["Campeão River Plate pela lista da RSSSF (e por {0}); a lista da Wikipédia em espanhol diz que o torneio não foi "
             "disputado. Fica a RSSSF.".format(_HIST)],
    "1914": ["Campeão 10 de Agosto, de San Lorenzo, antecessor do Sportivo San Lorenzo (RSSSF): clube à parte."],
    "1917": ["Vice fora: a lista da Wikipédia dá o Olimpia B, mas {0} diz que a final foi Villa del Salto 3-2 Cerro Porteño B. "
             "O Villa del Salto não subiu (razões econômicas).".format(_HIST)],
    "1920": ["Campeão Cerro Porteño (B) pela lista da RSSSF (e por {0}); a lista da Wikipédia dá o Olimpia B. Fica a RSSSF. "
             "Subiu o Atlético Triunfo (vice).".format(_HIST)],
    "1923": ["Campeão Deportivo Meilicke, que depois virou o General Caballero Sport Club (Wikipédia): fica com o nome da época, "
             "como o C.A.L.T. na par-1."],
    "1929": ["Campeão C.A.L.T. (depois Atlético Corrales) pelas duas listas; {0} diz que o C.A.L.T. ganhou a final de 3-1 do "
             "Presidente Hayes, mas a liga deu o título ao Presidente Hayes porque o C.A.L.T. não tinha campo. Ficam as listas; "
             "vice Presidente Hayes (Wikipédia).".format(_HIST)],
    "1930": ["Campeão Fernando de la Mora pelas duas listas (a da Wikipédia linka o Club Fernando de la Mora); {0} dá o Sastre "
             "Sport.".format(_HIST)],
    "1931": ["{0} não traz a Intermedia de 1931 e dá o Atlético Tembetary como campeão de 1932, ano sem torneio nas duas listas. "
             "Ficam as listas.".format(_HIST[0].upper() + _HIST[1:])],
    "1937": ["Campeão 12 de Octubre de Villa Aurelia (bairro de Asunción; extinto), não o de Itauguá (Wikipédia)."],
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
             "de um jeito (a da Wikipédia zera os gols de quem perdeu os pontos); as outras diferenças (Sportivo Iteño, Atlético "
             "Colegiales, Fernando de la Mora) são de 1 gol ou de um resultado, de uma tabela só.",
             "Cerro Porteño PF e Sportivo Carapeguá terminaram empatados em pontos: dois jogos de desempate pelo título."],
    "2012": [f"General Díaz, Sport Colombia, River Plate e Paranaense: {_W}."],
    "2013": ["Falta na página o River Plate x 12 de Octubre (as tabelas contam). Independiente CG e River Plate: um resultado "
             f"diferente (1-0 para um lado ou para o outro) e Paranaense: 1 gol — {_W}."],
    "2014": [f"San Lorenzo, Trinidense, Tacuary e General Caballero: {_W}."],
    "2015": ["Fernando de la Mora e Sport Colombia: a tabela da Wikipédia não bate com o Fernando de la Mora 0-4 Sport Colombia da "
             "rodada 29 (um 2-0 fecharia as duas linhas, mas nenhuma fonte diz isso); fica o placar da página. A tabela conta os "
             "dois protestos do Fernando de la Mora (rodadas 19 e 20) pelo resultado de campo."],
    "2016": ["A tabela da Wikipédia conta o Caacupé x Sport Colombia (protesto) pelo resultado de campo e corrige só os pontos."],
    "2017": ["A página da Wikipédia só tem as 9 primeiras rodadas; a classificação é a tabela final publicada (RSSSF e Wikipédia)."],
    "2018": ["Fulgencio Yegros e Deportivo Caaguazú: a RSSSF conta o jogo do protesto (rodada 8) como vitória de campo do Yegros; "
             "a Wikipédia tira os 2 gols do Yegros."],
    "2019": ["A tabela conta os dois protestos da rodada 16 (Ovetense e Resistencia) pelo resultado de campo, que a página não "
             f"dá; Resistencia (1 gol), R.I. 3 Corrales e Fulgencio Yegros (2 gols): {_W} (a RSSSF dá a mesma tabela)."],
    "2021": [f"Tacuary e Sportivo Iteño: {_W}."],
    "2023": [f"Sol de América e Atyrá: {_W}."],
    "2025": [f"Sportivo Carapeguá: {_W}."],
}
