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
    "2002/03": ("Top Scorers", [("Ahmed Itani", "Al-Ahed", 16)]),
    "2003/04": ("Topscorer", [("Mohamed Qassas", "Nejmeh", 21)]),
    "2005/06": ("Topscorer", [("Ali Nassereddine", "Nejmeh", 17)]),
    "2006/07": ("Topscorer", [("Mohammad Ghaddar", "Nejmeh", 15)]),
    "2007/08": ("Topscorer", [("Mohammad Ghaddar", "Nejmeh", 22)]),
}
TABELA_RSSSF: dict = {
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
