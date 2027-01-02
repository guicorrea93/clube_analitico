"""Correções e casos especiais da liga de Taipé Chinesa, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube", "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- DATA_CORRIGE: datas da RSSSF trocadas por outra fonte: chave (temporada, mandante, visitante) -> (data, motivo).
- CIDADE_EPOCA: a cidade de cada época (D-29 a 1), na observação da classificação: clube -> [(de, até, cidade, prova)].
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2020", 1): ("Tatung                 awd Hang Yuen              [awarded 3-0 on May 27, originally\n"
                  "Taiwan Steel           4-0 Taiwan University       2-2; Hang Yuen used too many foreign\n"
                  "Taichung Futuro        0-0 Taipower                players]\n",
                  "Tatung                 awd Hang Yuen              [awarded 3-0 on May 27, originally 2-2; Hang Yuen used "
                  "too many foreign players]\n"
                  "Taiwan Steel           4-0 Taiwan University\n"
                  "Taichung Futuro        0-0 Taipower\n",
                  "a nota do jogo dado (Tatung 3-0 Hang Yuen, 5ª rodada) continua na coluna da direita das duas linhas de "
                  "baixo (\"2-2; Hang Yuen used too many foreign\", \"players]\"): junta a nota na linha do jogo (o placar de "
                  "campo, 2-2, fica no jogo)"),
    ("2020", 2): ("Taiwan Steel           abd Ming Chuan             [abandoned at 1-1 in injury time first half\n"
                  "Taipower               1-0 Tatung                  due to rain; at Ming Chuan University]\n",
                  "Taiwan Steel           abd Ming Chuan             [abandoned at 1-1 in injury time first half due to "
                  "rain; at Ming Chuan University]\n"
                  "Taipower               1-0 Tatung\n",
                  "a nota do jogo abandonado (Taiwan Steel x Ming Chuan, 8ª rodada, 14/06) continua na coluna da direita da "
                  "linha de baixo (\"due to rain; ...\"): junta a nota na linha do jogo; o jogo terminou em 29/07 (3-2)"),
    ("2018", 1): ("Round 21 [Sep 30}", "Round 21 [Sep 30]",
                  "o colchete da data da 21ª rodada fecha com chave (\"[Sep 30}\")"),
}
OGOL_CORRIGE: dict = {
    ("2009", "Tainan City"): {
        "clube": "Tainan City",
        "motivo": "o ogol põe o nome atual do código 89126 (Tainan City) no Tainan County de 2009, que a RSSSF diz ser o "
                  "Hun Sing (o time do Taipei Physical Education College) com o nome do condado (\"Hun Sing were renamed "
                  "Tainan County\") e que em 2010 virou o Taipei PEC asics; os 15 jogos casam com os do Tainan County da "
                  "RSSSF; é o mesmo clube do Tainan City de hoje (decisão do Guilherme de 24/12/2026)"},
    ("2019", "Taichung City"): {
        "clube": "Taipei Red Lions",
        "motivo": "o ogol de 2019 chama de \"Taichung City\" (o código 92662, o do Taichung City de 2013 e 2014) o 8º clube, "
                  "que a RSSSF chama de Taipei Red Lion (FC Taicheng renomeado): os 21 jogos casam com os do Taipei Red Lion "
                  "(1-0 Ming Chuan em 14/04, 1-2 Taipower em 28/04...)"},
}
DATA_CORRIGE: dict = {}
# o Tainan City foi o Taipei PEC (decisão do Guilherme de 24/12/2026; provas no clubes_tpe.py)
CIDADE_EPOCA: dict = {
    "Tainan City": [(1983, 2007, "Taipei", "o Taipei Physical Education College (RSSSF)"),
                    (2008, 2009, "condado de Tainan", "Hun Sing em 2008 (\"南縣鴻鑫\" na Intercity de 2008, ligado ao "
                                                      "臺北市立體育學院: lista de campeões da Wikipédia zh) e Tainan "
                                                      "County em 2009 (RSSSF: \"Hun Sing were renamed Tainan County\")"),
                    (2010, 2011, "Taipei", "Taipei PEC asics e Taipei PEC Hung H (\"北體Asics\" e \"北體鴻鑫\", "
                                           "Wikipédia zh 2010 e 2011)")],
}
# notas da RSSSF sobre a própria tabela, e as diferenças que ficam com as outras fontes (por que fica o placar da RSSSF):
# temporada (ou "temporada/assunto") -> texto. Em todas as temporadas com jogos a tabela calculada dos jogos da RSSSF é
# igual à tabela final da RSSSF, e de 2018 em diante a tabela final da RSSSF é igual à da Wikipédia (a da federação).
TABELA_RSSSF: dict = {
    "1997": "a RSSSF avisa \"2 goals more conceded than scored\" (154 gols pró e 156 contra na tabela): fica como está",
    "2000/01": "a RSSSF avisa \"total goal difference +2\" (191 gols pró e 189 contra na tabela): fica como está",
    "2006/wiki": "a tabela da Wikipédia dá 11 gols contra ao Taipower (a RSSSF, 10); as caixas de jogo da própria Wikipédia "
                 "somam 10, como os jogos da RSSSF",
    "2008/wiki": "a tabela da Wikipédia dá 31 gols pró ao Molten Tso I (a RSSSF, 32) e 15 jogos ao NSTC (são 14); a matriz "
                 "de resultados da Wikipédia (53 dos 56 jogos) bate com a RSSSF",
    "2009/ogol": "o ogol tem 9 placares diferentes da RSSSF (e datas de outras rodadas); fica a RSSSF, que fecha a tabela final "
                 "dela e a da Wikipédia",
    "2011/wiki": "a tabela da Wikipédia dá 27 gols pró ao NSTC e 72 contra ao Hualien County (a RSSSF, 28 e 73): o Hualien "
                 "1-10 NSTC de 27/08 da RSSSF, que o ogol confirma (os 42 jogos do ogol batem com a RSSSF)",
    "2013/ogol": "o ogol de 2013 dá o mesmo nome e o mesmo código (Taichung City, 92662) ao Taichung City e ao Taipei City "
                 "Dragons: os 14 jogos dos Dragons ficam sem a conferência do ogol (os outros 42 batem com a RSSSF)",
    "2017/wiki": "a tabela da fase regular da Wikipédia dá 43 gols pró à Taiwan Sports University (a RSSSF, 46): os jogos da "
                 "RSSSF somam 46 e os 114 do ogol batem com eles",
    "2020/ogol": "o Taiwan Steel x Ming Chuan da 8ª rodada foi abandonado com 1-1 no fim do 1º tempo (14/06) e terminou em "
                 "29/07 com 3-2 (RSSSF); o ogol dá 4-2; fica a RSSSF, que fecha a tabela",
    "2023/ogol": "o ogol troca o mando de 15 jogos (quase todos das rodadas 15 a 21) sem trocar o placar, o que troca o "
                 "vencedor (\"Tainan City 0-3 Taipower\" no lugar de Taipower 0-3 Tainan City, em 26/11), e copia no Taichung "
                 "Futuro x Taipei Tianlong da 10ª rodada o placar do jogo da 17ª; fica a RSSSF, que fecha a tabela; não há "
                 "artigo da temporada na Wikipédia, mas o calendário do transfermarkt desempata: dá os 84 jogos com o "
                 "placar e o mando da RSSSF (pendência de 30/12/2026)",
    "2007/artilheiro": "sem artilheiro (D-75, duas fontes que se conferem): a soma dos gols com autor (41 de 41, das caixas "
                       "de jogo da Wikipédia) dá Chiang Shih-lu (Taipower) com 4, como o \"top_scorer\" do mesmo artigo, "
                       "mas é uma fonte só (a RSSSF não tem autores, o transfermarkt e o ogol não têm a temporada; "
                       "procurado em 30/12/2026)",
}
# D-75: a temporada em que a soma dos gols com autor tem uma segunda fonte que confere o artilheiro: temporada -> texto
# (TPE1-001, revisão de 02/01/2027: a tabela "Golden Boot" do artigo da liga na Wikipédia en, "Taiwan Football Premier
# League", confere 2020, 2021, 2023 e 2024)
_GB = "a tabela \"Golden Boot\" do artigo da liga na Wikipédia en (\"Taiwan Football Premier League\", Awards)"
ARTILHEIRO_CONFERE: dict = {
    "2020": f"confere com {_GB}: \"Ange Kouamé\", Tatung, 20; os gols com autor são os das súmulas do transfermarkt",
    "2021": f"confere com {_GB}: \"Marc Fenelus\", Tainan City, 11; os gols com autor são os das súmulas do transfermarkt",
    # 2022 (D-324, 02/01/2027): a soma (súmulas do transfermarkt, 200 de 200 gols, os 63 jogos) e a tabela do artigo da
    # temporada na Wikipédia en dão o mesmo número (caso 2); a Golden Boot do artigo da liga dá 20, na fonte
    "2022": "confere com o artigo da temporada na Wikipédia en (\"2022 Taiwan Football Premier League\": \"top_goalscorer = "
            "Marco Fenelus (19 goals)\" e a tabela \"Top scorers\", 19); " + _GB + " dá 20; os gols com autor são os das súmulas do transfermarkt (D-324)",
    "2023": f"confere com {_GB}: \"Huang Wei-chieh\", AC Taipei, 13 (o mesmo nome na ordem chinesa); os gols com autor são "
            "os das súmulas do transfermarkt",
    "2024": f"confere com {_GB}: \"Maurício Cortés\", Tainan City, 13; os gols com autor são os das súmulas do "
            "transfermarkt",
    "2025/26": "confere com a Wikipédia (\"top_goalscorer = Kang Tae-won (12 goals)\" e a tabela \"Top goalscorers\"); "
               "os gols com autor são os das súmulas do transfermarkt",
}
# (de 2017 a 2019 só a Wikipédia, o transfermarkt não tem os gols; D-75)
# TPE1-003 (revisão de 02/01/2027): os autores de gol e de cartão de 2005 que as caixas de jogo da Wikipédia dão só em
# caracteres chineses, romanizados em Wade-Giles sem os apóstrofos e sem o trema, como os outros nomes de Taiwan do pacote
# ("Chen Chi-feng", "Wang Cheng-ming" e "Chang Wu-yeh" já estão assim em 2007; o 郭俊億 do NSTC de 2005 é o "Kuo
# Chun-yi" das outras caixas do mesmo ano); os caracteres ficam na
# observação do jogo. O nome com a romanização e os caracteres juntos ("Huang Tzu-jung (黃子榮)", 2005 e 2006) fica só com
# a romanização (importar.romanizado). Caracteres -> romanização
ROMANIZA: dict = {
    "李金聰": "Li Chin-tsung", "阮俊杉": "Juan Chun-shan", "黃瑞瑩": "Huang Jui-ying", "李冠毅": "Li Kuan-i",
    "林正邦": "Lin Cheng-pang", "柯宏奇": "Ko Hung-chi", "王政銘": "Wang Cheng-ming", "徐明楓": "Hsu Ming-feng",
    "蔡志傑": "Tsai Chih-chieh", "金志城": "Chin Chih-cheng", "郭俊億": "Kuo Chun-yi", "賴文啟": "Lai Wen-chi",
    "周昀達": "Chou Yun-ta", "洪賜丞": "Hung Tzu-cheng", "王建祥": "Wang Chien-hsiang", "黃瑋": "Huang Wei",
    "徐祥育": "Hsu Hsiang-yu", "陳啟峰": "Chen Chi-feng",
}
# regra comum (d), D-313 (02/01/2027): a grafia do mesmo jogador no mesmo clube em temporadas seguidas (só a maiúscula):
# (temporada, clube, grafia da fonte) -> grafia que fica
GRAFIA_AUTOR: dict = {("2006", "Taipower", "Pan Kuao-kai"): "Pan Kuao-Kai"}
# a conferência do rebaixamento (parecer da revisão de 30/12/2026): o leitor só via "relegated" na linha da tabela final
# (e deixava de fora quem tinha "Relegation Playoff"); aqui, por prova, quem perdeu a repescagem, conferido contra a
# temporada seguinte: (temporada, clube) -> (rebaixado, nota)
REBAIXAMENTO = {
    # TPE1-002 (revisão de 02/01/2027): a divergência com a Wikipédia en, na nota
    ("1993", "Maritime College"): (True, "rebaixado pela RSSSF (taiwan8693: \"Maritime College [relegated]\"), e não "
                                         "está em 1994; a tabela \"Promotions and relegations\" da Wikipédia en "
                                         "(Enterprise Football League) dá \"Relegations: None\" em 1993: fica a RSSSF"),
    ("1994", "Ming Chuan University"): (True, "rebaixado pela RSSSF (taiwan94: \"7.Ming Chuan ... Relegated\"); a tabela "
                                              "\"Promotions and relegations\" da Wikipédia en dá \"Jing-feng, "
                                              "Thunderbird\" em 1994 (a Wikipédia trata o Jing-feng como o Ming Chuan, que "
                                              "a decisão de 24/12/2026 separou): fica a RSSSF"),
    ("2017", "Ming Chuan University"): (True, "rebaixado: 7º, foi à repescagem (\"Promotion/Relegation Playoff\", jogada em "
                                              "janeiro de 2018) e ficou em 3º (RSSSF: \"3.Ming Chuan University ... "
                                              "Relegated\"; \"condemned them to third place and relegation\"); não está em "
                                              "2018"),
    ("2018", "Royal Blues"): (True, "rebaixado: 7º, foi à repescagem (\"Qualification Playoff\") e ficou em 3º (RSSSF: "
                                    "\"3.Royal Blues ... Relegated\"); não está em 2019"),
    ("2021", "Taipei Elite"): (True, "rebaixado: 7º (Taipei Flight Skywalkers), perdeu a repescagem para o Ming Chuan (0-2, "
                                     "31/12/2021; RSSSF: \"Ming Chuan University promoted, Taipei Flight Skywalkers "
                                     "relegated\"); não está em 2022"),
}


def rebaixamento(tp: str, c: str, caiu: bool) -> tuple[bool, list[str]]:
    """A marca de rebaixado da linha, com a correção por prova (REBAIXAMENTO) e a nota dela."""
    if (tp, c) in REBAIXAMENTO:
        v, nota = REBAIXAMENTO[(tp, c)]
        return v, [nota]
    return bool(caiu), []
