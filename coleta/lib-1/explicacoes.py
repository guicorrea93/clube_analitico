"""Correções e casos especiais da liga do Líbano, com a prova de cada um.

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
- JOGOS_EXTRA (pendências de fonte, 30/12/2026): temporada -> [(rodada, data, mandante, visitante, gm, gv, fonte,
  prova)]: os jogos que o ogol não tem, de outras fontes, no fim da temporada (parte2._ogol_regular).
- SEGUNDA_FONTE_ART (D-75, 30/12/2026): temporada -> a 2ª fonte do artilheiro (e a divergência, D-253).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1995/96", 1): ("[Dce 13]\nSafa            1-2 Al-Ansar",
                     "[Dec 13]\nSafa            1-2 Al-Ansar",
                     "7ª rodada: a data do Safa 1-2 Al-Ansar, jogado depois da rodada (2 a 4/11), vem escrita \"[Dce "
                     "13]\" e era lida como autor do jogo de cima: é 13/12/1995"),
    ("1999/00", 2): ("Tanios Merhej (47\"), Didier Tanboura (55')]",
                     "Tanios Merhej (47'), Didier Tanboura (55')]",
                     "autores com aspas duplas no lugar do apóstrofo do minuto (\"(47\\\")\"): o 47º minuto"),
    ("1999/00", 3): ("[Didier Tanboura (56'; 68' - Levon Khatshadorian (70' og)]",
                     "[Didier Tanboura (56'; 68') - Levon Khatshadorian (70' og)]",
                     "autores com o parêntese dos minutos sem fechar (\"(56'; 68' -\"): os dois gols do Didier Tanboura"),
    ("2003/04", 1): ("Salomao Salha 68\n[Oct 26]",
                     "Salomao Salha 68]\n[Oct 26]",
                     "1ª rodada: a linha dos autores de Homenetmen 1-1 Safa não fecha o colchete, e a leitura engolia a data "
                     "seguinte ([Oct 26]): os jogos de 26/10 ficavam com a data de 25/10"),
    ("2007/08", 1): ("Abbas Ahmad Atwi 71pen)\n[Oct 21]",
                     "Abbas Ahmad Atwi 71pen]\n[Oct 21]",
                     "1ª rodada: a linha dos autores de Sahel 0-5 Nijmeh fecha com parêntese no lugar do colchete, e a "
                     "leitura engolia a data seguinte ([Oct 21]): os jogos de 21/10 ficavam com a data de 20/10"),
    ("2012/13", 1): ("[Feb 910]\nAkha'a Ahli      3-0 Racing Beirut",
                     "[Feb 10]\nAkha'a Ahli      3-0 Racing Beirut",
                     "12ª rodada: a segunda data da rodada vem escrita \"[Feb 910]\" (depois de [Feb 9]) e era lida como "
                     "autor do jogo de cima: os 4 jogos ficavam com 09/02; é 10/02/2013"),
    ("1997/98", 1): ("13/12    al-Akha Ahli         v    Safa                 2-1",
                     "13/02    al-Akha Ahli         v    Safa                 2-1",
                     "17ª rodada: a página dá 13/12 ao Akha'a Al-Ahli 2-1 Safa, entre os jogos de 11 e 12/02 e antes da 18ª "
                     "rodada (28/02); em 13/12/1997 (11ª rodada) os dois jogaram outros jogos (Borj 0-0 Akha'a Al-Ahli e "
                     "Tadamon 2-0 Safa): é 13/02/1998"),
    ("2013/14", 1): ("Ansar            1-1 Racing Beirut    [later awarded 0-2?]",
                     "Ansar            1-1 Racing Beirut    [RSSSF: \"later a. 0-2?\"]",
                     "o Ansar 1-1 Racing Beirut tem a nota \"[later awarded 0-2?]\", com a interrogação; a tabela final da "
                     "RSSSF conta o 1-1 (Racing 11-5-6, 38-31; Ansar 7-9-6, 28-23; com o 0-2 seriam 12-4-6 e 7-8-7) e a da "
                     "Wikipédia também conta o empate (Ansar 7-9-6): fica o placar de campo, com a nota"),
    ("1998/99", 1): ("11.Al-Ahly Sidon        22  5  6 10 25-38 22",
                     "11.Al-Ahly Sidon        22  5  7 10 25-38 22",
                     "a tabela final da RSSSF dá ao Al-Ahli de Saida 5 vitórias, 6 empates e 10 derrotas (21, para 22 "
                     "jogos); os 22 jogos da página dão 5-7-10, que fecham os 22 pontos (5x3+7), e a tabela da Wikipédia "
                     "também dá 5-7-10"),
    ("1999/00", 1): ("Toninho Santos (77')\nAkha-Ahly    0-1 Tadamon",
                     "Toninho Santos (77')]\nAkha-Ahly    0-1 Tadamon",
                     "5ª rodada: a linha dos autores de Salam 1-2 Ansar não fecha o colchete, e a leitura engolia o jogo "
                     "seguinte (Akha'a Al-Ahli 0-1 Tadamon); com o colchete a temporada tem os 132 jogos e a tabela fecha"),
    ("2002/03", 1): ("Olympic         awd Bourj         [abandoned at 3-0 in 77' after Bourj\n"
                     "                                   withdrew; result stood]",
                     "Olympic         3-0 Bourj         [abandoned at 3-0 in 77' after Bourj withdrew; result stood]",
                     "14ª rodada: o Olympic 3-0 Bourj abandonado aos 77 minutos (o Bourj abandonou o campo e perdeu 6 "
                     "pontos) vale com o placar de campo (\"result stood\"); a página o marca \"awd\" sem o placar dado, e "
                     "o jogo não era lido; com ele a tabela da fase regular fecha (Olympic Beirut 22 jogos, 39-12; Bourj "
                     "22 jogos, 21-46)"),
    ("2008/09", 1): (" 3.Safa                 20 13  3  4 35-15 40",
                     " 3.Safa                 20 12  4  4 35-15 40",
                     "a tabela final da RSSSF dá ao Safa 13 vitórias e 3 empates com 40 pontos (seriam 42); os jogos da "
                     "página dão 12-4-4, que fecham os 40 pontos, e a tabela da Wikipédia também dá 12-4-4"),
    ("2008/09", 2): (" 4.Al-Ansar             20  9  7  4 25-17 36",
                     " 4.Al-Ansar             20 10  6  4 25-17 36",
                     "a tabela final da RSSSF dá ao Al-Ansar 9 vitórias e 7 empates com 36 pontos (seriam 34); os jogos da "
                     "página dão 10-6-4, que fecham os 36 pontos, e a tabela da Wikipédia também dá 10-6-4"),
    ("2021/22", 1): ("Safa             0-0 Hikma            [abandoned at 0-0 due to heavy rain;\n"
                     "[Mar 11]                               result apparently stood]",
                     "Safa             0-0 Hikma            [abandoned at 0-0 due to heavy rain; result apparently stood]\n"
                     "[Mar 11]",
                     "grupo do rebaixamento, 12ª rodada: a nota do Safa 0-0 Hikma abandonado pela chuva continua na linha "
                     "de baixo, ao lado da data seguinte, e o jogo ficava fora; o resultado foi mantido (\"result "
                     "apparently stood\"), e com ele a tabela do grupo fecha (Sagesse e Safa com 21 jogos)"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
# 2025/26 (a RSSSF e a Wikipédia só têm as tabelas; os jogos da fase regular vêm do ogol, 116 com placar dos 121): o
# ogol tem dois pares com os dois jogos com o mesmo mando e um placar que não fecha a tabela final da fase regular da
# RSSSF. Com as três correções abaixo, os clubes que têm os 21 jogos no ogol (Nejmeh, Al-Ahed, Jwaya, Sagesse, Riyadi
# Al-Abbassieh, Al-Tadamon de Tiro) fecham a tabela em vitórias, empates, derrotas e gols, e os outros ficam com
# diferença só dos 5 jogos que o ogol não tem (TEXTO_TEMPORADA do importar.py)
JOGO_CORRIGE: dict = {
    ("2025/26", "2026-06-24", "Riyadi Al-Abbassieh", "Shabab Al-Sahel"): {
        "mandante": "Shabab Al-Sahel", "visitante": "Riyadi Al-Abbassieh",
        "motivo": "o ogol põe o Riyadi Al-Abbassieh como mandante nos dois jogos do par (0-0 em 13/12/2025 e 3-0 em "
                  "24/06/2026); a tabela da RSSSF dá ao Riyadi 5-5-11 e 16-30 (o ogol, 6-5-10 e 19-27): o 3-0 foi do "
                  "Shabab Al-Sahel, em casa"},
    ("2025/26", "2026-06-25", "Al-Mabarra", "Sagesse"): {
        "mandante": "Sagesse", "visitante": "Al-Mabarra",
        "motivo": "o ogol põe o Al-Mabarra como mandante nos dois jogos do par (2-1 em 14/12/2025 e 4-2 em 25/06/2026); "
                  "a tabela da RSSSF dá ao Sagesse 9-3-9 e 29-27 (o ogol, 8-3-10 e 27-29): o 4-2 foi do Sagesse, em casa"},
    ("2025/26", "2026-02-27", "Al-Tadamon de Tiro", "Jwaya"): {
        "gm": 0, "gv": 1,
        "motivo": "o ogol dá Al-Tadamon de Tiro 1-0 Jwaya; a tabela da RSSSF dá ao Jwaya 11-5-5 e 31-14 e ao Tadamon "
                  "3-8-10 e 12-26 (o ogol, 10-5-6 e 30-15; 4-8-9 e 13-25): o placar está invertido, 0-1"},
    ("2025/26", "2026-12-09", "Al-Tadamon de Tiro", "Sagesse"): {
        "data": None,
        "motivo": "o ogol põe este jogo da 10ª rodada (os outros são de 19 a 21/12/2025) em 09/12/2026, depois do fim "
                  "da temporada (julho de 2026): a data não é conhecida"},
}
# temporadas retomadas no ano seguinte: temporada -> (primeira rodada da retomada, motivo)
RETOMADA: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# D-259 (29/12/2026): o jogo suspenso e completado depois (do minuto em que parou) é um jogo só, com o placar final e a
# data do início: (temporada, mandante, visitante, data do complemento na RSSSF) -> (data do início, detalhe da nota)
SUSPENSO: dict[tuple[str, str, str, str], tuple[str, str]] = {
    ("2022/23", "Al-Ansar de Beirute", "Nejmeh", "2022-12-12"): (
        "2022-12-10", "parado no intervalo com 1-1; o 2º tempo jogado depois, RSSSF: \"abandoned at 1-1 at half-time\" "
                      "e \"second half\""),
}
# o vice da lista de campeões trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
# o artilheiro que a página da RSSSF publica ("Topscorer(s):"), no lugar da soma dos gols com autor: temporada ->
# (rótulo da lista, [(jogador, clube, gols)]); grafia do nome como nas linhas dos jogos ("Walid Dahrou" da lista de
# 1991/92 é o Walid Dahrouj; "Prospar" de 1996/97 é o Peter Prospar)
ARTILHEIRO_RSSSF: dict = {
    "1987/88": ("Top scorers [excluding awarded games]", [("Fouad Saad", "Al-Ansar de Beirute", 6)]),
    "1990/91": ("Topscorer", [("Fadi Alloush", "Al-Ansar de Beirute", 32)]),
    "1991/92": ("Topscorers", [("Walid Dahrouj", "Safa", 20)]),
    "1993/94": ("Topscorer", [("Mahmoud Hammoud", "Nejmeh", 15)]),
    "1995/96": ("Topscorers", [("Assaf Khalifa", "Nejmeh", 18)]),
    "1996/97": ("Topscorer", [("Peter Prospar", "Al-Ansar de Beirute", 22)]),
    "1998/99": ("Topscorers", [("Haytham Zein", "Al-Tadamon de Tiro", 15)]),
    "1999/00": ("Topscorers", [("Saheb Abbas", "Salam Zgharta", 14), ("Toninho Santos", "Al-Ansar de Beirute", 14)]),
    "2000/01": ("Topscorers (sem os gols anulados)", [("Erol McPharlane", "Nejmeh", 21)]),
    "2001/02": ("Topscorers", [("Mahmoud Majid", "Shabab Al-Sahel", 24)]),
    "2003/04": ("Topscorer", [("Mohamed Qassas", "Nejmeh", 21)]),
    "2005/06": ("Topscorer", [("Ali Nassereddine", "Nejmeh", 17)]),
    "2006/07": ("Topscorer", [("Mohammad Ghaddar", "Nejmeh", 15)]),
    "2007/08": ("Topscorer", [("Mohammad Ghaddar", "Nejmeh", 22)]),
}
TABELA_RSSSF: dict = {
    "2002/03/artilheiro": "sem artilheiro (D-75, 30/12/2026): a RSSSF dá Ahmed Itani (Al-Ahed) com 16 e a Wikipédia en "
                          "(lista dos artilheiros e artigo da temporada) dá Sílvio (Olympic Beirut) com 18; a soma dos "
                          "gols com autor cobre só 140 dos 400 gols",
    "1974/75": "a própria RSSSF avisa que os números da tabela \"reported\" não fecham: \"10 more losses than wins; goal "
               "record of bottom-2 clubes cannot be correct (more losses than goals conceded) unless numerous matches "
               "were awarded 0-0 losses against them\"; fica a tabela como publicada",
    "2010/11": "os jogos da matriz da Wikipédia fecham a tabela da RSSSF, menos 1 gol: a RSSSF dá ao Safa 37 gols pró e "
               "ao Shabab Al-Ghazieh 36 contra; a matriz, com o Safa 3-0 Shabab Al-Ghazieh, dá 38 e 37 (a tabela da "
               "Wikipédia também dá 38 e 37); sem terceira fonte, fica a matriz",
    "2011/12": "a matriz da Wikipédia tem 123 dos 132 jogos (sem a data); a tabela da Wikipédia difere da da RSSSF em 8 "
               "clubes, nos gols e, no Al-Ansar, nas vitórias e derrotas; os 9 jogos que faltam não são conhecidos",
    "2020/21": "a matriz da Wikipédia dá Al-Tadamon de Tiro 0-3 Safa (01/11/2020); a RSSSF dá 0-2, que fecha a tabela "
               "dela: fica o 0-2",
}

# Revisão do rebaixamento (30/12/2026): o importar.py só marcava quem tinha "Relegated" na linha da tabela (e não
# quando a nota fala de "playoff"); ficavam de fora o "Relegated: X, Y" depois da tabela e quem caiu na repescagem.
# Fica rebaixado só quem a página prova, conferido contra a 1ª divisão do ano seguinte (nenhum destes está nela).
# Ficam como estão: 2000/01 (temporada anulada, "no relegation"), o Tripoli SC de 2008/09 (desistiu antes da temporada)
# e o de 2004/05 (o Olympic Beirut, que mudou para Trípoli e passou a Tripoli SC, D-318). 1974/75: os dois rebaixados
# ficam com a marca, com a nota da volta (LIB1-002, recado da revisão de 02/01/2027).
REBAIXADO: dict = {
    "1990/91": {"Fityan Saida": "rebaixado pela repescagem do rebaixamento (RSSSF leb91: \"NB: Fityan Saida relegated "
                                "after playoff\"; não está na 1ª divisão de 1991/92)"},
    "1997/98": dict.fromkeys(["Sagesse", "Racing Beirut", "Riyada Wal Adab"],
                             "rebaixado (RSSSF leb98: \"Relegated: Al Hikma, Racing and Al Reyada wa Al Adab.\", depois "
                             "da tabela; não está na 1ª divisão de 1998/99)"),
}
REBAIXADO["1974/75"] = dict.fromkeys(
    ["Riyada Wal Adab", "Salam Zgharta"],
    "rebaixado (RSSSF leb75: \"Relegated\"); a liga parou pela guerra civil e o clube jogou a 1ª divisão na volta, em "
    "1987/88 (RSSSF leb88: \"NB: first league season after 13 years of war\")")
NAO_REBAIXADO: dict = {}
# D-318 (recado da revisão de 02/01/2027, LIB1-001): o nome e a cidade de época do clube (D-29 a, item 1), na observação
# das linhas da classificação: clube -> [(primeira temporada, última, texto)]
NOME_EPOCA: dict = {
    "Tripoli SC": [("1992/93", "1999/00", "nesta temporada: Al-Majd, de Beirute (o Tripoli SC de hoje: renomeado Olympic "
                                          "Beirut em 2001 e levado para Trípoli em 2005; D-318)"),
                   ("2002/03", "2004/05", "nesta temporada: Olympic Beirut, de Beirute (o Tripoli SC de hoje: a vaga "
                                          "vendida a Walid Kamareddine e o clube levado para Trípoli antes de 2005/06; "
                                          "D-318)")],
}
# a data do jogo trocada por outras fontes (LIB1-003, recado da revisão de 02/01/2027): (temporada, data na RSSSF,
# mandante, visitante) -> (data nova, nota); a ordem dos jogos e os ids não mudam (a data de antes fica em "data_ordem").
# A RSSSF dá a data da linha da rodada ("Round 22 [Jun 16]"); o transfermarkt e o Soccerway (int.soccerway.com,
# premier-league-2012-2013/results) dão 02/06/2013 nos três jogos de baixo (os outros três da rodada, em 16/06, como a
# RSSSF). No 0045 e no 0046 o Soccerway dá a data da RSSSF e só o transfermarkt discorda: ficam, com a nota.
_R22 = ("data do transfermarkt e do Soccerway (02/06/2013); a RSSSF põe os seis jogos da 22ª rodada sob \"Round 22 [Jun "
        "16]\", e os outros três foram mesmo em 16/06")
DATA_JOGO: dict = {
    ("2012/13", "2013-06-16", "Racing Beirut", "Al-Tadamon de Tiro"): ("2013-06-02", _R22),
    ("2012/13", "2013-06-16", "Shabab Al-Ghazieh", "Al-Salam de Tiro"): ("2013-06-02", _R22),
    ("2012/13", "2013-06-16", "Tripoli SC", "Al-Ijtimai"): ("2013-06-02", _R22),
    ("2012/13", "2012-12-16", "Tripoli SC", "Al-Akha'a Al-Ahli"): (
        "2012-12-16", "data da RSSSF e do Soccerway; o transfermarkt dá 06/12/2012"),
    ("2012/13", "2012-12-05", "Al-Ansar de Beirute", "Al-Ijtimai"): (
        "2012-12-05", "data da RSSSF e do Soccerway; o transfermarkt dá 07/12/2012"),
}
# grafias do mesmo jogador com prova (LIB1-004; a junção automática, acento, caixa, apóstrofo e hífen, está no
# importar.grafias): (temporada, clube, grafia) -> a grafia que fica
MESMO_JOGADOR: dict = {
    ("2001/02", "Nejmeh", "Eerol McPharlane"): "Erol McPharlane",   # "Eerol": erro de digitação da página (leb02); a
    # lista de artilheiros da RSSSF de 2000/01 e a da Wikipédia en ("Errol McFarlane") dão um Erol, do Nejmeh
}

# Pendências de fonte (30/12/2026): os jogos da fase regular de 2025/26 que o ogol não tem (adiados das rodadas 5 e 6),
# de outras fontes; cada um fecha a linha da tabela da RSSSF (leb2026) dos dois clubes. Entram no fim da temporada (os
# ids dos outros não mudam). Temporada -> [(rodada, data, mandante, visitante, gm, gv, fonte, prova)]
JOGOS_EXTRA: dict = {
    "2025/26": [
        (5, "2025-12-02", "Racing Beirut", "Safa", 1, 6, "Wikipédia",
         "Wikipédia en, 2025–26 Lebanese Premier League (\"Highest scoring\": Racing Beirut 1–6 Safa, 2 December 2025)"),
        (5, "2025-12-02", "Shabab Al-Sahel", "Al-Ansar de Beirute", 1, 1, "footlive",
         "footlive.com (Shabab Sahel Beirut vs Al Ansar Beirut, 2025-12-02, 1-1)"),
        (6, "2025-12-30", "Safa", "Shabab Al-Sahel", 1, 0, "planetsport",
         "livesoccer.planetsport.com (Safa vs Shabab Al Sahel, 2025-12-30, 1-0; o gioscore dá o mesmo placar)"),
        (6, "2025-12-30", "Al-Ansar de Beirute", "Al-Bourj", 4, 1, "planetsport",
         "livesoccer.planetsport.com (Al Ansar vs Bourj, 2025-12-30, 4-1; o totalcorner dá o mesmo placar)"),
    ],
}

# D-75 (30/12/2026): o artilheiro com a 2ª fonte, a lista da Wikipédia en ("List of Lebanese Premier League top
# scorers") e o artigo da temporada; quando o número diverge, fica o da RSSSF ou o da soma dos gols com autor (D-253) e a
# outra fonte vai na nota. 2002/03 sai: a RSSSF dá Ahmed Itani (Al-Ahed) 16 e a Wikipédia, Sílvio (Olympic Beirut) 18, e
# a soma não chega a 95% dos gols (140 de 400).
_LISTA_WIKI = "Wikipédia en (List of Lebanese Premier League top scorers"
SEGUNDA_FONTE_ART: dict = {
    "1987/88": _LISTA_WIKI + "): o mesmo, 6",
    "1990/91": _LISTA_WIKI + "): o mesmo, 32",
    "1991/92": _LISTA_WIKI + "): o mesmo, 20",
    "1993/94": _LISTA_WIKI + "): o mesmo, 15",
    "1995/96": _LISTA_WIKI + "): o mesmo jogador, com 19 (a tabela do artigo da temporada dá 18, como a RSSSF)",
    "1996/97": _LISTA_WIKI + "): o mesmo, 22 (\"Peter Prosper\")",
    "1998/99": _LISTA_WIKI + "): o mesmo, 15 (\"Haitham Zein\"), e a soma dos gols com autor (321 de 321)",
    "1999/00": "Wikipédia en (artigo da temporada): os mesmos dois, 14 cada",
    "2000/01": _LISTA_WIKI + "): \"Errol McFarlane (Nejmeh) then led with 21, but the entire season was later "
               "annulled\" (sem o título de artilheiro)",
    "2001/02": _LISTA_WIKI + "): 24 do Shabab Al-Sahel, com o nome \"Haidar Mahmoud\" (o artigo da temporada dá "
               "\"Mahmoud Majeed\"); e a soma dos gols com autor (525 de 525)",
    "2003/04": _LISTA_WIKI + " e artigo da temporada): o mesmo jogador, com 22; fica o 21 da RSSSF, o da soma dos gols "
               "com autor (379 de 379; D-253)",
    "2004/05": _LISTA_WIKI + "): o mesmo jogador, com 21 (o artigo da temporada dá 20); fica a soma (D-253)",
    "2005/06": _LISTA_WIKI + "): o mesmo, 17 (\"Ali Nasseredine\")",
    "2006/07": _LISTA_WIKI + "): o mesmo, 15",
    "2007/08": _LISTA_WIKI + "): o mesmo, 22",
}

# RC5-669 (recado 3 da revisão de 02/01/2027; D-313, regra comum d): as grafias a uma letra do mesmo jogador no mesmo
# clube e temporada (letra trocada, dobrada ou a menos; Ahmad/Ahmed, Haidar/Haydar, Chahoud/Shahoud: o mesmo nome em
# transliterações diferentes), aplicadas depois da junção automática (importar.grafias). Fica a grafia mais usada; no
# empate, a da temporada vizinha no mesmo clube ou a sem erro de digitação. Ficam separados: "Al-Hawila"/"Ali Hawila"
# (Al-Tadamon 1999/00: o nome curto, com o artigo, sem prova), e os prenomes diferentes: "Florian"/"Florin
# Nistoroschi" (Sagesse 1999/00), "Bassem"/"Qassem Daher" (Al-Tadamon 2004/05), "Salah"/"Saleh Sadir" (Al-Ansar
# 2005/06). (temporada, clube, grafia) -> grafia que fica
GRAFIA_UMA_LETRA: dict = {
    ("1998/99", "Al-Ahed", "Ahmad Itani"): "Ahmed Itani",   # (1999/00 a 2004/05, o mesmo clube: "Ahmed Itani")
    ("1998/99", "Al-Ahed", "Ma'moun Diop"): "Ma'amoun Diop",
    ("1998/99", "Al-Ahed", "Moussa Bedyan"): "Moussa Bedian",
    ("1998/99", "Al-Akha'a Al-Ahli", "Zaher al-Andari"): "Zaher al-Indari",
    ("1998/99", "Al-Ansar de Beirute", "Ahmad Saqsouq"): "Ahmed Saqsouq",
    ("1998/99", "Al-Ansar de Beirute", "Leith Hussein"): "Laith Hussein",
    ("1998/99", "Al-Tadamon de Tiro", "Haidar Najm"): "Haydar Najm",
    ("1998/99", "Homenmen de Beirute", "Vatché Bagdasarian"): "Vatché Bagdsarian",
    ("1998/99", "Shabab Al-Sahel", "Hassan Nashabeh"): "Hassan Nashabé",
    ("1999/00", "Al-Ahed", "Abou Al-Ainain Al-Ashmawi"): "Abou Al-Aynain Al-Ashmawi",
    ("1999/00", "Al-Tadamon de Tiro", "Nabiouh Torai"): "Nabiou Torai",
    ("1999/00", "Al-Tadamon de Tiro", "Rida Antar"): "Ridha Antar",
    ("1999/00", "Homenetmen de Beirute", "Didier Tandoura"): "Didier Tanboura",
    ("1999/00", "Homenetmen de Beirute", "Mhair Barbarian"): "Mheir Barbarian",   # (2000/01: "Mheir")
    ("1999/00", "Salam Zgharta", "Rahih Othman"): "Rabih Othman",
    ("2000/01", "Al-Ansar de Beirute", "Fadi Ghosson"): "Fadi Ghoson",
    ("2000/01", "Salam Zgharta", "Sha'bane Hamade"): "Sha'abane Hamade",
    ("2000/01", "Shabab Al-Sahel", "Ghassan Showeikh"): "Ghassan Showaikh",
    ("2001/02", "Al-Ahed", "Yooussouf Al-Jawhari"): "Youssouf Al-Jawhari",
    ("2001/02", "Al-Bourj", "Darlington Chigodze"): "Darlington Chigoze",
    ("2001/02", "Al-Bourj", "Kalil Watfa"): "Khalil Watfa",
    ("2001/02", "Nejmeh", "Abbas Atawi"): "Abbas Atwi",
    ("2001/02", "Nejmeh", "Moussa Jojeij"): "Moussa Hojeij",
    ("2001/02", "Safa", "Marius Pienick"): "Marius Pietnick",
    ("2001/02", "Salam Zgharta", "Moussa Boubakar"): "Moussa Boubacar",
    ("2003/04", "Al-Ahed", "Ahmad Itani"): "Ahmed Itani",
    ("2003/04", "Al-Ahed", "Ahmad Trad"): "Ahmed Trad",   # (2002/03 e 2004/05, o mesmo clube: "Ahmed Trad")
    ("2003/04", "Al-Ahed", "Mahmoud Chahoud"): "Mahmoud Shahoud",
    ("2003/04", "Al-Ansar de Beirute", "Fadi Ghoson"): "Fadi Ghosson",
    ("2003/04", "Al-Ansar de Beirute", "Fadi Ghossen"): "Fadi Ghosson",
    ("2003/04", "Al-Mabarra", "Ali Ahmad"): "Ali Ahmed",
    ("2003/04", "Al-Tadamon de Tiro", "Kassem Daher"): "Qassem Daher",   # (2004/05, o mesmo clube: "Qassem Daher")
    ("2003/04", "Homenetmen de Beirute", "Artur Kkosherian"): "Artur Kosherian",
    ("2003/04", "Homenmen de Beirute", "Daniel al Ahwar"): "Daniel Al-A'awar",
    ("2003/04", "Homenmen de Beirute", "Kaghik Simonian"): "Gaghik Simonian",   # (1999/00 e 2001/02: "Gaghik")
    ("2003/04", "Nejmeh", "Ali Nasereddine"): "Ali Nassereddine",
    ("2003/04", "Nejmeh", "Ali Naserreddine"): "Ali Nassereddine",
    ("2003/04", "Sagesse", "Paul Roustom"): "Paul Rustom",
    ("2003/04", "Shabab Al-Sahel", "Hussein Baallout"): "Hussein Ballout",
    ("2003/04", "Tripoli SC", "Pierre Eissa"): "Pierre Issa",
    ("2004/05", "Al-Ahed", "Oussama Haydar"): "Ousama Haydar",
    ("2004/05", "Al-Rayyan de Sarafand", "Issam Qosaybani"): "Issam Qossaybani",
    ("2004/05", "Nejmeh", "Abbas Awi"): "Abbas Atwi",
    ("2004/05", "Nejmeh", "Ali Wasser Mohamed"): "Ali Wassef Mohamed",
    ("2004/05", "Safa", "Gassan Showaikh"): "Ghassan Showaikh",
    ("2004/05", "Safa", "Salomaro Salha"): "Salomao Salha",
    ("2004/05", "Shabab Al-Sahel", "Abdulrhman Bella"): "Abdulrahman Bella",
    ("2005/06", "Al-Ansar de Beirute", "Hawwar Mohamad"): "Hawwar Mohammad",
    ("2005/06", "Al-Ansar de Beirute", "Mahmoud Chahoud"): "Mahmoud Shahoud",
    ("2005/06", "Nejmeh", "Ali Nassreddine"): "Ali Nassereddine",   # (com ele a soma dá 17, o artilheiro da RSSSF)
    ("2006/07", "Safa", "Ramez Dyoub"): "Ramez Dayoub",
    ("2006/07", "Tripoli SC", "Mohammad Tahhan"): "Mohammad Tahan",   # (2007/08, o mesmo clube: "Mohammad Tahan")
}
