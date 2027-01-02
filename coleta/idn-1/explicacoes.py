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
- SUSPENSO: D-259, o jogo suspenso e completado depois.
- 2º parecer da revisão (30/12/2026): REBAIXADOS e NAO_REBAIXADO (os rebaixados que a tabela não marca e os anulados,
  D-290), RSSSF_CORRIGE (placares, pênaltis e datas da RSSSF corrigidos com prova e o jogo que faltava), NOME_JOGADOR (as
  grafias do mesmo jogador) e ARTILHEIRO_FONTE_NOVA (os artilheiros da Wikipédia en que o transfermarkt confirma; na
  Galatama, reconferência de 02/01/2027, os que o Arsip confirma, com a Wikipédia id onde ela bate).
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
    ("2002", 1): ("PKT            awd Persebaya\n  [Bambang Harsoyo 15]\n  [abandoned at 0-1 in 18' after Persebaya walked off "
                  "in protest to a second yellow\n   card against Bambang Harsoyo; match awarded 3-1 to PKT]",
                  "PKT            0-1 Persebaya      [abandoned at 0-1 in 18', Persebaya walked off; awarded 3-1]\n"
                  "  [Bambang Harsoyo 15]",
                  "24/01/2002, PKT x Persebaya: o \"awd\" sem o placar na linha e a nota (\"match awarded 3-1 to PKT\") duas "
                  "linhas abaixo; o jogo não era lido (2º parecer da revisão, IDN1-010; RSSSF_CORRIGE põe o jogo no fim da "
                  "temporada)"),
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
    "1999/00": "os jogos da RSSSF não fechavam a tabela dela em 10 clubes, sempre por 1 gol (a tabela da Wikipédia é igual à "
               "da RSSSF): 4 placares corrigidos pelo Arsip Sepakbola Indonesia, que dá os autores (RSSSF_CORRIGE; fecham o "
               "Persijatim, o PSPS, o Semen Padang e o Putra Samarinda); ficam 6 clubes com 1 gol de diferença (gols contra "
               "do Medan Jaya, gols pró do Persiraja, Pelita Jaya, gols contra do Persipura, Barito Putera, Gresik United), "
               "sem fonte que diga o jogo (o ogol não tem os jogos, a Wikipédia não tem a matriz, o Arsip dá o mesmo placar "
               "da RSSSF nos outros); ficam os jogos e a tabela da RSSSF",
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
# temporada -> (o título da linha na RSSSF, [(jogador, clube, gols)]); o nome é o do pacote (NOME_JOGADOR: a RSSSF dá
# "Christian Gonzales" e "Boaz Salossa")
ARTILHEIRO_RSSSF: dict = {
    "1982/83": ("Topscorers", [("Dede Sulaiman", "Indonesia Muda", 17)]),
    "1993/94": ("Topscorer", [("Ansyari Lubis", "Pelita Jaya", 19)]),
    "1994/95": ("Overall Topscorer", [("Peri Sandria", "Bandung Raya", 34)]),
    "1995/96": ("Overall Topscorer", [("Dejan Gluscevic", "Bandung Raya", 30)]),
    "1996/97": ("Topscorer", [("Jacksen F. Tiago", "Persebaya Surabaya", 26)]),
    "1999/00": ("Overall Topscorer", [("Bambang Pamungkas", "Persija Jakarta", 24)]),
    "2001": ("Overall Topscorer", [("Bako Sadissou", "Barito Putera", 22)]),
    "2002": ("Top Scorer Overall", [("Ilham Jayakesuma", "Persita Tangerang", 26)]),
    "2003": ("Topscorers", [("Oscar Aravena", "PSM Makassar", 31)]),
    "2004": ("Topscorers", [("Ilham Jayakesuma", "Persita Tangerang", 22)]),
    "2005": ("Topscorers", [("Cristian Gonzales", "Persik Kediri", 25)]),
    "2007": ("Overall topscorers", [("Cristian Gonzales", "Persik Kediri", 32)]),
    "2008/09": ("Topscorers", [("Boaz Solossa", "Persipura Jayapura", 28), ("Cristian Gonzales", "Persib Bandung", 28)]),
}
# D-324 (02/01/2027, RC5-647): a lista da RSSSF é uma fonte; a 2ª é a lista de campeões da Wikipédia en (a coluna "Top
# scorer", que cita o Arsip, a FIFA e o goal.com, e não a página da temporada da RSSSF; na Galatama, o Arsip), com o
# mesmo jogador e os mesmos gols: temporada -> o texto. A soma dos autores da RSSSF não é 2ª fonte (a mesma página).
# 1997/98 saiu (ARTILHEIRO_SAI).
_EN = "lista de campeões da Wikipédia en (List of Indonesian football champions: {})"
ARTILHEIRO_RSSSF_2A: dict = {
    "1982/83": "Arsip Sepakbola Indonesia (galatama-1982-1983, \"Top Skor\": Dede Sulaiman, 17) e a lista de campeões da "
               "Wikipédia en, que cita o Arsip; a Wikipédia id (Galatama 1982–83) dá 27",
    "1993/94": _EN.format("\"Ansyari Lubis (Pelita Jaya, 19)\", na Galatama, que cita o Arsip"),
    "1994/95": _EN.format("\"Peri Sandria (Bandung Raya, 34)\""),
    "1995/96": _EN.format("\"Dejan Gluscevic (Bandung Raya, 30)\""),
    "1996/97": _EN.format("\"Jacksen F. Tiago (Persebaya Surabaya, 26)\""),
    "1999/00": _EN.format("\"Bambang Pamungkas (Persija Jakarta, 24)\""),
    "2001": _EN.format("\"Sadissou Bako (Barito Putera, 22)\""),
    "2002": _EN.format("\"Ilham Jaya Kesuma (Persita Tangerang, 26)\""),
    "2003": _EN.format("\"Oscar Aravena (PSM Makassar, 31)\""),
    "2004": _EN.format("\"Ilham Jaya Kesuma (Persita Tangerang, 22)\"") + "; a soma dos gols com autor da RSSSF (693 de "
            "713) dá a ele 14 e põe à frente Camara Fode e Joe Nagbe, com 17",
    "2005": _EN.format("\"Cristian Gonzáles (Persik Kediri, 25)\"") + "; a soma dos gols com autor também dá 25",
    "2007": _EN.format("\"Cristian Gonzáles (Persik Kediri, 32)\", na linha 2007–08"),
    "2008/09": _EN.format("\"Boaz Solossa (Persipura Jayapura, 28)\" e \"Cristian Gonzáles (Persik/Persib, 28)\"") +
               "; a soma dos gols com autor dá 28 ao Boaz e 27 ao Cristian Gonzales",
}
# a lista de outra página que confirma o artilheiro da soma dos gols com autor (D-324): temporada -> o texto (vazio:
# a soma sozinha não entra)
ARTILHEIRO_SOMA_2A: dict = {}
# RC5-648 (02/01/2027; D-245, D-246): clube com dois jogos no mesmo dia pela data da página; sem outra fonte com o dia
# (o ogol não tem 1990/92 nem 1998/99; a Wikipédia en não tem datas desses jogos), fica sem data, com a nota; a ordem e
# o id seguem a data de antes. Chave (temporada, mandante, visitante, data da página) -> (data que fica ou None, nota)
_MESMO_DIA = "a página dá a mesma data de outro jogo do clube"
_290291 = ("a página dá \"29/02/1991\", um dia que não existe (1991 não é bissexto; o Arsip Sepakbola Indonesia "
           "também), e o leitor ficava com o 24/02 do bloco de cima; sem data")
DATA_MESMO_DIA: dict = {
    # o bloco "29/02/1991" da RSSSF (indo92): os três jogos ficam sem data (o Barito Putera ficava com dois em 24/02)
    ("1990/92", "BPD Jateng", "Gajah Mungkur Muria Tama", "1991-02-24"): (None, _290291),
    ("1990/92", "Bandung Raya", "Barito Putera", "1991-02-24"): (
        None, f"{_MESMO_DIA} (24/02/1991: Pelita Jaya 0-0 Barito Putera); {_290291}"),
    ("1990/92", "Mitra Kukar", "Aceh Putra", "1991-02-24"): (None, _290291),
    # grupo E: "29-11-98 Persipura 2-1 PSM ... Persiba 2-1 PSM"; o Persipura 2-1 PSM aparece de novo em 24/02/1999, no fim
    # da lista do grupo (CONSERTA_TEXTO 1998/99, 1): o dia dele é o incerto; o Persiba x PSM fica
    ("1998/99", "Persipura Jayapura", "PSM Makassar", "1998-11-29"): (
        None, f"{_MESMO_DIA} (29/11/1998: Persiba Balikpapan 2-1 PSM Makassar); a página dá este jogo em 29/11/1998 e de "
              "novo em 24/02/1999, no fim da lista do grupo E: sem data (D-246)"),
}
# o artilheiro que sai pela D-324 (uma fonte só, depois de procurar a 2ª): temporada -> a nota da edição
ARTILHEIRO_SAI: dict = {
    "1997/98": "artilheiro: sem (D-324, uma fonte só): a RSSSF (indo98) dá \"Topscorer overall: Kurniawan DY (Pelita "
               "Jakarta?) 20 goals (18 matches)\"; o artigo da temporada na Wikipédia en cita a própria RSSSF, a lista de "
               "campeões da en não dá artilheiro (\"Competition abandoned\") e a busca não achou outra fonte",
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
# 2º parecer da revisão (30/12/2026, docs/revisao/idn-1.md). Rebaixados que a tabela da RSSSF não marca (a repescagem,
# a nota depois da tabela, a desistência antes da repescagem, D-290): temporada -> {clube: a nota com a prova}; conferido
# com a temporada seguinte do pacote (nenhum deles está nela, menos o PSIS e o PKT de 2007, pela D-319)
_ISL = ("ficou fora da Indonesia Super League nova (2008/09), na Divisi Utama, que passou a ser a 2ª divisão: conta como "
        "rebaixado (D-290; Wikipédia en 2007-08: \"relegated = 18 teams\"; RSSSF indo07: \"clubs 10-18 remain in Divisi "
        "Utama (2nd level 2008)\")")
_ISL_SAIU = ("classificado para a Indonesia Super League nova (2008/09), desistiu ou foi excluído antes dela (RSSSF indo07: "
             "\"Persiter and Persmin withdrew or were disqualified\"; os lugares foram do PSIS e do PKT) e ficou fora: conta "
             "como rebaixado (D-290; a Wikipédia en 2007-08 marca \"R\")")
# D-319 (02/01/2027): quem caiu em campo e ficou na 1ª divisão pela desistência ou exclusão de outro fica COM a marca e
# a nota; o PSIS e o PKT ficaram fora da Indonesia Super League nova pela tabela (D-290) e entraram nela nas vagas do
# Persiter e do Persmin (os dois jogam 2008/09)
_ISL_FICOU = ("ficou fora da Indonesia Super League nova (2008/09) pela tabela ({pos}º do grupo {grupo}; D-290: conta "
              "como rebaixado) e entrou nela na vaga de um dos que desistiram ou foram excluídos (RSSSF indo07: \"{nome} "
              "entered Liga Super after Persiter and Persmin withdrew or were disqualified\"; indo08: \"their places were "
              "taken by PSIS (Semarang) and PKT (Bontang)\"): fica com a marca de rebaixado (D-319)")
REBAIXADOS: dict = {
    "1995/96": {
        "Persegres Gresik": "rebaixado na repescagem com a Divisi I (Wikipédia en 1995-96: \"relegated = Persegres, BPD "
                            "Jateng\"; Arsip Sepakbola Indonesia: \"Persegres Gresik (D1) (D)\", degradasi)",
        "BPD Jateng": "desistiu antes da repescagem do rebaixamento e caiu (Wikipédia en 1995-96: \"BPD Jateng withdrew from "
                      "the competition before the play-offs began\", \"relegated = Persegres, BPD Jateng\"; Arsip: "
                      "\"mengundurkan diri\")"},
    "1998/99": {
        "Persiba Balikpapan": "rebaixado (RSSSF indo99: \"Relegated: Persiba (Balikpapan)\"; Wikipédia en 1998-99 e Arsip)",
        "Persita Tangerang": "rebaixado na repescagem (RSSSF indo99: \"Relegated after Playoffs: Persita (Tangerang) and "
                             "Persikabo (Bogor)\"; perdeu para o Persiraja, 4-1 e 0-3)",
        "Persikabo Bogor": "rebaixado na repescagem (RSSSF indo99: \"Relegated after Playoffs: Persita (Tangerang) and "
                           "Persikabo (Bogor)\"; perdeu para o Gelora Dewata, 1-5 e 4-2 dado)"},
    "2003": {
        "Perseden Denpasar": "rebaixado na repescagem (RSSSF indo03, \"Promotion/Relegation Playoff [in Solo]\": \"4.Perseden "
                             "(Denpasar) ... Relegated\"; Arsip: \"Perseden Denpasar (D1) (D)\")"},
    "2005": {
        "Pelita Jaya": "rebaixado: perdeu a repescagem dos quatro rebaixados pela vaga do Persebaya (RSSSF indo05, \"Playoff "
                       "Divisi Satu\": \"2.Pelita Jaya ... Relegated\"; Wikipédia en 2005; o Deltras ficou)",
        "PSPS Pekanbaru": "rebaixado: perdeu a repescagem dos quatro rebaixados pela vaga do Persebaya (RSSSF indo05: \"3.PSPS "
                          "(Pekanbaru) ... Relegated\"; Wikipédia en 2005)",
        "Gresik United": "rebaixado: perdeu a repescagem dos quatro rebaixados pela vaga do Persebaya (RSSSF indo05: \"4.Gresik "
                         "United ... Relegated\"; Wikipédia en 2005: Petrokimia Putra)"},
    "2007": {**{c: _ISL for c in ("Persikabo Bogor", "PSS Sleman", "Persema Malang", "PSDS Deli Serdang", "Persikota Tangerang",
                                  "Semen Padang", "Persiraja Banda Aceh", "PSSB Bireuen", "Persibom Bolaang Mongondow",
                                  "Persis Solo", "Persma Manado", "Persebaya Surabaya", "PSIM Yogyakarta",
                                  "Persekabpas Pasuruan", "Perseman Manokwari", "Persegi")},
             "Persiter Ternate": _ISL_SAIU, "Persmin Minahasa": _ISL_SAIU,
             "PSIS Semarang": _ISL_FICOU.format(pos=10, grupo="oeste", nome="PSIS"),
             "Bontang": _ISL_FICOU.format(pos=13, grupo="leste", nome="PKT")},
    "2008/09": {
        "PSMS Medan": "rebaixado na repescagem (RSSSF indo08: \"Persebaya 1-1 PSMS [6-5 pen] ... NB: Persebaya promoted, PSMS "
                      "relegated\"; Wikipédia id 2008-09: R)"},
    "2010/11": {
        "Bontang": "rebaixado na repescagem (RSSSF indo2011: \"Bontang 2-3 Persidafon ... NB: Persidafon promoted, Bontang "
                   "relegated\"; Wikipédia id 2010-11: R)"},
}
# rebaixamento anulado (D-290): temporada -> {clube: a nota}; a tabela da RSSSF marca "Relegated", mas os três ficaram
_ANULADO = ("caiu no campo, mas o rebaixamento foi anulado pela PSSI em 30/01/2005, com a liga ampliada para 28 clubes em "
            "2005 (D-290; RSSSF indo04: \"all three relegated teams will remain at top level following decision (on Jan 30) "
            "to extend it to 28 clubs\"; Arsip 2004: \"pada 30 Januari 2005, PSSI secara resmi membatalkan kebijakan "
            "degradasi\")")
NAO_REBAIXADO: dict = {"2004": {c: _ANULADO for c in ("PSPS Pekanbaru", "Pelita Jaya", "Deltras")}}
# jogos da RSSSF corrigidos com prova (parte2._corrige): chave (temporada, mandante, visitante, data da RSSSF) -> o que muda
# ("gm", "gv", "pm", "pv", "prorrogacao", "data") e o motivo; "data" muda só a data publicada (a ordem e o id seguem a
# data de antes, "data_ordem"); "fim": o jogo que faltava, no fim da temporada (o id novo depois dos outros)
RSSSF_CORRIGE: dict = {
    ("1999/00", "Persikota Tangerang", "Bontang", "2000-07-20"): {
        "gm": 0, "gv": 0, "pm": 3, "pv": 4, "prorrogacao": True,
        "motivo": "a RSSSF dá \"Persikota 3-4 Pupuk Kaltim\", que são os pênaltis: 0-0 na prorrogação e 3-4 nos pênaltis "
                  "(Wikipédia en 1999-2000: \"Persikota 0 (3) x Pupuk Kaltim (pen.) 0 (4)\"; Arsip: \"Persikota Tangerang "
                  "0-0 Pupuk Kaltim (p.w., 3-4 pen.)\", com os cobradores)"},
    ("1999/00", "Persijatim", "Medan Jaya", "2000-01-16"): {
        "gm": 7, "gv": 0,
        "motivo": "a RSSSF dá 7-1; o Arsip dá 7-0, com os 7 autores (Michael Pao 13 e 17, Abdul Manan 53, Rochy Putiray 60 e "
                  "78...), e com ele fecham os gols contra do Persijatim na tabela da RSSSF (27)"},
    ("1999/00", "Persipura Jayapura", "Putra Samarinda", "2000-03-29"): {
        "gm": 2, "gv": 0,
        "motivo": "a RSSSF dá 2-1; o Arsip dá 2-0, com os autores (Albert Yom 18, Urbanus Kwaub 67), e com ele fecham os gols "
                  "pró do Putra Samarinda na tabela da RSSSF (28)"},
    ("1999/00", "Persiraja Banda Aceh", "PSPS Pekanbaru", "2000-05-28"): {
        "gm": 4, "gv": 1,
        "motivo": "a RSSSF dá 4-0; o Arsip dá 4-1, com os autores (Oum Luc Junior 6, Ismed Sofyan 19, Ebanda Timothy 74 e 86; "
                  "Mourmada Marco 73), e com ele fecham os gols pró do PSPS (41) e os gols contra do Persiraja (33) na "
                  "tabela da RSSSF"},
    ("1999/00", "Semen Padang", "Medan Jaya", "2000-06-07"): {
        "gm": 9, "gv": 1,
        "motivo": "a RSSSF dá 9-0; o Arsip dá 9-1, com os autores (Purwanto 4, Suwarno 2, Elie Aiboy, Agus Rianto, Effendi "
                  "Ibrahim; Didi Firmansyah 84), e com ele fecham os gols contra do Semen Padang (20) e os gols pró do Medan "
                  "Jaya (19) na tabela da RSSSF"},
    ("1999/00", "PSIM Yogyakarta", "PSIS Semarang", "2000-02-05"): {
        "data": "2000-03-05",
        "motivo": "a RSSSF dá 05/02/2000, mas o PSIM joga em Bontang (PKT 6-1 PSIM) e o PSIS em Samarinda (Pusam 0-0 PSIS) no "
                  "dia seguinte; o Arsip dá \"5 Maret 2000 - Stadion Mandala Krida, Yogyakarta\" (o mês errado na RSSSF)"},
    ("2002", "PSIS Semarang", "Persebaya Surabaya", "2002-01-21"): {
        "data": "2002-02-21",
        "motivo": "a RSSSF dá \"[Jan 21]\" no meio da rodada 8 (entre 20/02 e a rodada 9, de 24/02), e o PSIS já tinha jogado "
                  "em 20/01; o Arsip dá \"21 Februari 2002 - Stadion Jatidiri, Semarang\" (o mês errado na RSSSF)"},
    ("2002", "Bontang", "Persebaya Surabaya", "2002-01-24"): {
        "fim": True,
        "motivo": "jogo que faltava (a linha da RSSSF, \"PKT awd Persebaya\", com a nota nas linhas de baixo, não era lida): o "
                  "Persebaya saiu de campo aos 18', perdendo por 0-1 (Bambang Harsoyo 15), em protesto contra a expulsão de "
                  "Bambang Harsoyo; a PSSI deu o jogo ao PKT por 3-1 e tirou 3 pontos do Persebaya (RSSSF indo02; Arsip "
                  "2002, nota 7); com ele fecham as tabelas do Bontang e do Persebaya"},
    ("2023/24", "Persik Kediri", "Borneo Samarinda", "2023-07-02"): {
        "data": "2023-07-03",
        "motivo": "a RSSSF dá 02/07/2023; o ogol e o transfermarkt dão 03/07/2023"},
}
# o mesmo jogador com grafias diferentes nos autores da RSSSF (IDN1-016; a prova: a Wikipédia en, Cristian Gonzáles no PSM
# em 2003-2004, no Persik em 2005-2008 e no Persib em 2008-2010, e Boaz Solossa no Persipura): (nome na fonte, clube) -> o
# nome do pacote; ficam de fora o "Christian Gonzales" do Semen Padang (2003) e os do PSMS (2004 e 2005), sem prova
NOME_JOGADOR: dict = {
    **{(n, c): "Cristian Gonzales" for n in ("Christian Gonzales", "Christian Gonzalez", "Alfaro Cristian Gonzales",
                                             "Cristian Gerard Alfaro Gonzales", "Cristian Gerardo Alfaro Gonzales")
       for c in ("PSM Makassar", "Persik Kediri", "Persib Bandung")},
    **{(n, "Persipura Jayapura"): "Boaz Solossa" for n in ("Boaz Salossa", "Boaz TE Salossa", "Boaz T. Solossa",
                                                           "Boas T Salossa", "Boaz T. Erwin Salossa")},
    # D-313 (RC5-644, 02/01/2027): a uma letra ("Christian"/"Cristian"), o mesmo jogador no mesmo clube e temporada
    # (Persebaya 2004; PSMS 2005); as outras diferenças (acento) a juntar_grafias do importar junta
    **{(n, c): n.replace("Christ", "Crist") for n in ("Christian Carrasco", "Christián Carrasco")
       for c in ("Persebaya Surabaya", "PSMS Medan")},
}
# artilheiros de fonte nova (IDN1-017; D-75: duas fontes que se conferem): a lista de campeões da Wikipédia en e a lista de
# artilheiros do transfermarkt (data/cache/tm-idn-1/torschuetzen_<saison_id>.html), onde as duas batem no nome e nos gols:
# temporada -> (fonte, [(jogador, clube, gols)])
_TM = "Wikipédia en (List of Indonesian football champions) e transfermarkt (torschuetzenliste IN1L, saison_id {})"
ARTILHEIRO_FONTE_NOVA: dict = {
    "2013": (_TM.format(2012), [("Boaz Solossa", "Persipura Jayapura", 25)]),
    "2017": (_TM.format(2016), [("Sylvano Comvalius", "Bali United", 37)]),
    "2018": (_TM.format(2017), [("Aleksandar Rakić", "Persikabo 1973", 21)]),
    "2019": (_TM.format(2018), [("Marko Šimić", "Persija Jakarta", 28)]),
    "2021/22": (_TM.format(2021), [("Ilija Spasojević", "Bali United", 23)]),
    "2022/23": (_TM.format(2022), [("Matheus Pato", "Borneo Samarinda", 25)]),
    "2024/25": (_TM.format(2024), [("Alex Martins", "Dewa United", 26)]),
    "2025/26": (_TM.format(2025), [("David da Silva", "Malut United", 23)]),
}
# a Galatama (IDN1-017, reconferência de 02/01/2027; D-75, D-312): a lista de campeões da Wikipédia en e a página da
# temporada do Arsip Sepakbola Indonesia ("Top Skor"; data/coleta/idn-1/arsip/), que batem no nome, no clube e nos gols
# em todas as temporadas de 1979/80 a 1992/93 (fora o clube de 1983/84, abaixo); o artigo da temporada da Wikipédia id
# (o "league topscorer"; data/coleta/idn-1/wikipedia/temporadas/id_<temporada>_galatama.txt) bate também em 1979/80,
# 1980/82, 1984, 1987/88, 1988/89, 1990 e 1990/92 e diverge em 1982/83 (27 gols), 1983/84, 1985 (13) e 1986/87 (8), prova
# de que não copia a en (D-312); 1992/93 não tem artigo na id. 1982/83 fica com o da RSSSF (o mesmo Dede Sulaiman, 17).
# 1983/84: Bambang Nurdiansyah, 16 gols na en e no Arsip; o clube é o Yanita Utama (o Arsip, no "Top Skor" e no elenco do
# campeão, e a carreira do jogador nas Wikipédias en e id: Yanita Utama de 1983 a 1985); a lista da en dá Mercu Buana.
# D-324 (02/01/2027, RC5-646): a lista da en cita o Arsip (a seção Galatama: "Source: RSSSF indochamp, Arsip"; a
# indochamp não tem artilheiros), então as duas são uma fonte só; a 2ª fonte é o artigo da temporada na Wikipédia id
# (o mesmo jogador; o número diverge em 1983/84, 1985 e 1986/87: fica o do Arsip, com o da id na fonte, D-253) e, em
# 1992/93 (sem artigo na id), o bola.com (01/04/2016, "Galatama XII 1992-1993 dengan 16 gol";
# data/coleta/idn-1/noticias/bola_2472466.html). A lista "Pencetak gol terbanyak" do artigo Galatama da id copia a da
# en (dá o Mercu Buana em 1983/84, como a en) e não conta.
_GAL = "Arsip Sepakbola Indonesia ({}) e a lista de campeões da Wikipédia en (List of Indonesian football champions), que " \
       "cita o Arsip (uma fonte só; D-324)"
_GAL_ID = _GAL + "; a Wikipédia id, Galatama {}, bate"
_GAL_ID_DIF = _GAL + "; a Wikipédia id, Galatama {}, dá o mesmo jogador com {} gols: fica o número do Arsip (D-324, D-253)"
ARTILHEIRO_FONTE_NOVA.update({
    "1979/80": (_GAL_ID.format("galatama-1979-1980", "1979–80"), [("Hadi Ismanto", "Indonesia Muda", 22)]),
    "1980/82": (_GAL_ID.format("galatama-1980-1982", "1980–82"), [("Syamsul Arifin", "Mitra Kukar", 30)]),
    "1983/84": (_GAL_ID_DIF.format("galatama-1983-1984; o clube pelo Arsip e pela carreira do jogador nas Wikipédias en "
                                   "e id, Yanita Utama de 1983 a 1985: a lista da en dá Mercu Buana", "1983–84", 13),
                [("Bambang Nurdiansyah", "Yanita Utama", 16)]),
    "1984": (_GAL_ID.format("galatama-1984", "1984"), [("Bambang Nurdiansyah", "Yanita Utama", 13)]),
    "1985": (_GAL_ID_DIF.format("galatama-1985", "1985", 13), [("Bambang Nurdiansyah", "Krama Yudha Tiga Berlian", 9)]),
    "1986/87": (_GAL_ID_DIF.format("galatama-1986", "1986–87", 8), [("Ricky Yacobi", "Arseto", 9)]),
    "1987/88": (_GAL_ID.format("galatama-1987-1988", "1987–88"), [("Nasrul Koto", "Arseto", 16)]),
    "1988/89": (_GAL_ID.format("galatama-1988-1989", "1988–89"), [("Mecky Tata", "Arema", 18),
                                                                  ("Dadang Kurnia", "Bandung Raya", 18)]),
    "1990": (_GAL_ID.format("galatama-1990", "1990"), [("Bambang Nurdiansyah", "Pelita Jaya", 15)]),
    "1990/92": (_GAL_ID.format("galatama-1990-1992", "1990–1992"), [("Singgih Pitono", "Arema", 21)]),
    "1992/93": (_GAL.format("galatama-1992-1993") + "; e o bola.com (01/04/2016: \"Galatama XII 1992-1993 dengan 16 "
                                                    "gol\"): o mesmo jogador e os mesmos gols",
                [("Singgih Pitono", "Arema", 16)]),
})
