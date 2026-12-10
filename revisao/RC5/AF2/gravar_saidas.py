"""RC5 AF2: grava SCRATCH/RC5/reconf_AF2.csv e novos_AF2.csv (texto das decisões desta reconferência).
Uso: python -I revisao/RC5/AF2/gravar_saidas.py"""
import csv

S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5"
F = "banco/site: falta recarga"
R = [
    ("TAN1-001", "aberto", "os 7 jogos citados estão certos (2001 Singida 2-3 KJ977 e Nazareth 1-0 Maji Maji em 2001-04-28; 2003 Kahama lt Arusha FC 2003-11-17; 2004 Maji Maji 1-0 Polisi Dodoma 2004-07-03; 2005 Prisons 0-3 Young Africans 2005-06-14; 2007 final Young Africans 1-1 Simba 2007-07-08 e Polisi Morogoro 1-1 Young Africans 2007-05-09). Falta: cabeçalho SEM data ainda herda a data de cima: 2003 '[dates unknown]' 10 jogos em 2003-11-02 (Prisons, Pallsons e Twiga com 4 jogos no dia, como em 03/12); 2005 'Inferred Results [home/away unclear; Apr/May]' 8 jogos em 2005-04-17 (Kagera Sugar e Ashanti com 4); 2001 'Moved Matches [inferred...]' 14 jogos; 1999 '[dates unknown]' 7; 55 jogos na tan-1 (revisao/RC5/AF2/rotulo_herda.txt; mesmo defeito do AF2-N03). no ar: sim"),
    ("TAN1-002", "corrigido", f"2001: grupo pela tabela publicada, 0 jogo com grupo diferente (11 clubes no A, 12 no B; Kagera Stars excluído no A): Simba 5-0 Arusha FC 2001-05-17 e Simba 2-2 Coastal Union 2001-06-03 no B, Reli Morogoro 0-3 Young Africans 2001-07-03 no A; da 'Round 12?' em diante sem rodada (a página para de numerar). {F}"),
    ("TAN1-003", "corrigido", f"artilheiros.csv com 8 linhas: 2005 Semmy Kessy 15 e 2008/09 Boniface Ambani 18 (RSSSF), 2020/21 a 2023/24 da Wikipédia fr onde cita fonte; 2002-2004 e 2007/08 ficam fora com motivo (lista só da fase final, parcial ou sem gols) e a fr sem fonte fica fora. {F}"),
    ("MLI1-002", "corrigido", f"1999/00 Stade Malien 1-1 Centre Salif Keita 2000-07-23; 2007/08 Onze Créateurs 0-4 Stade Malien 2008-09-01; 2013/14 AS Police 0-6 AS Réal 2014-09-08; 2014/15 no ano de fim; nenhum jogo longe da mediana da rodada nem antes da 1ª rodada (revisao/RC5/AF2/datas_ano.txt: 51 -> 0); 2019/20 fase final e grupo do rebaixamento passaram a ago-set/2020. {F}"),
    ("MLI1-003", "corrigido", f"1993/94 edição só com o campeão Stade Malien (fonte FIFA+ e Wikipédias, observação cita a D-45); 1990/91 sem campeão; 57 edições. D-45 aplicada: sim, com ressalva: a página da FIFA+ ainda dá 503 (testado hoje); a coleta usou o índice da busca e a Wikipédia en ('2024–25 Stade Malien (24)'), não a página aberta como a D-45 pede. {F}"),
    ("MLI1-004", "corrigido", f"artilheiros.csv com 10 linhas em 9 temporadas (1998/99, 2000/01, 2002, 2002/03, 2004, 2005, 2007, 2008/09 com 2, 2021/22 Moussa Koné 20, conferido na mali2022). {F}"),
    ("MAR1-001", "corrigido", f"1972/73 vice MAS Fès; classificação 2º MAS Fès 65, 3º Raja 63, 4º DH El Jadida 62, 5º TAS, 6º RS Settat, 7º FUS Rabat 61. {F}"),
    ("MAR1-002", "corrigido", f"1973/74 vice Raja Casablanca; tabela da Wikipédia fr com 16 clubes (Raja Béni Mellal 66, Raja CA 63 ... 10º FUS 59), formato 'sem jogos (só a tabela final, da Wikipédia fr)' e aviso na observação. D-61 aplicada: sim. {F}"),
    ("MAR1-003", "aberto", "16 das 17 edições certas (0 jogo fora da janela em 2002/03, 2013/14 etc.; 1938-02-29 x4 sem data com o motivo; 29/02 de 2004 e 2020 válidos). Falta 2019/20: os 61 jogos das rodadas 21 a 30 jogados de ago a out/2020 (maro2020 'Round 25 [Aug 25]' ... 'Round 30 [Oct 10]') estão em 2019 (em 03/12 estavam em 2021), ex.: FUS Rabat 1-1 Raja Béni Mellal 2019-09-13, Raja 2-1 FAR Rabat 2019-10-11; FUS Rabat, MC Oujda e DH El Jadida com 2 jogos no mesmo dia. Falta o acerto da retomada da Covid (como no RSA1-001) em coleta/mar-1/ler_rsssf.py _acerta_anos. no ar: sim"),
    ("MAR1-004", "nao-e-erro", "D-46 (A): fica a RSSSF (1919/20 US Marocaine; 1942/43 abandonado, sem campeão; 1923/24 Olympique Marocain; 1925/26 US Fès); a divergência com a Wikipédia está no relatório docs/coleta/mar-1.md. D-46 aplicada: sim"),
    ("MAR1-005", "corrigido", f"'Racing Club Marocain' sumiu do pacote; 1915/16 4º, 1916/17 6º e o vice de 1922/23 são do Racing Casablanca (regra 1915-1925 em clubes_mar.py). D-66 a aplicada: sim. {F}"),
    ("MAR1-006", "corrigido", f"1946/47 Desempate do título USA Casablanca 3-0 ASPTT Casablanca em 1947-05-25. {F}"),
    ("MAR1-007", "corrigido", f"2000/01 8º FAR Rabat 37, 9º IZ Khémisset 35. {F}"),
    ("NGA1-001", "corrigido", f"1985 campeão New Nigerian Bank (edição só com o campeão); 1995 Shooting Stars 1º 26 J 14-6-6 34-19 48, 16 clubes, vice Gombe United; 1998 campeão Shooting Stars, 18 clubes. D-57 b aplicada: parcial: a nota 'tabela antes do fim' só está no relatório, não no pacote (AF2-N02). {F}"),
    ("NGA1-002", "corrigido", f"1998 sem Kwara Stars 3-1 Wikki Tourists; 18 clubes na classificação, num_clubes 18, 115 jogos. {F}"),
    ("NGA1-003", "aberto", "wiki_tabelas.campeoes() feito e o importar para (SystemExit) com campeão não reconhecido; conferencia.csv sem 'Wikipédia: -' em nga (55), gha (65), cmr (66), tan e mli, divergências só de grafia. Falta rsa-1 1971 a 1995: 25 edições com 'Wikipédia: -' (a coleta diz que a en não tem lista antes de 1996/97; a fr 'Championnat d'Afrique du Sud de football' da SUGESTÃO não foi usada). no ar: não (os campeões são os mesmos; é método)"),
    ("NGA1-004", "corrigido", f"2010/11 rodada 8: Dolphin 1-0 Kwara United 2010-12-22 e JUTH 1-0 Heartland 2010-12-23. {F}"),
    ("GHA1-001", "corrigido", f"1969: Upper League na frente (1º Asante Kotoko 22 J 30, 2º Susu Biribi 29 = vice, 3º Ebusua Dwarfs 28 ... 12º Tano Bofoakwa 11) e depois a Lower League; 1970: 1º Great Olympics 23, 2º Hearts of Oak 22, 3º Brong Ahafo United 20 ... 9º Cornerstones, os 15 da Upper League antes. {F}"),
    ("RSA1-001", "corrigido", f"2019/20: os jogos da retomada em ago-set/2020 (96 datas mudadas), ex.: Mamelodi Sundowns 0-0 Orlando Pirates 2020-08-11; nenhum clube com 2 jogos no mesmo dia em 2019/20. {F}"),
    ("RSA1-002", "corrigido", f"Highlands Park (1959) só 1978-1982; Highlands Park (1990) 1991 e 1992; 1993 Welkom Eagles (20º). D-66 b aplicada: sim; mas o 20º de 1993 perdeu o 'rebaixado' (AF2-N01). {F}"),
    ("RSA1-003", "corrigido", f"'Fairway Stars' sumiu; 1991 3º e 1992 11º são o Free State Stars (nomes_fonte 'Fairway Stars (Witsieshoek)'). D-66 b aplicada: sim. {F}"),
    ("RSA1-004", "corrigido", f"PUBS 1990 (17º, rebaixado) no Rangers (África do Sul) (1982-1990); Pimville United Brothers só 1971-1974. D-66 b aplicada: sim. {F}"),
    ("RSA1-005", "corrigido", f"2008/09 rodada 24: Platinum Stars 2-1 Moroka Swallows 2009-03-15 (rodada 9: Moroka Swallows 0-0 Platinum Stars). {F}"),
    ("RSA1-006", "corrigido", f"2024/25 Royal AM 16º com 0 J, fonte 'fora da tabela publicada: resultados anulados' e observação 'excluído do campeonato; todos os seus resultados anulados'. {F} (o painel tem de mostrar a observação)"),
    ("RSA1-007", "corrigido", f"a rodada errada saiu: 2003/04 numerada só até a 13 (máx. 9 jogos por rodada) e 138 sem rodada; 2005/06 só até a 3 e 219 sem rodada (rodada do ogol recusada: não fecha); 2001/02, 2002/03 e 2004/05 sem rodada (a página só dá datas) e 2006/07 com 125 sem rodada, anotados na pendência da liga. {F}"),
    ("RSA1-008", "corrigido", f"nenhum autor com dígito, ']', ';', '?', 'later', 'NB' ou 'pen' em gols.csv de rsa, gha e cmr (nem nas outras 4 ligas do grupo). {F}"),
    ("RSA1-009", "aberto", "40 de 48 jogos da lista revisao/AFB/datas_rejeitadas_saida.txt com a data certa (nga 2007 Akwa United 0-0 Enyimba 2007-05-14; gha 2003 Ashanti Gold 1-1 Hearts 2003-11-10; nga 2007/08 Kwara United 3-1 Niger Tornadoes 2008-05-15; cmr 2022 'Intermediate Half-Round 6a/6b' em 05/04 e 08/04). Faltam 8, todos com '[data]' seguido da continuação da nota do jogo de cima: rsa 2006/07 Thanda Royal Zulu 0-0 Moroka Swallows 16/09 (é 17/09); nga 2004 Niger Tornadoes 1-0 Plateau 05/06 (06/06); nga 2007/08 Gombe 2-0 Wikki 19/04 (20/04); gha 2001 Hearts 3-0 Ashanti Gold 09/09 (12/09); cmr 2007 Canon 0-1 Les Astres 23/05 (30/05); cmr 2007/08 Inter Lion 2-2 Fovu 22/03 (23/03); cmr 2015 Les Astres 1-2 Bamboutos 15/03 (25/03); cmr 2024/25 Union Douala 0-0 Fortuna 23/04 (24/04) (revisao/RC5/AF2/rsa1_009.txt). no ar: sim"),
    ("CMR1-001", "corrigido", f"'Botafogo (Camarões)' sumiu; 2004 Botafogo de Buéa (16º, rebaixado); 2015 (4º) e 2016 (17º) Botafogo de Douala. D-66 b aplicada: sim. {F}"),
    ("CMR1-002", "corrigido", f"vices 1975/76 Racing Bafoussam e 1976/77 Caïman Douala (e 1967 Caïman Douala, da mesma lista), formato 'sem jogos (só o campeão e o vice)'; a observação ainda diz 'a RSSSF só traz o campeão' (detalhe). {F}"),
    ("CMR1-003", "corrigido", f"2020/21 e 2022: fase 'Disputa do 3º lugar', mata_mata, jogo_unico, ordem 4 (Semifinal 3, Final 5). {F}"),
    ("CMR1-004", "aberto", "pacote igual ao de 03/12 (datas da RSSSF), como a coleta disse. Prova nova parcial: a Wikipédia en 2017 (data/coleta/cmr-1/wikipedia/en_2017.txt) dá Union Douala 3-3 YOSA em 22/03 e Coton Sport 5-1 Canon em 31/03, as duas como a RSSSF (o ogol dá 12/03 e 26/03). Falta 3ª fonte para o resto de cmr 2017, cmr 2018 (12) e nga 2008/09 (28); o footballdatabase.eu deu 403 hoje. no ar: provavelmente não (a RSSSF bateu nos 2 jogos conferidos)"),
]

N = [
    ("AF2-N01", "rsa-1", "B situação na classificação (regressão)", "1993", "Welkom Eagles",
     "pacote: 1993, 20º Welkom Eagles 38 J 8 pts com situação vazia (em 03/12 a linha era 'Highlands Park (1959)' 20º, rebaixado)",
     "RSSSF zaf93: 'Relegated: Dynamos, Jomo Cosmos, ..., Welkom Eagles'; o SITUACAO_FIXA de 1993 ainda nomeia 'Highlands Park (1959)', que a D-66 b tirou de 1993 | SUGESTÃO: 20º Welkom Eagles 'rebaixado'; fonte: https://www.rsssf.org/tablesz/zaf93.html ; mexer em: coleta/rsa-1/importar.py SITUACAO_FIXA['1993'] (trocar 'Highlands Park (1959)' por 'Welkom Eagles')",
     "https://www.rsssf.org/tablesz/zaf93.html", "baixa", "coleta-africa"),
    ("AF2-N02", "nga-1", "A nota do vice (D-57 b)", "1995", "Gombe United; BCC Lions",
     "pacote: 1995 vice Gombe United (2º, 43 pts) acima do BCC Lions (3º, 44 pts); edicoes.observacao 'a RSSSF só traz a tabela final' e nenhuma observação na linha do Gombe; a nota 'tabela antes do fim' só está no relatório docs/coleta/nga-1.md (explicacoes.EXPLICACOES)",
     "D-57 b: 'vice Gombe United, com a nota \"tabela antes do fim\"'; RSSSF nig95: tabela 'just before end of season' | SUGESTÃO: observação da edição 1995 (e da linha do Gombe United) com 'tabela de antes do fim da temporada (RSSSF); vice Gombe United pelo texto da RSSSF (D-57 b)'; fonte: https://www.rsssf.org/tablesn/nig95.html ; mexer em: coleta/nga-1/importar.py (observacao da edição e da classificação de 1995)",
     "https://www.rsssf.org/tablesn/nig95.html", "baixa", "coleta-africa"),
    ("AF2-N03", "rsa-1; nga-1; mli-1; mar-1; gha-1; cmr-1", "C datas (cabeçalho sem data herda a data de cima)",
     "rsa 1992, 1993, 2000/01; nga 2001, 2002, 2004, 2005, 2007/08; mli 1998/99, 2000/01, 2002, 2002/03, 2009/10; mar 1930/31, 1939/40, 1947/48, 1998/99, 2002/03; gha 2001, 2002; cmr 2002", "—",
     "pacote: 69 jogos (fora a tan-1, que está no TAN1-001 com 55) com a data do cabeçalho de cima, porque o cabeçalho deles não tem dia: rsa 36 (1993 '[later]' 23 jogos, ex.: AmaZulu 0-1 Kaizer Chiefs em 1993-02-07; 1992 '[later]' 9; 2000/01 '[dates?]' 4), nga 12 (ex.: 2001 '[replay]' Plateau 1-1 El-Kanemi em 2001-02-03, mesmo dia do jogo dado 0-3; 2002 'Moved Match'), mli 9 (1998/99 'Postponed Matches': AS Réal 2-1 Stade Malien em 1999-01-03, 6 clubes com 2 jogos no dia), mar 5 (1939/40 'Semifinals': US Marocaine 5-1 Roches Noires em 1940-04-21, dia do replay da quarta; 1930/31 'Second Replay [May ?]' em 1931-05-24), gha 6, cmr 1",
     "As páginas da RSSSF põem '[later]', '[date unknown]', '[dates unknown]', '[date?]', 'Postponed Matches', 'Moved Match', 'Semifinals', '[May ?]' antes desses jogos; a data não é a do cabeçalho anterior (lista em revisao/RC5/AF2/rotulo_herda.txt, seção RESUMO) | SUGESTÃO: cabeçalho ou rótulo sem dia zera a data corrente (o jogo fica sem data, com 'data desconhecida na página' na observação; o ogol preenche quando tem), como já acontece em tan-1 2006 '[date?]' Young Africans 2-0 Ruvu Shooting; fonte: https://www.rsssf.org/tablesz/zaf93.html ; https://www.rsssf.org/tablesm/mali99.html ; mexer em: coleta/comum-africa/rsssf_africa.py ler() (linha de rótulo sem data)",
     "https://www.rsssf.org/tablesz/zaf93.html", "media", "coleta-africa"),
    ("AF2-N04", "mli-1; tan-1; nga-1; gha-1; cmr-1", "C jogos (empate sem placar 'drw' fica fora)", "mli 1999/00; tan 2002, 2003 (e outros)", "—",
     "pacote: os jogos 'A drw B' (empate de placar desconhecido) não entram, enquanto 'bt'/'lt' (vitória sem placar) entram como W.O. sem gols: mli-1 1999/00 rodada 7 (mali00:83-86: USFAS x AS Mandé, Cercle x Sigui, Baoulé x Commune II, Stade Malien x Djoliba) e mais 7 da página; tan-1 2002 Bandari x CDA (tanz02:73, Round 1 grupo A) e 7 outros; tan-1 2003 fase final Arusha FC x Mtibwa Sugar (tanz03:386); 113 linhas 'drw' nas páginas das 7 ligas, nenhuma no pacote (parte é de outras divisões e copas)",
     "RSSSF mali00 e tanz02/tanz03: 'drw' = draw (legenda da página) | SUGESTÃO: ler 'drw' como empate sem placar (resultado especial próprio, sem gols), só nos trechos da 1ª divisão; fonte: https://www.rsssf.org/tablesm/mali00.html ; mexer em: coleta/comum-africa/rsssf_africa.py _jogo()/_jogo_base(); lista em revisao/RC5/AF2/drw.py",
     "https://www.rsssf.org/tablesm/mali00.html", "media", "coleta-africa"),
    ("AF2-N05", "gha-1", "C datas (ano errado e data herdada)", "2004/05", "Hearts of Oak; Asante Kotoko; Okwahu United; Hasaacas",
     "pacote: rodadas 1 a 3 (24 jogos de 23/05 a 13/06) em 2005, depois da final; Final Hearts of Oak 1-0 Asante Kotoko em 2005-03-13 (data do jogo do 3º lugar); Desempate do rebaixamento Okwahu United 1-0 Hasaacas em 2005-12-19 (em 03/12 era 2004-11-21)",
     "RSSSF gha04 ('Ghana 2004'): Round 1 [May 23] (2004), Round 4 [Sep 18]...; 'Championship Playoff [Apr 3, 2005, Ohene Djan...; att: 40,000]' (cabeçalho partido em duas linhas); 'Relegation Playoff [Dec 19, ...]' depois da 1ª fase de 2004 e antes do 'Promotion/Relegation Playoff [Mar 18]' | SUGESTÃO: rodadas 1-3 em 2004; final 2005-04-03; desempate 2004-12-19; fonte: https://www.rsssf.org/tablesg/gha04.html ; mexer em: coleta/gha-1/ler_rsssf.py (INICIO_TEMPORADA de 2004/05 = maio de 2004) e o cabeçalho com data partido em duas linhas em rsssf_africa.rotulo_com_data",
     "https://www.rsssf.org/tablesg/gha04.html", "media", "coleta-africa"),
    ("AF2-N06", "nga-1", "B classificação / C jogos (barragem dentro da liga)", "2001", "Bendel United; Plateau United; Jasper United",
     "pacote: 3 jogos das 'Barrages [Dec 5, 6, 7]' (grupo B: Plateau United x Jasper United, Jasper United 2-1 Bendel United, Plateau United 1-1 Bendel United) na Fase única, rodada 30, em 2001-12-05; Bendel United (2ª divisão) 17º 'calculada (fora das tabelas publicadas)'; num_clubes 17",
     "RSSSF nig01: 'In October 2001, it was decided to extend the league to 18 clubs... the last four of first division will play with seconds of Division II. Barrages [Dec 5, 6, 7, Aper Aku Stadium, Makurdi]'; a tabela final tem 16 clubes (mesmo caso do NGA1-002) | SUGESTÃO: barragem como fase própria (ou fora do pacote) e Bendel United fora da classificação (16 clubes); fonte: https://www.rsssf.org/tablesn/nig01.html ; mexer em: coleta/nga-1/edicoes.py (FIM_PADRAO/fases de 2001: 'Barrages')",
     "https://www.rsssf.org/tablesn/nig01.html", "media", "coleta-africa"),
    ("AF2-N07", "tan-1", "C placar dado (regressão)", "2002", "Bandari; Polisi Morogoro",
     "pacote: 2002-06-15 Bandari x Polisi Morogoro 'awd' sem placar e observação cortada 'abd in 88' due to referee attack by' (em 03/12: 2-0 dado ao Bandari); gols da edição 302 -> 300",
     "RSSSF tanz02, linhas 237-238: 'Bandari awd Police [abd in 88' due to referee attack by' / '[Jun 16] Police players, awarded 2-0 to Bandari?]': a nota continua na linha que começa com a data seguinte | SUGESTÃO: placar dado 2-0 ao Bandari, com a dúvida da página ('?') na observação inteira; fonte: https://www.rsssf.org/tablest/tanz02.html ; mexer em: coleta/tan-1/explicacoes.py (CORRIGE) ou rsssf_africa.data_com_texto (continuação de nota)",
     "https://www.rsssf.org/tablest/tanz02.html", "baixa", "coleta-africa"),
]


def main():
    ids = [r["id"] for r in csv.DictReader(open(S + r"\abertos_AF2.csv", encoding="utf-8"))]
    assert sorted(ids) == sorted(x[0] for x in R), set(ids) ^ {x[0] for x in R}
    ordem = {i: n for n, i in enumerate(ids)}
    R.sort(key=lambda x: ordem[x[0]])
    with open(S + r"\reconf_AF2.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "situacao_nova", "nota"])
        w.writerows(R)
    cab = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao"
    with open(S + r"\novos_AF2.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab.split(","))
        for n in N:
            w.writerow(list(n) + ["aberto"])
    print(len(R), len(N))


if __name__ == "__main__":
    main()
