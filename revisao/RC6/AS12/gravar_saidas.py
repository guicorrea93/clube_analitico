# -*- coding: utf-8 -*-
"""RC6/AS12: grava SCRATCH/RC6/reconf_AS12.csv e novos_AS12.csv. Uso: python -I -X utf8 revisao/RC6/AS12/gravar_saidas.py <SCRATCH>"""
import csv, sys
from pathlib import Path

S = Path(sys.argv[1]) / "RC6"
BF = "banco/site: falta recarga"
R = [
    ("AUS1-019", "aberto", "pacote 8a0cad34d igual à base ad8f8620b nas datas de 1977, 1979, 1981 e 1982 (regressao_aus-1.txt: 0 datas mudadas), divergência na observação; motivo verdadeiro: sem 3ª fonte (a en copia o ozfootball; Trove pede chave); baixo; no ar: não (o site tem a mesma data da base)"),
    ("AUS1-020", "aberto", "pacote igual à base: os 5 mandos da RSSSF (1984, 1985, 1989, 1992/93) com a nota do ozfootball; a chave da en 1984 (cache AS7/enwiki_1984_NSL.txt) não dá mando; motivo verdadeiro: sem 3ª fonte; baixo; no ar: não"),
    ("UZB1-016", "aberto", "pacote igual à base: 1994 Pakhtakor 2-0 Neftchi e os 2 de 2002 pela RSSSF, divergência da ru na observação (nenhum placar mudou no commit); motivo verdadeiro: sem 3ª fonte (transfermarkt só de 2003); baixo; no ar: não"),
    ("UZB1-017", "aberto", "pacote igual à base: ordem dos empatados da RSSSF nos 7 casos (classificação sem mudança); motivo verdadeiro (regulamento da PFL não achado, D-19); não muda título, vaga nem queda; no ar: não"),
    ("RC5-312", "corrigido", f"gols.csv 8a0cad34d: 1984-0034 os 2 gols do Footscray JUST sem autor (Egan e Yzendoorn só no South Melbourne), 199293-0065 o 81' do Parramatta sem autor, 199394-0178 o 75' do Eastern Pride sem autor; nota 'o ozfootball repete a linha de gols do adversário' nos 3 jogos; autores 869->867, 552->551, 509->508; {BF}"),
    ("RC5-313", "corrigido", f"cartões 11.503 -> 11.400: 0 iguais fora 2 (Susak 200708-0057 e Tim Brown 200809-0079, 2 amarelos + vermelho = 2º amarelo, como diz o recado), 1 a 1 minuto (Muscat 200708-0054, 2º amarelo + vermelho), 0 jogador com 2 vermelhos, 0 com 3 amarelos; 200708-0026 de 22 para 9 (cartoes_nomes_aus-1.txt); ficam 7 com 2 amarelos sem vermelho fora da janela (AS12-N02); {BF}"),
    ("RC5-314", "corrigido", f"0 nomes com &apos; ou '- ' nos cartões (eram 34: Adam/David D'Apuzzo, Fabio, Andrezinho), 201314-0090 sem estádio (era TBC), 199394-0036 McFadden sem minuto com nota; {BF}"),
    ("RC5-315", "corrigido", f"2020-0138 o 43' é 'Asror Gafurov, contra' (clube Pakhtakor), igual à notícia do pfl.uz (pfl/noticia_12881.txt: 'Asror G‘ofurov, 43 avtogol'); artilheiro 2020 Dragan Ćeran 20 (ru e en); 20 gols de Cheran em 2020 no gols.csv; {BF}"),
    ("RC5-316", "corrigido", f"2ª fonte (Wikipédia ru/en, D-75) escrita nos 10: 2009, 2010 (2), 2013, 2014 (só ru), 2015 ('a en dá 23'), 2019, 2020, 2021; 2017 Bikmaev 27 'a soma do transfermarkt dá 26'; {BF}"),
    ("RC5-317", "corrigido", f"cartões 6.108 -> 6.095: 0 repetidos, 0 jogador com 2 vermelhos (2020-0109 Akbarov amarelo 47 + vermelho 49), 2021-0009 e 2022-0011 com 1 amarelo; 2017-0003 o 2º pênalti de Iskanderov sem minuto, com nota; {BF}"),
    ("RC5-318", "corrigido", f"0 estádios 'X. Cidade' (323 jogos: 'Markaziy (Qarshi)' 118...); artilheiros com uma grafia: Dragan Ćeran 2019-2024, Igor Sergeyev 2015 e 2025 (mas os autores no gols.csv seguem 'Dragan Cheran'/'Igor Sergeev' até 2020: AS12-N04); {BF}"),
    ("RC5-319", "corrigido", f"2001-0278 Akademiya 2-1 Pakhtakor sem data, nota 'adiado da rodada 26 ... (a página põe os dois em 07/11)'; 2001-0281 fica em 07/11; varredura: 0 clubes com 2 jogos no dia na uzb-1 (era 1); {BF}"),
    ("RC5-320", "corrigido", f"aviso escrito em pedidos-asia.md (2º parecer de 26/12, 'Ids'): 200102-0002 é o jogo novo e os 130 seguintes andam um número; no commit 200102-0002 Police Tero 1-0 Bangkok Bank, 0003 Port 1-2 TTM, 0132 Police United 1-1 Port; {BF}"),
    ("RC5-321", "corrigido", f"aviso escrito em pedidos-asia.md ('Ids'): a final de 1992/93 passou de 1993-0002 a 1993-0004; no commit 1993-0002/0003 semifinais (Pas 1-0 e 1-1 Tractor), 1993-0004 final Pas Tehran 1-1 Persepolis 5-3 p; {BF}"),
    ("RC5-322", "corrigido", f"202122-0095 Port 1-0 Ratchaburi público 1088 com a nota 'público da Wikipédia en; o site oficial dá 10888'; único campo mudado da tha-1 no commit; {BF}"),
    ("RC5-323", "corrigido", f"2009-0070 público 30000 e 2009-0081 15000 (wiki_ms.py tira o espaço do milhar); nenhum outro público mudou no commit; {BF}"),
    ("RC5-324", "corrigido", f"artilheiros 2023 Ayron del Valle 23, fonte 'Wikipédia en (lista da MFL) e Wikipédia ms', observação 'a soma ... e a lista do transfermarkt dão 22' (D-75); {BF}"),
    ("RC5-325", "corrigido", f"grupos com 2+ grafias no mesmo clube e temporada 23 -> 0 (grafias_mas-1.txt; Pereyra Díaz 18, Lucero 16, Patrick dos Santos Cruz 10), minuto 0 5 -> 0, nota nas 5 edições; ficam 27 pares com um nome dentro do outro (AS12-N08); {BF}"),
    ("RC5-326", "corrigido", f"60 linhas de gols mudadas: Mohammad Ghazi, Amir Motahari, Kamaleddin Kamyabinia, Hakim Nasari, Reza Jabireh, Gholamreza Enayati, Edinho, Reza Azadi (2016/17 e 2023/24) unificados; 'Jahan S.n.' -> Nariman Jahan; os 3 '[pen]' e 8 '(pen)' da iran00 como pênalti com minuto (ex.: 2000-0164 Amir Vaziri 70 pen, como a página); 0 nomes com lixo; ficam só grafias de maiúscula da RSSSF e o cp1252 (AS12-N06, N07); {BF}"),
    ("RC5-332", "corrigido", f"os 24 gols com a fonte certa: 23 'Wikipédia ko (NNNN년 K리그의 경기 결과)' e 2026-0152 'site oficial da K League'; falta um 25º do mesmo tipo que o achado não listou (1990-0076 Byun Byeong-ju 90+1: AS12-N10); {BF}"),
]
with open(S / "reconf_AS12.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(R)

N = [
    ("AS12-N01", "aus-1", "D conferência (gols com autor)", "1984, 1992/93, 1993/94", "",
     "pacote 8a0cad34d conferencia.csv: gols_com_autor 1984 869, 1992/93 552, 1993/94 509",
     "gols.csv do mesmo commit: 867, 551 e 508 gols com autor (RC5-312 tirou 4 autores; a própria coleta avisa no recado) | SUGESTÃO: recontar gols_com_autor depois de OZ_GOLS_COPIADOS (867, 551, 508); fonte: git show 8a0cad34d:data/coleta/aus-1/pacote/gols.csv; mexer em: coleta/aus-1/importar.py (conferência)",
     "data/coleta/aus-1/pacote/conferencia.csv", "baixa", "coleta-asia", "aberto"),
    ("AS12-N02", "aus-1", "D cartões (2 amarelos sem vermelho)", "2006/07 a 2014/15", "vários",
     "pacote: 7 jogadores com 2 amarelos e sem vermelho no jogo, fora da janela de 1 minuto: 200708-0042 Richard Johnson 78 e 81, 200910-0083 Matthew Smith 54 e 57, 200910-0116 Manny Muscat 8 e 61, 200910-0142 Sebastian Ryall 26 e 82, 201011-0020 Matt Thompson 52 e 82, 201112-0101 Curtis Good 49 e 90, 201415-0086 Edson Montano 0 e 13 (minuto 0); 200607-0082 Ufuk Talay amarelo 82 e vermelho 84",
     "2 amarelos dão vermelho: ou falta o vermelho ou um amarelo é o lance repetido do feed da ESPN com outro minuto (resto do RC5-313; a coleta pediu decisão) | SUGESTÃO: conferir os 8 na ficha do jogo do transfermarkt ou do ogol (2ª fonte) e, sem ela, deixar como está com a nota 'a ESPN dá 2 amarelos sem o vermelho'; minuto 0 vazio; fonte: data/coleta/aus-1/espn/ (revisao/RC6/AS12/cartoes_nomes_aus-1.txt); mexer em: coleta/aus-1 (dados_espn)",
     "data/coleta/aus-1/espn/", "baixa", "coleta-asia", "aberto"),
    ("AS12-N03", "uzb-1", "C hora (D-251, jogos que ficaram de fora)", "2020", "vários",
     "pacote 7951df409: 2020-0133 a 2020-0139 (rodada 20, 21 a 24/10/2020; ex.: 2020-0138 Surkhon 0-6 Pakhtakor) sem hora e sem a nota da D-251",
     "o site da liga e o transfermarkt dão a mesma hora nos 7 (ex.: 2020-0138 site 10:30 UTC = 15:30 Tashkent, transfermarkt 12:30 de Berlim = 15:30; 2020-0133 18:00 nos dois); o pfl.uz tem 2 linhas por jogo (o 0-0 sem lance lançado às ~19:35 UTC, 00:35 em Tashkent do mesmo dia, e o jogo de verdade), e hora_do_site exige uma só | SUGESTÃO: descartar as linhas do site fora de 12:00-23:00 antes do teste de unicidade (os 7 ganham a hora, D-251); fonte: data/coleta/uzb-1/pfl/2020.json (pfl_id 2624/2660, 2629/2667...) e data/coleta/uzb-1/transfermarkt/hora_2019.json; mexer em: coleta/uzb-1/importar.py (hora_do_site)",
     "data/coleta/uzb-1/pfl/2020.json", "baixa", "coleta-asia", "aberto"),
    ("AS12-N04", "uzb-1", "D nomes (autores x artilheiros)", "2013 a 2025", "Pakhtakor",
     "pacote: artilheiros 2015 'Igor Sergeyev' e 2019-2021 'Dragan Ćeran', mas no gols.csv os mesmos gols são de 'Igor Sergeev' (2013-2020, 97 gols) e 'Dragan Cheran' (2019-2021, 59 gols); de 2022 em diante 'Dragan Ćeran' (57) e 2025 'Igor Sergeyev' (20)",
     "RC5-318 unificou só a lista de artilheiros: o artilheiro não tem o mesmo nome dos gols da temporada e o jogador fica com 2 nomes nos autores entre temporadas | SUGESTÃO: a mesma grafia (Dragan Ćeran, Igor Sergeyev) também nos autores do pfl.uz; fonte: data/coleta/uzb-1/pacote/gols.csv; mexer em: coleta/uzb-1 (nomes dos autores do pfl.uz)",
     "data/coleta/uzb-1/pfl/", "baixa", "coleta-asia", "aberto"),
    ("AS12-N05", "irn-1", "D autores (leitor da RSSSF)", "1999/00", "Foolad; Tractor",
     "pacote 435fed5b6: 2000-0149 Foolad 1-2 Tractor (13/03/2000) sem nenhum autor; gols_texto 'Naim Sa'davi (pen) 53; Alireza Pejman 69, Abdullah Riahi 88 - att 2,000'",
     "a página dá os 3 autores; o leitor não reconhece 'att 2,000' sem os dois-pontos e conta o público como gol (a coleta avisou no recado) | SUGESTÃO: aceitar 'att' sem ':' (entram Sa'davi 53 pen, Pejman 69, Riahi 88); fonte: https://www.rsssf.org/tablesi/iran00.html (data/coleta/irn-1/rsssf/iran00.html, linha 302); mexer em: coleta/irn-1/ler_rsssf.py",
     "https://www.rsssf.org/tablesi/iran00.html", "baixa", "coleta-asia", "aberto"),
    ("AS12-N06", "irn-1", "D nomes (cp1252)", "2005/06", "Bargh Shiraz",
     "pacote: 2006-0183 e 2006-0212 autor 'Anis Me\\x9aanovic' (caractere de controle U+009A no nome)",
     "0x9a no cp1252 é 'š': Anis Mešanović; o mesmo conserto do RC5-333/334 (ksa-1, uae-1) | SUGESTÃO: 'Anis Mešanović'; fonte: https://www.rsssf.org/tablesi/iran06.html (data/coleta/irn-1/rsssf/iran06.html); mexer em: coleta/irn-1/ler_rsssf.py (decodificar 0x80-0x9f pelo cp1252)",
     "data/coleta/irn-1/rsssf/", "baixa", "coleta-asia", "aberto"),
    ("AS12-N07", "irn-1", "D autores (grafias da RSSSF)", "2000/01, 2003/04", "Saipa; Bargh Shiraz; Pas Tehran; Sepahan",
     "pacote: no mesmo clube e temporada 'Behnam Abolghasempoor' e 'Behnam ABolghasempoor' (2000/01 Saipa), 'Mansouri' 5 e 'mansouri' 1 (2003/04 Bargh Shiraz), 'Bayatinia' 5 e 'bayatinia' 2 (2003/04 Pas Tehran), 'Amin Musavi' e 'Seyyed-Amin Musavi' (2000/01 Sepahan); já na base",
     "o mesmo jogador escrito de 2 jeitos na página da RSSSF; fora do que o RC5-326 pedia | SUGESTÃO: a grafia com maiúscula certa (e 'Seyyed-Amin Musavi'); fonte: revisao/RC6/AS12/grafias_irn-1.txt; mexer em: coleta/irn-1 (NOMES dos autores da RSSSF)",
     "data/coleta/irn-1/rsssf/", "baixa", "coleta-asia", "aberto"),
    ("AS12-N08", "mas-1", "D autores (prenome a mais)", "2002 a 2016", "vários",
     "pacote a13bc84eb: 27 pares no mesmo clube e temporada em que um nome está dentro do outro (ex.: 2012 Terengganu 'Francis Doe' 8 e 'Francis Doe Forkey' 6; 2009 Selangor 'Amri Yahyah' e 'Mohd Amri Yahyah'; 2004 Penang 'Jose Barreto' e 'Jose Marcio Barreto'; 2002 Selangor 'Aiman Wong' e 'Aiman Wong Abdullah')",
     "a coleta achou e deixou para a revisão; quase todos são o mesmo jogador (prenome Mohd/Muhammad ou sobrenome a mais de outra fonte), mas há risco de juntar 2 jogadores | SUGESTÃO: juntar só com prova (o mesmo jogador na escalação do transfermarkt ou na lista de artilheiros da en/ms), um nome por jogador; fonte: revisao/RC6/AS12/grafias_mas-1.txt; mexer em: coleta/mas-1/extras.py (grafias)",
     "https://en.wikipedia.org/wiki/2012_Malaysia_Super_League", "baixa", "coleta-asia", "aberto"),
    ("AS12-N09", "kor-1", "C data", "1987", "Pohang Steelers; Jeju United",
     "pacote bf9fb8f96: 1987-0017 Pohang Steelers 1-5 Jeju United em 22/04/1987, 15:00, Pohang; o Pohang joga no mesmo dia o 1987-0016 FC Seoul 1-0 Pohang (16:30, Seul)",
     "a RSSSF dá '1987/04/25 POSCO Atoms 1-5 Yukong Elephants [Pohang]' e '1987/04/22 Lucky-Goldstar 1-0 POSCO Atoms [Olympic Stadium, Seoul]'; a Wikipédia ko também dá 25/04 (a coleta avisou no recado) | SUGESTÃO: 1987-0017 em 25/04/1987 (RSSSF e ko contra o portal), com nota 'o portal dá 22/04'; fonte: https://www.rsssf.org/tabless/skor87.html (cache data/cache/revisao/RC6/AS12/rsssf_skor87.html); mexer em: coleta/kor-1/explicacoes.py",
     "https://www.rsssf.org/tabless/skor87.html", "media", "coleta-asia", "aberto"),
    ("AS12-N10", "kor-1", "D autores (fonte do gol)", "1990", "Ulsan Hyundai",
     "pacote: 1990-0076 Busan IPark 2-3 Ulsan Hyundai, gol de Byun Byeong-ju 90+1 com fonte 'K League (portal oficial)'; a observação do jogo diz que o gol não está no boletim do portal (2-2) e vem da RSSSF e da Wikipédia ko",
     "o mesmo caso do RC5-332, que não estava na lista dos 24 (a coleta avisou no recado) | SUGESTÃO: fonte 'RSSSF e Wikipédia ko (1990년 K리그의 경기 결과)' nesse gol; fonte: https://ko.wikipedia.org/wiki/1990년_K리그의_경기_결과 ; mexer em: coleta/kor-1/importar.py (FONTE_GOL)",
     "https://ko.wikipedia.org/wiki/1990년_K리그의_경기_결과", "baixa", "coleta-asia", "aberto"),
]
with open(S / "novos_AS12.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
                "quem_corrige", "situacao"])
    w.writerows(N)
print(len(R), len(N))
