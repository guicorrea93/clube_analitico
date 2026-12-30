"""Correções e casos especiais da liga indonésia, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura (no texto
  da página, antes de ler_rsssf._formatos): chave (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube", "motivo"}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv", "campo", "motivo"} (nos jogos
  do ogol e, em 2010/11 e 2011/12, nos da matriz da Wikipédia: importar.pelo_site).
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- ARTILHEIRO_RSSSF: o artilheiro que a página da RSSSF publica, no lugar da soma dos gols com autor.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1995/96", 1): ("Date : 6-10-1996 \nStadium : Utama Senayan, Jakarta\nAtt: 50,000 \nTeam :  PSM 0 - Bandung Raya 2\n"
                     "Scorer : Peri Sandria (3'), Rafni Kotari (11')",
                     "[Oct 6, 1996]\nPSM                  0-2 Mastrans Bandung Raya\n  [Peri Sandria 3, Rafni Kotari 11. Att: 50,000]",
                     "a final vem em ficha (\"Team :  PSM 0 - Bandung Raya 2\", \"Scorer : Peri Sandria (3'), Rafni Kotari "
                     "(11')\"), sem a linha do jogo: vira a linha do jogo, com a data, os autores e o público"),
    ("1990/92", 1): ("18/11/1990\nPerkesa Mataram    0-0     Aceh Putra", "[date?]\nPerkesa Mataram    0-0     Aceh Putra",
                     "a 2ª rodada vem com duas datas \"18/11/1990\": na segunda, Perkesa Mataram, Medan Jaya, Aceh Putra, "
                     "Arseto, Semen Padang e Barito Putra jogariam duas vezes no mesmo dia; os jogos da segunda ficam sem a "
                     "data (entre 18/11 e 22/11/1990)"),
    ("2008/09", 1): ("Rigobert Salomon G: Bengondo", "Rigobert Salomon G. Bengondo",
                     "dois-pontos no lugar do ponto no nome do autor"),
    ("1994/95", 1): ("[May 22]\nBarito Putra      vs PSM               1-0 [remaining time]\n", "",
                     "o Barito Putra x PSM abandonado em 21/05/1995 (1-0) e completado em 22/05 (\"remaining time\", 1-0) foi "
                     "jogado de novo em 17/07, em Gresik (2-1): a tabela final da RSSSF só conta o de 17/07 (com o de 22/05, "
                     "o Barito e o PSM ficavam com 33 jogos, e as tabelas dos dois só fecham sem ele)"),
    ("2001", 1): ("Persma         1-1 Pelita \n  [Roland T 85; Matius Warinusa 75]\n  [Persma used 4 substitutes; match apparently "
                  "awarded 1-4 and Persma had\n   3 points deducted]",
                  "Persma         1-1 Pelita         [awarded 1-4: Persma used 4 substitutes; 3 points deducted]\n"
                  "  [Roland T 85; Matius Warinusa 75]",
                  "Persma 1-1 Pelita (17/05/2001): a nota (\"Persma used 4 substitutes; match apparently awarded 1-4\") vem "
                  "depois dos autores e não chegava ao jogo; com o 1-4 dado, as tabelas dos dois fecham com a da RSSSF"),
    ("2007", 1): ("Persita       1-1 Persma\n", "Persita       1-1 Persema\n",
                  "20/10/2007: \"Persma\" (Manado, do grupo leste) no lugar do \"Persema\" (Malang, do grupo oeste): é o único "
                  "Persita x Persema que falta no grupo oeste, e a tabela dos dois fecha com ele"),
    ("2006", 1): ("PSIS          1-1 Arema\n  [Hari Salisburi 85]", "PSIS          1-0 Arema\n  [Hari Salisburi 85]",
                  "PSIS x Arema (22/01/2006): a lista dá 1-1, mas o colchete só tem um gol (Hari Salisburi, do PSIS, aos 85); "
                  "com 1-0, as tabelas do Arema (13-8-5, 39-17) e do PSIS (13-5-8, 33-27) fecham com a da RSSSF e com a da "
                  "Wikipédia"),
    ("1998/99", 1): ("24-2-99\nPersipura    2-1 PSM \nPersema     3-2 PSIS \n", "",
                     "o fim da lista do grupo E repete o Persipura 2-1 PSM de 29/11/1998 e traz o Persema 3-2 PSIS de "
                     "24/02/1999, que é do grupo D e já está lá (a tabela de confrontos do grupo E tem um Persipura x PSM "
                     "só)"),
    ("1998/99", 2): ("11-2-99\nPersma      1-1 PSM \n\n", "",
                     "o Persma 1-1 PSM aparece em 11/02 e em 14/02/1999 (a tabela de confrontos tem um jogo só; fica o de "
                     "14/02, na rodada com os outros jogos)"),
    ("1998/99", 3): ("13-12-98\nPKT         1-1 Persiba \nPSM         1-0 Persipura \n", "13-12-98\nPKT         1-1 Persiba \n",
                     "o PSM 1-0 Persipura aparece em 08/11 e em 13/12/1998 (a tabela de confrontos do grupo E tem um jogo "
                     "só; fica o de 08/11)"),
    ("1998/99", 4): (" 2.Pelita Bakrie    10  6  2  3  14-", " 2.Pelita Bakrie    10  6  2  2  14-",
                     "grupo central: a linha do Pelita Bakrie soma 11 jogos (6-2-3 em 10); os jogos dão 6-2-2, como a tabela "
                     "da Wikipédia, e os pontos (20) também"),
    ("2001", 2): (" 2.PSM (Makassar,Ujungpandang)    3   3  0  1   4-", " 2.PSM (Makassar,Ujungpandang)    3   2  0  1   4-",
                  "segunda fase, grupo B: a linha do PSM soma 4 jogos (3-0-1 em 3); os jogos dão 2-0-1, como a tabela da "
                  "Wikipédia, e os pontos (6) também"),
    ("1999/00", 1): ("Group B  \n 1.Persikota", "Final Table:\n 1.Persikota",
                     "a tabela do grupo Barat (oeste) do \"Final-8\" vem com o título \"Group B\""),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {
    ("2010/11", "PSPS Pekanbaru", "Persiwa Wamena"): {
        "gm": 0, "gv": 3, "campo": None,
        "motivo": "jogo não realizado, dado ao Persiwa por 3-0 (nota da matriz da Wikipédia em inglês: \"awarded to Persiwa "
                  "by a score of 3-0 after PSPS were unable to conduct the match\"; o site da PT Liga Indonesia dá 0-3, "
                  "em 11/04/2011)"},
}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
SEM_DATA_RODADA: dict = {}
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1979/80": "a lista da RSSSF não diz o mando: os dois Sari Bumi Raya x Jayakarta vêm com o Sari Bumi Raya em casa (0-2 em "
               "28/10/1979 e em 20/01/1980) e outros cinco jogos, com o mando trocado; fica o mando da matriz de resultados "
               "da Wikipédia, que bate com a RSSSF nos 169 placares",
    "1990/92": "cinco pares com os dois jogos no mesmo mando na lista da RSSSF (BPD Jateng x Mataram Putra, Bentoel Galatama x "
               "Gresik United, Bontang x Gresik United, Deltras x Mitra Kukar, Gajah Mungkur Muria Tama x Arseto): um "
               "deles deve ter o mando trocado ou ter sido em campo neutro; sem outra fonte, ficam como na RSSSF (a tabela "
               "fecha com os jogos); o Barito Putra joga duas vezes em 24/02/1991 (Pelita Jaya 0-0 e Bandung Raya 0-1): uma "
               "das datas está errada, sem fonte que diga qual",
    "1994/95": "os dois Persib x Bandung Raya vêm com o Persib em casa (1-1 em 08/01/1995 e 0-0 em 25/06/1995): sem outra "
               "fonte, ficam como na RSSSF; a tabela da Wikipédia dá 1 gol a menos contra o PSIR e 1 a menos a favor do "
               "PSIM do que a da RSSSF (que fecha com os jogos, com o PSIM 2-0 PSIR dado, \"awarded 2-0\")",
    "1998/99": "grupo A: o PSP x Persiraja foi dado ao PSP por 3-0 (\"PSP awd Persiraja [awarded 3-0; Persiraja deducted 3 "
               "points]\"); a tabela da RSSSF (igual à da Wikipédia) conta os gols do 3-0, mas põe o jogo como empate (PSP "
               "1-5-4 e 8 pontos, Persiraja 1-4-5): fica o placar dado, e a classificação é a da tabela; o PSM joga duas "
               "vezes em 29/11/1998 (Persipura 2-1 e Persiba 2-1): uma das datas está errada, sem fonte que diga qual",
    "1999/00": "os jogos da RSSSF não fecham a tabela dela em 10 clubes, sempre por 1 gol (a tabela da Wikipédia é igual à da "
               "RSSSF): placares errados na lista, que nenhuma fonte acessível corrige (o ogol não tem os jogos, a Wikipédia "
               "não tem a matriz); ficam os jogos e a tabela da RSSSF",
    "2008/09": "o ogol dá outros placares em 17 jogos, quase todos das duas últimas rodadas (junho de 2009); a RSSSF e a matriz "
               "da Wikipédia batem nos 306 jogos e fecham a tabela: ficam os da RSSSF",
    "2011/12": "a RSSSF só tem a tabela; os jogos são os da matriz da Wikipédia, com a data do site da PT Liga Indonesia (a "
               "mesma do transfermarkt nos 306); Persela Lamongan x Gresik United fica com o 6-1 do site, que fecha a tabela "
               "da RSSSF (a matriz e o transfermarkt dão 6-2); a matriz, o site e o transfermarkt dão Persiwa Wamena 4-1 e "
               "0-0 com o PSAP Sigli, e a tabela da RSSSF tem 1 gol a menos a favor e contra nos dois (59-41 e 32-65): "
               "fica o placar das três fontes, e a classificação é a da RSSSF",
    "2010/11": "a RSSSF só tem a tabela; os jogos são os da matriz da Wikipédia em inglês (195) e os 15 que ela não tem, "
               "pelo site da PT Liga Indonesia (o placar igual ao da matriz em indonésio); a data de todos é a do site; os "
               "210 fecham a tabela da RSSSF nos 15 clubes",
    "2016": "a matriz da Wikipédia dá Persela 3-3 Semen Padang (08/10/2016) e Perseru 2-0 Persiba Balikpapan (06/12/2016); a "
            "RSSSF dá 0-0 e 3-0, que fecham a tabela dela: ficam os da RSSSF",
    "2017": "a tabela da Wikipédia dá 2 gols a mais ao Persija, 2 a mais contra o Persib e 1 a menos contra o Semen Padang do que "
            "a da RSSSF, que fecha com os jogos (a matriz da Wikipédia bate com a RSSSF nos 303 jogos dela)",
    "2023/24": "a tabela da Wikipédia da fase regular dá 1 gol a menos ao Borneo Samarinda e 1 a menos contra o Bhayangkara do "
               "que a da RSSSF, que fecha com os jogos",
    "2025/26": "a matriz da Wikipédia dá PSM 0-2 Malut United (21/12/2025); a RSSSF e o ogol dão 0-1, que fecha a tabela",
}
# o artilheiro publicado pela RSSSF (o de todas as fases, quando a página dá: "Overall Topscorer"), no lugar da soma dos
# gols com autor, que erra onde a grafia do nome muda ("Christián Gonzales", "Cristian Gonzalez") e onde faltam autores:
# temporada -> (o título da linha na RSSSF, [(jogador, clube, gols)])
ARTILHEIRO_RSSSF: dict = {
    "1982/83": ("Topscorers", [("Dede Sulaiman", "Indonesia Muda", 17)]),
    "1993/94": ("Topscorer", [("Ansyari Lubis", "Pelita Jaya", 19)]),
    "1994/95": ("Overall Topscorer", [("Peri Sandria", "Bandung Raya", 34)]),
    "1995/96": ("Overall Topscorer", [("Dejan Gluscevic", "Bandung Raya", 30)]),
    "1996/97": ("Topscorer", [("Jacksen F. Tiago", "Persebaya Surabaya", 26)]),
    "1997/98": ("Topscorer overall", [("Kurniawan Dwi Yulianto", "Pelita Jaya", 20)]),
    "1999/00": ("Overall Topscorer", [("Bambang Pamungkas", "Persija Jakarta", 24)]),
    "2001": ("Overall Topscorer", [("Bako Sadissou", "Barito Putera", 22)]),
    "2002": ("Top Scorer Overall", [("Ilham Jayakesuma", "Persita Tangerang", 26)]),
    "2003": ("Topscorers", [("Oscar Aravena", "PSM Makassar", 31)]),
    "2004": ("Topscorers", [("Ilham Jayakesuma", "Persita Tangerang", 22)]),
    "2005": ("Topscorers", [("Christian Gonzales", "Persik Kediri", 25)]),
    "2007": ("Overall topscorers", [("Christian Gonzales", "Persik Kediri", 32)]),
    "2008/09": ("Topscorers", [("Boaz Salossa", "Persipura Jayapura", 28), ("Cristian Gonzales", "Persib Bandung", 28)]),
}
# D-259 (29/12/2026; aplicada em 30/12/2026): o jogo suspenso e completado depois, do minuto em que parou ("X abd Y
# [abandoned at 1-0 in 57']" e, noutro dia, "X 1-1 Y [remaining 33']"), é um jogo só, com o placar final, a data do
# início e a nota "suspenso em ... e completado em ..."; a ordem e o id seguem a data de antes (a do complemento). Chave
# (temporada, mandante, visitante, data de antes) -> (início, fim; None quando a página não dá o dia). Não entram os
# anulados e jogados de novo ("annulled and replayed", "[replay]"), os sem complemento na página e o "temporarily
# suspended" do mesmo dia (2006, PSS 3-2 Deltras)
SUSPENSO: dict = {
    ("1979/80", "Jayakarta", "Tunas Inti", "1980-01-16"): ("1980-01-15", "1980-01-16"),
    # a página dá "Arseto 1-1 Tunas Inti"; o mando é o da matriz da Wikipédia
    ("1979/80", "Tunas Inti", "Arseto", "1980-01-29"): ("1980-01-28", "1980-01-29"),
    ("1994/95", "BPD Jateng", "Arseto", "1994-12-22"): ("1994-12-21", "1994-12-22"),
    # "abandoned at 1-0 in 63' and finished on Jul 26" (semifinal)
    ("1996/97", "Bandung Raya", "Mitra Kukar", "1997-07-25"): ("1997-07-25", "1997-07-26"),
    ("2001", "Persikabo Bogor", "Semen Padang", "2001-06-15"): ("2001-06-14", "2001-06-15"),
    ("2001", "Persijatim", "PSDS Deli Serdang", "2001-06-15"): ("2001-06-14", "2001-06-15"),
    ("2002", "PSM Makassar", "Persipura Jayapura", "2002-01-25"): ("2002-01-24", "2002-01-25"),
    ("2003", "Persik Kediri", "Arema", "2003-04-27"): ("2003-02-27", "2003-04-27"),
    ("2003", "Persijatim", "Bontang", "2003-03-17"): ("2003-03-16", "2003-03-17"),
    ("2003", "Deltras", "Perseden Denpasar", "2003-05-12"): ("2003-05-11", "2003-05-12"),
    ("2003", "Persijatim", "Persija Jakarta", "2003-05-12"): ("2003-05-11", "2003-05-12"),
    ("2003", "PSPS Pekanbaru", "Arema", "2003-09-15"): ("2003-09-14", "2003-09-15"),
    ("2004", "PSS Sleman", "PSM Makassar", "2004-01-05"): ("2004-01-04", "2004-01-05"),
    # o complemento sob "[date?]": sem o dia
    ("2005", "PSPS Pekanbaru", "PSIS Semarang", None): ("2005-07-03", None),
    ("2006", "Arema", "Persib Bandung", "2006-05-29"): ("2006-05-28", "2006-05-29"),
    ("2007", "Semen Padang", "Persiraja Banda Aceh", "2007-04-09"): ("2007-04-08", "2007-04-09"),
    ("2007", "PSMS Medan", "PSS Sleman", "2007-08-30"): ("2007-08-29", "2007-08-30"),
    ("2007", "Persiba Balikpapan", "Deltras", "2007-04-05"): ("2007-04-04", "2007-04-05"),
    ("2007", "Persiwa Wamena", "Arema", "2008-01-21"): ("2008-01-16", "2008-01-21"),
    # "abandoned at 0-0 at half-time due to rain" e "[Jan 21] ... [second half]" (o jogo vem do ogol, que dá 20/01)
    ("2009/10", "Persebaya Surabaya", "Persema Malang", "2010-01-21"): ("2010-01-20", "2010-01-21"),
    ("2013", "Persita Tangerang", "Gresik United", "2013-03-18"): ("2013-03-17", "2013-03-18"),
    ("2022/23", "PSS Sleman", "Persija Jakarta", "2023-01-08"): ("2022-12-23", "2023-01-08"),
}
