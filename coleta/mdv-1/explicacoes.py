"""Correções e casos especiais da liga das Maldivas, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- JOGO_CORRIGE: jogos do ogol com o mando, o placar ou a data errados: chave (temporada, data no ogol, mandante e
  visitante no ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- VICE: o vice que não sai da tabela: temporada -> (vice, motivo).
- PUNICAO: os pontos tirados na tabela, com o motivo: (temporada, clube) -> motivo.
- ARTILHEIRO_CONFERE: as edições em que o artilheiro da soma dos gols com autor (95% ou mais) fica, porque outra fonte
  (não a mesma de onde vêm os autores) confirma o nome (D-75; o número é o da soma, D-253): temporada -> a outra fonte. ARTILHEIRO_FORA: as que saem, com o
  motivo (conferência de 30/12/2026).
- REBAIXADO: quem caiu e a tabela da liga não marca (a queda está na repescagem, numa nota da página ou na Wikipédia),
  com a prova (conferência do rebaixamento, 30/12/2026): (temporada, clube) -> nota. Conferido contra a edição seguinte
  do pacote (nenhum deles joga a seguinte). De 2000 a 2007 a liga saía da Malé League e dos torneios dos atóis, e os
  "Relegated" das páginas são da Malé League; em 2009 e 2011 a repescagem não rebaixou ninguém ("top-4 qualified for
  Dhivehi League 2010"; "all clubs remain at former level"), em 2016 o Victory ficou ("both remain at former
  level"), em 2017 e 2018 a liga saía da Malé League e do Minivan Championship (o Valencia caiu na Malé League de
  2018), em 2020/21 não houve queda ("no relegation", Wikipédia) e em 2023 ninguém caiu (o Valencia e o Green
  Streets, que abandonaram, jogam a 2025/26).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {}
OGOL_CORRIGE: dict = {}
JOGO_CORRIGE: dict = {
    ("2025/26", "2025-12-11", "Maziya", "Club Green Streets"): {
        "mandante": "Club Green Streets", "visitante": "Maziya", "gm": 1, "gv": 2,
        "motivo": "o ogol dá o Maziya como mandante nos dois jogos do par (9-0 em 25/10 e 2-1 em 11/12); a tabela de "
                  "confrontos da RSSSF (Green Streets 1-2 Maziya) e a caixa de jogo da Wikipédia de 11/12 dão o Green "
                  "Streets como mandante deste jogo"},
    ("2025/26", "2026-02-05", "New Radiant", "Club Green Streets"): {
        "gm": 2, "gv": 0, "awd": True,
        "motivo": "o ogol dá 3-0; o Green Streets não se apresentou na última rodada e perdeu por W.O., 2-0 (o artigo do "
                  "clube na Wikipédia: \"failed to fulfill their fixture against New Radiant, resulting in a 2-0 forfeit "
                  "loss\"; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 2-0, e a tabela da RSSSF "
                  "fecha com ele)"},
    ("2025/26", "2026-02-06", "Maziya", "Odi Sports Club"): {
        "gm": 1, "gv": 0,
        "motivo": "o ogol dá 2-0; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 1-0, e a tabela da "
                  "RSSSF fecha com ele"},
    ("2025/26", "2025-10-02", "Odi Sports Club", "Victory Sports Club"): {
        "gm": 3, "gv": 2,
        "motivo": "o ogol dá 3-1; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia (com os 5 autores) dão "
                  "3-2, e a tabela da RSSSF fecha com ele"},
}
# rodadas em que a data da RSSSF está errada e vale a da caixa de jogo da Wikipédia (o mesmo par e o mesmo placar):
# temporada -> (da rodada, até a rodada, motivo)
DATA_CAIXA: dict = {
    "2015": (3, 6, "as datas da RSSSF das rodadas 3 a 6 estão uma ou duas rodadas atrasadas: a rodada 3 da RSSSF tem as "
                   "datas da rodada 5 das caixas (21 a 24/06), e a rodada 6 fica de 12 a 16/07; as caixas de jogo da "
                   "Wikipédia dão a data de cada jogo com o relatório do jogo (Sun Online e Maldives Soccer), de 18/05 a "
                   "01/07, na ordem das rodadas, e a rodada 7 das duas fontes começa em 17/10"),
}
TABELA_RSSSF: dict = {
    "2014": "a tabela da Wikipédia dá ao Victory Sports Club 8-2-9 (26 pontos) na classificação final, com os mesmos 30-33 "
            "gols; a da RSSSF, 7-2-10 (23 pontos), que fecha com os jogos dela; ficam os da RSSSF (a ordem dos 6 do "
            "playoff do título é a mesma nas duas). As caixas de jogo da Wikipédia (\"footballbox\", lidas desde "
            "30/12/2026) casam com 70 dos 71 jogos da RSSSF com o mesmo placar e dão ao Victory os mesmos resultados da "
            "RSSSF; a única diferença é o Mahibadhoo SC x Victory de 31/07 (1-3 na RSSSF, 2-3 na caixa), que não muda a "
            "campanha do Victory",
    "2016": "a matriz da Wikipédia dá um New Radiant 1-2 TC Sports Club que a RSSSF não tem (os três jogos do par na RSSSF: "
            "TC 2-0 New Radiant e mais dois, que casam com a matriz); a tabela da RSSSF fecha com os jogos dela e é igual "
            "à da Wikipédia: fica a RSSSF",
    "2018": "o ogol só tem 34 dos 73 jogos (e dá o Maziya x B. Fehendhoo e o Club Eagles x Nilandhoo SC com o mando "
            "trocado); as caixas da Wikipédia dão outro placar em 4 jogos (Club Eagles 2-2 Maziya em 29/06, 3-2 na caixa; "
            "B. Fehendhoo 0-3 TC Sports Club em 04/07, 3-0 na caixa; Maziya 0-1 New Radiant em 09/07, 1-0 na caixa; TC "
            "Sports Club 3-4 Club Eagles em 30/11, 4-4 na caixa). O Soccerway (int.soccerway.com, os 73 jogos, lidos em "
            "02/01/2027) dá os placares da RSSSF nos três primeiros (o 0-3 e o 0-1 com o mando trocado, o mesmo resultado): "
            "ficam os da RSSSF. O TC Sports Club x Club Eagles de 30/11 foi 4-4 (D-315: o relatório do raajje.mv de 01/12, "
            "raajje.mv/45571, ligado na caixa, \"TC took the shield after tying 4-4 in the last match with Club Eagles\", "
            "com \"Maziya received second place with 38 points and Eagles received third with 36\"; o Soccerway 4-4; a "
            "lista de vices da Wikipédia dá o Maziya): a RSSSF dá 3-4, e a tabela dela (TC Sports Club 13-0-3, 52-12, 39; "
            "Club Eagles 12-2-2, 62-12, 38, 2º) conta esse 3-4; a classificação fica com o 4-4 (TC Sports Club 13-1-2, "
            "53-12, 40; Club Eagles 11-3-2, 62-13, 36, 3º; vice Maziya) e a tabela publicada, como a RSSSF dá",
    "2019/20/soccerway": "o Soccerway (int.soccerway.com, lido em 02/01/2027; cópia em data/coleta/mdv-1/soccerway/) dá "
                         "os 87 jogos: 81 iguais; o Green Streets x Victory dado (awarded) com 3-0 (a RSSSF 2-0), 3 dos jogos "
                         "dados ao adversário do Victory com outra data e 2 com o mando trocado: fica a RSSSF",
    "2023": "o ogol dá Club Eagles 0-0 Maziya (19/12) e a RSSSF 0-1, que fecha a tabela dela e a da Wikipédia: fica a "
            "RSSSF (o Sidibari, sidibari.com/?p=6948, confirma a vitória: \"Maziya defeated Eagles on December 19, 2023, "
            "to secure the title on the final day of the season\"; o Soccerway também dá Maziya 1-0 Club Eagles, lido em "
            "02/01/2027); os 8 jogos dados dos que desistiram (Club Valencia e Club Green Streets) ficam sem data (\"not "
            "played\")",
    "2025/26": "a matriz da Wikipédia repete a tabela de confrontos da RSSSF, menos 4 casas com outro placar (Buru Sports "
               "Club x TC Sports Club 3-0, Club Green Streets x Club Eagles 2-3, Club Valencia x Club Eagles 0-3 e TC "
               "Sports Club x New Radiant 5-0), que nenhum jogo do par tem no ogol, nas caixas de jogo e na tabela de "
               "confrontos da RSSSF (que fecha a tabela dela): erros da matriz",
}
# placares da lista da RSSSF corrigidos com a prova (decisões do Guilherme): (temporada, data, mandante, visitante) ->
# {"gm", "gv", "motivo"}; a tabela da RSSSF que conta o placar antigo vai corrigida na classificação (TABELA_CORRIGE)
PLACAR_CORRIGE: dict = {
    ("2018", "2018-11-30", "TC Sports Club", "Club Eagles"): {
        "gm": 4, "gv": 4,
        "motivo": "D-315: 4-4 pelo relatório do raajje.mv de 01/12/2018 (raajje.mv/45571, \"tying 4-4 in the last match "
                  "with Club Eagles\", gol a gol), pelo Soccerway e pela caixa de jogo da Wikipédia; RSSSF: 3-4"},
}
# a tabela final da RSSSF com os números do placar corrigido (PLACAR_CORRIGE), só na classificação e na conferência;
# a tabela publicada fica como a RSSSF dá: temporada -> {clube: {campo: valor}}; a ordem sai de novo pelos pontos
TABELA_CORRIGE: dict = {
    "2018": {"TC Sports Club": {"e": 1, "d": 2, "gp": 53, "pontos": 40},
             "Club Eagles": {"v": 11, "e": 3, "gc": 13, "pontos": 36}},
}
# o mando da lista da RSSSF trocado, com a prova (MDV1-003): (temporada, data, mandante e visitante da RSSSF) -> motivo.
# Todos os jogos no Estádio Nacional de Malé (o mando é só de nome)
_MANDO_2023 = ("mando pelo ogol e pelo Soccerway (as duas fontes dão o outro clube como mandante; a RSSSF, este; todos "
               "os jogos no Estádio Nacional de Malé, o mando é só de nome)")
MANDO_TROCA: dict = {
    ("2023", "2023-08-09", "Buru Sports Club", "Super United Sports"): _MANDO_2023,
    ("2023", "2023-08-23", "Super United Sports", "Maziya"): _MANDO_2023,
    ("2023", "2023-08-23", "Buru Sports Club", "Club Eagles"): _MANDO_2023,
    ("2023", "2023-08-24", "United Victory", "TC Sports Club"): _MANDO_2023,
    ("2023", "2023-08-28", "Club Green Streets", "Club Eagles"): _MANDO_2023,
    ("2023", "2023-11-16", "United Victory", "Club Eagles"): _MANDO_2023,
    ("2023", "2023-11-19", "TC Sports Club", "Club Eagles"): _MANDO_2023,
    ("2023", "2023-11-19", "United Victory", "Maziya"): _MANDO_2023,
    ("2023", "2023-12-05", "Buru Sports Club", "Maziya"): _MANDO_2023,
}
VICE: dict = {}
PUNICAO: dict = {}

REBAIXADO: dict = {
    ("2008", "Vyansa"):
        "rebaixado na repescagem (RSSSF, \"Promotion/Relegation Tournament\": \"4.Vyansa 3 0 1 2 2- 4 1 Relegated\"); "
        "não joga a 2009",
    ("2010", "Thoddoo FC"):
        "rebaixado pela Wikipédia (artigo da temporada: \"relegated = Thoddoo FC\"); não joga a 2011 (a RSSSF de 2011 "
        "tem o Club Eagles, que subiu da 2ª divisão, no lugar)",
    ("2012", "Vyansa"):
        "rebaixado na repescagem (RSSSF, \"Promotion/Relegation Playoff\": \"3.Vyansa 3 1 0 2 6- 8 3 Relegated\"; a "
        "Wikipédia também); não joga a 2013",
    ("2013", "VB Addu FC"):
        "rebaixado na repescagem (RSSSF, \"Promotion/Relegation Playoff\": \"3.VB Addu 3 1 1 1 7- 6 4 Relegated\"; a "
        "Wikipédia também); não joga a 2014",
    ("2014", "Club All Youth Linkage"):
        "rebaixado na repescagem (RSSSF, \"Promotion/Relegation Playoff\": \"3.All Youth Linkage 3 1 1 1 16- 5 4 "
        "Relegated\"; a Wikipédia também); não joga a 2015",
    ("2015", "Mahibadhoo SC"):
        "rebaixado (RSSSF: \"Mahidbadhoo SC were relegated and United Victory promoted; BG Sports remained at the top "
        "level\"; a Wikipédia também); não joga a 2016",
    ("2019/20", "Victory Sports Club"):
        "excluído (RSSSF: \"Victory excluded after multiple forfeits\") e rebaixado pela Wikipédia (\"Since New Radiant "
        "Sports Club and Victory Sports Club both teams are suspended, they are relegated to the Second Division\", "
        "fonte raajje.mv de 15/02/2020); não joga a 2020/21",
    ("2022", "Da Grande SC"):
        "rebaixado na repescagem (RSSSF, \"Promotion/Relegation Playoff\": \"4.Da Grande SC 3 0 1 2 3- 7 1 "
        "Relegated\"; a Wikipédia também); não joga a 2023",
    ("2025/26", "Club Green Streets"):
        "rebaixado na repescagem (RSSSF, \"Promotion/Relegation Playoff\", de 8 a 25/06/2026: \"5.Club Green Streets "
        "5 0 2 3 5-15 2 Relegated\"; a Wikipédia também)",
}

ARTILHEIRO_CONFERE: dict = {
    "2009": "o nome confere com a Wikipédia (artigo da Dhivehi Premier League, \"Leading scorers by season, before "
            "2015\": Ali Ashfaq, 26 gols); fica o número da soma (D-253)",
    "2025/26": "o transfermarkt (lista de artilheiros da MLD1 2025/26, baixada em 02/01/2027: \"Sergio Mendi\", 1º com 12 "
               "gols) e a Wikipédia (a tabela \"Top scorers\" do artigo da temporada, 12) conferem o Sergio Mendigutxia "
               "(Maziya); a Wikipédia também dá 12 ao Mohamed Naim (Buru Sports Club, 12 na soma) e ao Ali Fasir (New "
               "Radiant, 10 na soma), que o transfermarkt não dá com 12: fonte única (a soma vem das caixas de jogo da "
               "mesma Wikipédia e não conta como 2ª fonte), ficam de fora (D-75, D-324)",
}
# as edições em que só parte dos artilheiros da soma tem a segunda fonte: temporada -> os nomes que ficam
ARTILHEIRO_SO: dict = {"2025/26": {"Sergio Mendigutxia"}}
ARTILHEIRO_FORA: dict = {
    "2001": "o artilheiro da soma dos gols com autor (Fidadi Mohamed, Victory, 9; a lista \"Leading Scorers (Dhivehi "
            "League)\" da mesma página da RSSSF também) fica de fora: a Wikipédia dá o Ali Shiham, sem o número e sem "
            "fonte (D-75)",
    "2002": "o artilheiro da soma dos gols com autor (Segno Rafael, Victory, 23; a lista da mesma página da RSSSF "
            "também) fica de fora: a Wikipédia dá o Ali Shiham, sem o número e sem fonte (D-75)",
    "2007": "o artilheiro da soma dos gols com autor (Fazeel, VB Addu FC, 11; 130 dos 133 gols com autor) fica de "
            "fora: nenhuma outra fonte dá o artilheiro (D-75)",
    "2014": "sem artilheiro: a soma dos gols com autor das caixas da Wikipédia (248 dos 252) e a lista da Wikipédia "
            "(\"Leading scorers by season, before 2015\") dão o Assadhulla Abdulla (Maziya) com 22, mas as duas são da "
            "Wikipédia (D-75: falta uma segunda fonte)",
    "2023": "o artilheiro da soma dos gols com autor (Ahmed Rizuvan, Club Eagles, 22; as caixas da Wikipédia) fica de "
            "fora: a outra fonte que o dá é a própria Wikipédia (23 gols no artigo da temporada e no da liga; D-75)",
}

# duas grafias do mesmo jogador no mesmo clube e na mesma temporada (regra comum (d), 02/01/2027: letra trocada ou a
# mais, espaço, acento, apóstrofo; a grafia que fica é a de mais gols, ou a da fonte mais completa):
# (temporada, clube, grafia) -> (a que fica, motivo). Ficam separados, na dúvida: 2001 Ibrahim Fareed e Ibrahim Fazeel
# (VB Addu), Ibrahim Shiyam e Ibrahim Shiyaz (Victory); 2007 Fazeel e Ibrahim Fazeel (VB Addu, o nome curto sem prova);
# 2008 Ashad Ali e Assad Ali (Victory); 2014 Ahmed Rasheed e Ibrahim Mubeen Ahmed Rasheed (Club Eagles); 2015 Nafiu e Ali
# Nafiu (TC Sports Club); 2017 Angel Carrasco Muñoz e Ángel Carrascosa Muñoz (AA. Maalhos, outro sobrenome) e Ali Aisham
# e Ali Haisham (GDH. Thinadhoo); 2023 Ibrahim Hameed e Ibrahim Haseeb (Club Green Streets)
_L = "a mesma pessoa, com uma letra trocada ou a mais na fonte"
GRAFIA_AUTOR: dict = {
    ("2001", "VB Addu FC", "Hassan Thaufeeg"): ("Hassan Thaufeeq", _L),
    ("2001", "Victory Sports Club", "Fridayb Grebni"): ("Friday Grebni", _L),
    ("2002", "Hurriyya SC", "Irahim Saqib"): ("Ibrahim Saqib", _L),
    ("2002", "VB Addu FC", "Adam Abdul Latheef"): ("Adam Abdul Lathif", _L),
    ("2004", "Hurriyya SC", "E.E.Efeanyi"): ("E.E. Efeanyi", "a mesma pessoa, sem o espaço"),
    ("2004", "New Radiant", "Boykov Simeonov"): ("Boykov Simeunov", _L),
    ("2004", "Victory Sports Club", "Oronji O.Patrick"): ("Oronji O. Patrick", "a mesma pessoa, sem o espaço"),
    ("2007", "New Radiant", "Ashfaag"): ("Ashfaaq", _L),
    ("2008", "Club Valencia", "Mukhuthar Naseer"): ("Mukhthar Naseer", _L),
    ("2008", "VB Addu FC", "Peter Ogbodogbo Onome Peter"): ("Peter Ogbodogbo Onome", "a mesma pessoa, com o prenome repetido"),
    ("2009", "Club All Youth Linkage", "Ahmed Lateef"): ("Ahmed Latheef", _L),
    ("2009", "Club All Youth Linkage", "Mohamid Fasir"): ("Mohamed Fasir", _L),
    ("2009", "Club Valencia", "Ahmed Toriq"): ("Ahmed Thoriq", _L),
    ("2009", "VB Addu FC", "Abu Demsond Mansaray"): ("Abu Desmond Mansaray", _L),
    ("2009", "Victory Sports Club", "Ismael Easa"): ("Ismail Easa", _L),
    ("2012", "Maziya", "Asadhulla Abdhulla"): ("Assadhulla Abdulla", _L),
    ("2014", "Club Eagles", "Ahmed Imaz"): ("Ahmed Imaaz", _L),
    ("2014", "Club Eagles", "Yasfaad Habeeb"): ("Yasfaadh Habeeb", _L),
    ("2014", "Mahibadhoo SC", "Ismail Naseer"): ("Ismail Nazeer", _L),
    ("2014", "Victory Sports Club", "Hissain Shimaz"): ("Hussain Shimaz", _L),
    ("2015", "Club Eagles", "Ahmed Rizuwan"): ("Ahmed Rizuvan", _L),
    ("2015", "TC Sports Club", "Rafael Betim Mart"): ("Rafael Betim Marti", "a mesma pessoa, com o sobrenome cortado"),
    ("2017", "GDH. Thinadhoo", "Alexander Hernandez Avila"):
        ("Jose Alexander Hernandez Avila", "a mesma pessoa, sem o primeiro nome (os outros três iguais, no mesmo clube)"),
    ("2023", "Buru Sports Club", "Mohamed Tashmeen"): ("Mohamed Thashmeen", _L),
    ("2023", "Club Green Streets", "Ibrahim Hamid"): ("Ibrahim Hameed", _L),
    ("2025/26", "Club Eagles", "Ibrahim Lebe"): ("Ibrahim Lebbie", _L),
    ("2025/26", "Club Green Streets", "Obaida Kadhim Ahmed"): ("Obaida Kadhum Ahmed", _L),
    ("2025/26", "Club Green Streets", "Obaida Kadum Ahmed"): ("Obaida Kadhum Ahmed", _L),
    ("2025/26", "Odi Sports Club", "AMuzdhan Hassan"): ("Muzdhan Hassan", _L),
    ("2025/26", "United Victory", "Ish Aafu Mohamed Firag"): ("Ish'aaf Mohamed Firaag", "a mesma pessoa, sem o apóstrofo"),
    ("2025/26", "Victory Sports Club", "Abdhulla Midhuhath Fahmy"): ("Abdulla Midhuhath Fahmy", _L),
    ("2025/26", "Victory Sports Club", "Safraz Ibrahim"): ("Shafraz Ibrahim", _L),
}

# a cidade de cada época do clube que mudou de ilha (D-29 a, regra comum (g)): clube -> [(de, até, cidade, prova)], na
# observação das linhas da classificação dessas temporadas
CIDADE_EPOCA: dict = {
    "Thoddoo FC": [(2008, 2009, "Kalhaidhoo (atol Laamu)",
                    "como Kalhaidhoo ZJ; a RSSSF de 2010: \"Kalhaidhoo ZJ were renamed Thoddoo FC\", e a Wikipédia dá o "
                    "apelido \"Kalhaidhoo ZJ\" ao Thoddoo FC: o mesmo clube, D-29 a; em 2010, Thoddoo (atol Alif Alif)")],
}
