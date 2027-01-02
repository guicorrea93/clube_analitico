"""Correções com prova e explicações da 1ª divisão da Índia (ind-1).

- CONSERTA_TEXTO: {(arquivo, âncora, nº): (antes, depois, motivo)}: erro de digitação da página da RSSSF, trocado no texto
  antes da leitura (ler_rsssf.secao);
- OGOL_CORRIGE: {(temporada, nome no ogol): {"clube": ...}}: o nome do ogol que aponta para outro clube;
- JOGO_CORRIGE: {(temporada, mandante, visitante, data): {...}}: placar ou data com prova de outra fonte; sem campo de
  troca, só a divergência na observação;
- DERROTA_DUPLA: {(temporada, mandante, visitante): motivo}: o jogo dado como derrota dos dois (sem placar);
- ANULADOS: {(temporada, clube): motivo}: os jogos do clube que desistiu, anulados (a tabela da RSSSF não os conta);
- PONTO_DADO: {(temporada, clube): (pontos, motivo)}: os pontos dados fora de campo, por jogo não disputado, que a
  tabela da RSSSF não conta (a classificação fica com eles, na ordem da tabela oficial);
- ARTILHEIRO_RSSSF: {temporada: (rótulo, [(jogador, clube, gols)])}: o artilheiro que a RSSSF publica ("Topscorer"),
  no lugar da soma dos gols com autor;
- TABELA_RSSSF: {temporada: texto}: o que não fecha entre as fontes (a tabela da RSSSF, a da Wikipédia, os jogos), com
  a explicação.
- REBAIXADO e NAO_REBAIXADO (revisão do rebaixamento, 30/12/2026): temporada -> {clube: nota com a prova}; o
  importar.py (rebaixamento) marca ou desmarca o "rebaixado" da classificação final.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, str, int], tuple[str, str, str]] = {
    ("india98.html", "nfl1", 1): (
        " 1.Mohun Bagan        18  9  6  2 20-10 34", " 1.Mohun Bagan        18  9  7  2 20-10 34",
        "a tabela da RSSSF dá 9-6-2 (17 jogos) com 18 jogos e 34 pontos: são 7 empates (9 x 3 + 7 = 34; os 18 jogos da "
        "página dão 9-7-2, como a tabela da Wikipédia)"),
    # IND1-001 (recado da revisão de 02/01/2027): não há punição de +9
    ("india09.html", "nfl1", 1): (
        "12.Vasco Sports Club             22  2  4 16 14-49 19  Relegated",
        "12.Vasco Sports Club             22  2  4 16 14-49 10  Relegated",
        "a tabela da RSSSF dá ao Vasco 19 pontos com 2 vitórias e 4 empates: erro de digitação (2-4-16 são 10 pontos, como "
        "a tabela da Wikipédia, 2008–09 I-League; não houve punição nem bônus)"),
}
# a nota de uma linha da classificação: (temporada, clube) -> nota
OBS_LINHA: dict[tuple[str, str], str] = {
    ("2008/09", "Vasco Sports Club"): "a tabela da RSSSF dá 19 pontos (erro de digitação; 2-4-16 são 10, como a tabela "
                                      "da Wikipédia; IND1-001)",
}
# D-29 a 1 (IND1-004, recado da revisão de 02/01/2027): o nome e a cidade de cada época, na observação das linhas da
# classificação: clube -> [(primeiro ano, último ano (o ano em que a temporada começa), texto)]
CIDADE_EPOCA: dict[str, list[tuple[int, int, str]]] = {
    "Odisha FC": [(2014, 2018, "nesta temporada: Delhi Dynamos, de Nova Délhi (em 2019 o clube mudou para Bhubaneswar como "
                               "Odisha FC)")],
    "Sporting Club Delhi": [(2019, 2024, "nesta temporada: Hyderabad FC, de Hyderabad (em 2025 o clube mudou para Nova "
                                         "Délhi como Sporting Club Delhi)")],
}
OGOL_CORRIGE: dict[tuple[str, str], dict] = {}
JOGO_CORRIGE: dict[tuple, dict] = {
    ("2015", "ATK", "FC Goa", "2015-10-07"): {
        "mandante": "FC Goa", "visitante": "ATK",
        "motivo": "mando trocado na lista da RSSSF (\"Atlético de Kolkata 1-1 FC Goa\"): o ogol dá FC Goa 1-1 Atlético de "
                  "Kolkata e o returno foi em Calcutá (ATK 4-0 FC Goa, 22/11/2015, no Salt Lake Stadium, pela tabela de "
                  "público da Wikipédia)"},
    ("1997/98", "Churchill Brothers", "Mahindra United", "1998-01-08"): {
        "motivo": "a RSSSF e o ogol dão 08/01/1998, o mesmo dia do FC Kochin x Mahindra United (4ª rodada); pela rodada "
                  "(a 9ª, de 25 a 30/01) deve ser 28/01, mas fica a data das duas fontes"},
    # o ano errado na página (30/12/2026): os 2 jogos adiados da 11ª rodada de 2008/09 com "-08" no lugar de "-09"; a
    # ordem dos ids fica a de antes (data_ordem)
    ("2008/09", "Mahindra United", "Dempo", "2008-01-19"): {
        "data": "2009-01-19", "data_ordem": "2008-01-19",
        "motivo": "a RSSSF dá \"19-Jan-08\", mas a temporada começou em 26/09/2008; o worldfootball.net (calendário do "
                  "Mahindra United na I-League 2008/2009) dá 19/01/2009, Mahindra United 3-1 Dempo"},
    ("2008/09", "Mumbai FC", "Mohammedan de Calcutá", "2008-01-20"): {
        "data": "2009-01-20", "data_ordem": "2008-01-20",
        "motivo": "a RSSSF dá \"20-Jan-08\", mas a temporada começou em 26/09/2008 (e os dois clubes subiram para a "
                  "I-League de 2008/09); o worldfootball.net dá 20/01/2009, Mumbai FC 3-0 Mohammedan"},
    ("2025/26", "Inter Kashi", "NorthEast United", "2026-05-02"): {
        "mandante": "NorthEast United", "visitante": "Inter Kashi", "gm": 3, "gv": 2,
        "motivo": "mando trocado no ogol (Inter Kashi 2-3 NorthEast United): o site da ISL (indiansuperleague.com, "
                  "\"Parthib Gogoi's late strike helps NorthEast United edge Inter Kashi\"), o ESPN e a Outlook India dão "
                  "NorthEast United 3-2 Inter Kashi em 02/05/2026, no Indira Gandhi Athletic Stadium, em Guwahati, como "
                  "a matriz de resultados da Wikipédia (30/12/2026)"},
    ("2025/26", "Odisha FC", "Punjab FC", None): {
        "data": "2026-05-16", "data_ordem": None,
        "motivo": "a data do ESPN (Odisha 2-3 Punjab FC, 16/05/2026, no Pandit Jawaharlal Nehru Stadium, em Fatorda) e "
                  "da Outlook India (13ª rodada); o jogo fica no lugar de antes na ordem dos ids (30/12/2026)"},
}
DERROTA_DUPLA: dict[tuple[str, str, str], str] = {
    ("1996/97", "Salgaocar", "Air India"): "abandonado aos 85 minutos com 1-0 para o Salgaocar, quando a torcida invadiu o "
                                           "campo e sete jogadores do Air India se feriram; a federação deu a derrota aos "
                                           "dois (RSSSF: \"awarded as a 0-0 defeat against both teams\")",
}
ANULADOS: dict[tuple[str, str], str] = {}
# D-245 (26/12/2026): jogo da rodada de vários dias (D-228) com o dia dado por outra fonte independente, para o mesmo par
# e placar: (temporada, mandante, visitante, gm, gv) -> (data, fonte). O 1º jogo da NFL (East Bengal 2-1 Mohammedan
# Sporting, 17/12/1996, no Salt Lake Stadium): o artigo da Wikipédia (nfl_1996-97), com a Indian Express de 18/12/1996.
DIA_OUTRA_FONTE: dict[tuple, tuple[str, str]] = {
    ("1996/97", "East Bengal", "Mohammedan de Calcutá", 2, 1): ("1996-12-17", "Wikipédia"),
}
PONTO_DADO: dict[tuple[str, str], tuple[int, str]] = {
    (tp_, c): (1, "o jogo Minerva Punjab x Real Kashmir (fevereiro de 2019, adiado depois do atentado de Pulwama) não foi "
                  "disputado e a AIFF deu 1 ponto a cada um (reunião do comitê da liga de 13/04/2019; a nota da tabela da "
                  "Wikipédia); a tabela da RSSSF não conta o ponto (19 jogos)")
    for tp_, c in (("2018/19 I-League", "Real Kashmir"), ("2018/19 I-League", "Punjab FC"))
}
ARTILHEIRO_RSSSF: dict[str, tuple[str, list[tuple[str, str, int]]]] = {
    "1996/97": ("Topscorer", [("Baichung Bhutia", "JCT", 14)]),
    "1999/00": ("Topscorers", [("Igor Shkvyrin", "Mohun Bagan", 11)]),
    "2000/01": ("Topscorers", [("Jose Barreto", "Mohun Bagan", 14)]),
    "2001/02": ("Topscorers", [("Yakubu Yusif", "Churchill Brothers", 18)]),
    "2002/03": ("Topscorers", [("Yakubu Yusif", "Churchill Brothers", 21)]),
    "2004/05": ("Topscorers", [("MacPherlin Dudu Omagbemi", "Sporting Clube de Goa", 21)]),
    "2005/06": ("Topscorers", [("Ranty Martins Soleye", "Dempo", 13)]),
    # IND1-003: a lista de artilheiros da RSSSF (indiatops.html, 1996/97 a 2002/03) e a Wikipédia en
    "1997/98": ("lista de artilheiros, indiatops: \"1997/98 Raman Vijayan (FC Kochin) 10\"", [("Raman Vijayan", "FC Kochin", 10)]),
}
# D-75 (IND1-003, recado da revisão de 02/01/2027): a 2ª fonte do artilheiro, a caixa da temporada na Wikipédia en
# ("top_goalscorer", com a referência "From the History Book" do the-aiff.com) e a lista de artilheiros da RSSSF
# (indiatops.html, até 2002/03): temporada -> texto. Só entra o artilheiro com a 2ª fonte. 2006/07 fica sem (só a
# Wikipédia dá Okolie, 18; a RSSSF india07 não tem a lista e os autores não chegam a 95% dos gols)
_EN = "Wikipédia en (artigo da temporada: \"top_goalscorer = {}\")"
_TOPS = "a lista de artilheiros da RSSSF (indiatops: \"{}\")"
ARTILHEIRO_CONFERE: dict[str, str] = {
    "1996/97": _EN.format("Bhaichung Bhutia (14 goals)") + " e " + _TOPS.format("Baichung Bhutia (JCT Mills) 14"),
    "1997/98": _EN.format("Raman Vijayan (10 goals)"),
    "1998/99": _EN.format("Philip Mensah (11 goals)") + " e " + _TOPS.format("Philip Mensah (Churchill Brothers) 11"),
    "1999/00": _EN.format("Igor Shkvyrin (11 goals)") + " e " + _TOPS.format("Igor Shkvyrin (Mohun Bagan) 11"),
    "2000/01": _EN.format("José Ramirez Barreto (14 goals)") + " e " + _TOPS.format("Jose Barreto (Mohun Bagan) 14"),
    "2001/02": _EN.format("Yusif Yakubu (18 goals)") + " e " + _TOPS.format("Yakubu Yusif (Churchill Brothers) 18"),
    "2002/03": _EN.format("Yusif Yakubu (21 goals)") + " e " + _TOPS.format("Yakubu Yusif (Churchill Brothers) 21"),
    "2003/04": _EN.format("Cristiano Júnior (15 goals)"),
    "2004/05": _EN.format("Dudu Omagbemi (21 goals)"),
    "2005/06": _EN.format("Ranti Martins (13 goals)"),
    # D-324 (recado 3 da revisão de 02/01/2027): a soma (226 de 226) e a lista com o mesmo número, a tabela de
    # artilheiros do artigo da temporada e a lista "I-League Golden Boot" do artigo I-League (data/coleta/ind-1/wikipedia)
    "2007/08": "Wikipédia en (artigo da temporada: \"top_goalscorer = Odafa Onyeka Okolie\" e a tabela de artilheiros: "
               "\"Odafe Onyeka Okolie\", Churchill Brothers, 22) e a lista \"I-League Golden Boot\" da Wikipédia en (artigo I-League, com a referência "
               "\"From the history books\" do the-aiff.com: Odafa Onyeka Okolie, Churchill Brothers, 22)",
}
TABELA_RSSSF: dict[str, str] = {
    "2014": "a matriz de resultados da Wikipédia dá ATK 0-1 Chennaiyin (14/11/2014); fica o 0-0 da RSSSF, que fecha a "
            "tabela da RSSSF e a da Wikipédia",
    "2016": "a tabela da Wikipédia dá ao Kerala Blasters 12-14 em gols; a da RSSSF (13-15) fecha com os 56 jogos, que batem "
            "com a matriz de resultados da Wikipédia",
    "2019/20 I-League": "a tabela da Wikipédia não tem o NEROCA x Chennai City (2-2), que a RSSSF e a matriz de resultados "
                        "da Wikipédia têm (a tabela da Wikipédia ficou com 15 e 16 jogos nos dois)",
    "2020/21 I-League": "a tabela da Wikipédia dá um gol a mais contra o Real Kashmir (23-18) e um a favor do Aizawl (21-12) "
                        "na segunda fase; as tabelas da RSSSF fecham com os jogos da RSSSF",
    "2020/21 ISL": "a matriz de resultados da Wikipédia dá Mumbai City 1-1 Hyderabad (16/01/2021); fica o 0-0 da RSSSF, que "
                   "fecha a tabela da RSSSF e a da Wikipédia",
    "2023/24": "a tabela da Wikipédia dá ao NorthEast United 28-32 em gols; a da RSSSF (30-34) fecha com os jogos, que batem "
               "com a matriz de resultados da Wikipédia",
}

# Revisão do rebaixamento (30/12/2026): o importar.py só marcava quem tinha "Relegated" na linha da tabela da RSSSF;
# em 2000/01, 2001/02 e 2009/10 a tabela não marca e os rebaixados vêm de outra página. Fica rebaixado só quem a
# página prova, conferido contra a 1ª divisão do ano seguinte (nenhum destes está nela). Ficam sem a marca: 1996/97 e
# 1997/98 (Wikipédia: "relegated = none"; RSSSF india98: "no teams were relegated"), o Aizawl de 2015/16, o Churchill
# Brothers de 2017/18 e o NEROCA de 2020/21 (rebaixados e readmitidos pela AIFF), o ONGC de 2012/13 (sem licença) e o
# Mahindra United de 2009/10 (desistiu).
REBAIXADO: dict = {
    "2000/01": dict.fromkeys(["Air India", "State Bank of Travancore"],
                             "rebaixado (Wikipédia, artigo da temporada: \"Air India and SBT (State Bank Of Travancore) "
                             "were relegated from the National Football League\"; a tabela da RSSSF india01 não marca; "
                             "não está na NFL de 2001/02)"),
    "2001/02": dict.fromkeys(["FC Kochin", "Punjab Police"],
                             "rebaixado (Wikipédia, artigo da temporada: \"Punjab Police and FC Kochin were relegated\"; "
                             "RSSSF india03: \"the teams relegated from the top level 2002 enter, namely FC Kochin and "
                             "Punjab Police\")"),
    "2009/10": dict.fromkeys(["Sporting Clube de Goa", "Shillong Lajong"],
                             "rebaixado: um dos 2 últimos (Wikipédia, artigo da temporada: \"relegated = Sporting Goa, "
                             "Shillong Lajong\", \"R\" no 13º e no 14º; a tabela da RSSSF india2010 não marca; não está na "
                             "I-League de 2010/11)"),
}
# D-319 (recado da revisão de 02/01/2027): sem a marca só o salvo pela ampliação da liga ou por rebaixamento revogado,
# com a nota (IND1-002; o Churchill Brothers de 2017/18 e o NEROCA de 2020/21 também, pela mesma regra)
NAO_REBAIXADO: dict = {
    "2015/16": {"Aizawl FC": "sem a marca de rebaixado: rebaixado (o último, o DSK Shivajians, era isento) e reintegrado "
                             "pela AIFF em 27/09/2016 (RSSSF india2016: \"Aizawl are relegated; however, the AIFF reinstated "
                             "Aizawl on Sep 27\"); rebaixamento revogado",
                "DSK Shivajians": "clube de entrada direta, isento do rebaixamento por três temporadas (RSSSF india2016: "
                                  "\"as direct entry club DSK Shivajians are given immunity from relegation for three "
                                  "seasons\")"},
    "2017/18 I-League": {"Churchill Brothers": "sem a marca de rebaixado: rebaixado e reintegrado pela AIFF depois do "
                                               "recurso (RSSSF india2018: \"Churchill Brothers were readmitted after the "
                                               "season\"; Wikipédia: \"were relegated, but reinstated after the "
                                               "appeal\"); rebaixamento revogado"},
    "2020/21 I-League": {"NEROCA": "sem a marca de rebaixado: o último do grupo do rebaixamento, reintegrado pela AIFF pela "
                                   "pandemia (Wikipédia: \"were relegated, but were reinstated by AIFF after the viewing "
                                   "the situation of the COVID-19 pandemic\"); rebaixamento revogado"},
}

# RC5-670 (recado 3 da revisão de 02/01/2027; D-313, regra comum d): as grafias a uma letra do mesmo jogador no mesmo
# clube e temporada (letra trocada, a mais ou a menos), aplicadas depois da junção automática (importar.grafias). Fica a
# grafia mais usada; no empate, a sem erro de digitação. Ficam separados: a inicial a mais sem prova do nome curto ("S
# Venkatesh"/"Venkatesh", Salgaocar 1998/99; "Shabir Ali"/"T Shabir Ali", SBT 2000/01; "Asif Saheer"/"T Asif Saheer",
# SBT 2004/05; "M Mohammed Rafi"/"Mohammed Rafi", Mahindra 2007/08) e os prenomes diferentes ("Sukhjinder"/"Sukhwinder
# Singh", JCT 2004/05). (temporada, clube, grafia) -> grafia que fica
GRAFIA_UMA_LETRA: dict = {
    ("1997/98", "Air India", "Nitan Shetty"): "Nitin Shetty",
    ("1997/98", "Churchill Brothers", "Chibuzor Nwakama"): "Chibuzor Nwakanma",
    ("1997/98", "Churchill Brothers", "Khasif Jamal"): "Kasif Jamal",
    ("1997/98", "Churchill Brothers", "Khasit Jamal"): "Kasif Jamal",
    ("1997/98", "East Bengal", "Bhaichang Bhutia"): "Bhaichung Bhutia",
    ("1997/98", "Indian Bank", "Amul Raj"): "Amal Raj",
    ("1997/98", "JCT", "Stephen Abarowei"): "Stephan Abarowei",
    ("1997/98", "JCT", "Stephen Abrowei"): "Stephan Abarowei",
    ("1997/98", "Mahindra United", "Khalid Jamal"): "Khalid Jamil",
    ("1997/98", "Salgaocar", "Omolaja Olaleklan"): "Omolaja Olalekan",
    ("1998/99", "Churchill Brothers", "Somazai Shaiza"): "Somatai Shaiza",
    ("1999/00", "East Bengal", "Jackson Egygpong"): "Jackson Egypong",
    ("1999/00", "FC Kochin", "K Naudhad"): "K Naushad",
    ("2000/01", "Churchill Brothers", "Ior Shkvyrin"): "Igor Shkvyrin",
    ("2000/01", "East Bengal", "Omalaja Olalekan"): "Omolaja Olalekan",
    ("2000/01", "Vasco Sports Club", "Kashimov Avazbek"): "Kashimov Awazbek",
    ("2001/02", "FC Kochin", "Kalia Kulothungan"): "Kalia Kulothongan",
    ("2001/02", "Vasco Sports Club", "Rui Wanderly Weis"): "Rui Wanderley Weis",
    ("2002/03", "Indian Bank", "Imran Mohamed"): "Imran Mohammed",
    ("2002/03", "Mahindra United", "Monga Aby Samson"): "Mongba Aby Samson",
    ("2002/03", "Mahindra United", "Odartey Lawswon"): "Odartey Lawson",
    ("2002/03", "Salgaocar", "Sabastiao Endro"): "Sebastiao Endro",
    ("2002/03", "Vasco Sports Club", "Rui Wanderlei Weis"): "Rui Wanderley Weis",
    ("2003/04", "Mahindra United", "Abhiskek Yadav"): "Abhishek Yadav",
    ("2003/04", "Tollygunge Agragami", "Gouranda Datta"): "Gouranga Datta",
    ("2004/05", "Tollygunge Agragami", "Surajit Bose"): "Surojit Bose",
    ("2006/07", "Air India", "Kumar Samson Sing"): "Kumar Samson Singh",
    ("2006/07", "Churchill Brothers", "Odafa Onyeka Okolie"): "Odafe Onyeka Okolie",
    ("2007/08", "JCT", "Eduardo de Silva Escobar"): "Eduardo da Silva Escobar",
    ("2008/09", "Air India", "Emanuel Ovieghara"): "Emmanuel Ovieghara",
    ("2008/09", "Air India", "Singbam Subash Singh"): "Singam Subash Singh",
}
