"""RC6 AF3: grava SCRATCH/RC6/reconf_AF3.csv e SCRATCH/RC6/novos_AF3.csv (texto decidido à mão, a partir de
reg_<slug>.txt, tm3.txt e ano_suspeito.txt desta pasta). Uso: python -I revisao/RC6/AF3/gravar_saidas.py"""
import csv
from pathlib import Path

SCRATCH = Path(r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub"
               r"\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6")

RECONF = [
    ("EGY1-001", "aberto",
     "2019/20 corrigido (tm 269/272 datas iguais, 0 casado só com o ano diferente; 103 jogos em 2020; 0 clube com 2 jogos no "
     "dia) e 3 adiados de 2018/19 em 2019-07; nas outras 14 edições 0 fora da janela. Falta 1 jogo: 2018/19 r34 Al-Ahly 1-0 "
     "Zamalek em 2018-07-28, antes da rodada 1 (2018-07-31); egy2019 'Round 34 ... [Jun 3] ... [Jul 28] Ahly 1-0 Zamalek' = "
     "2019-07-28 (em 03/12 estava 2020-07-28; o acerto de 10/12 levou para 2018 e o de 15/12 não pegou). no ar: sim"),
    ("MAR1-003", "corrigido",
     "2019/20: rodadas 22-30 em ago-out/2020 (FUS Rabat 1-1 Raja Béni Mellal 2020-09-13; Raja 2-1 FAR Rabat 2020-10-11), "
     "2019: 79 / 2020: 162 jogos, 0 clube com 2 jogos no dia (eram 3); as outras 16 edições seguem com 0 fora da janela; "
     "tm 2010/11, 2015/16, 2020/21, 2024/25 iguais ao 773deb0b. banco/site: falta recarga"),
    ("TUN1-001", "corrigido",
     "2010/11 r24-26 em 2011-07-03/06/10 (tm 174/182 datas iguais, 0 só com o ano diferente; antes 21) e 2019/20 r17-26 em "
     "ago-set/2020 (tm 151/156, antes 54 só com o ano diferente); 0 fora da janela e 0 clube com 2 jogos no dia nas 10 "
     "edições; tm 2024/25 208/210 igual. banco/site: falta recarga"),
    ("RC5-072", "corrigido",
     "egy 2019/20: r20-34 e adiados em ago-out/2020 (Aswan x Zamalek r28 2020-09-18), 2019: 90 / 2020: 216; tm 269 de 272 "
     "datas iguais (as 3 outras já diferiam); 0 clube com 2 jogos no mesmo dia (eram 16). banco/site: falta recarga"),
    ("RC5-073", "corrigido",
     "tun 2010/11 r24-26 em 2011-07 (21 jogos); 2019/20 r17-26 em 2020-08/09 (63; Stade Tunisien x JS Kairouan r18 "
     "2020-08-08); 1986/87 r26 (7) em 1987-07-04; 0 clube com 2 jogos no dia. banco/site: falta recarga"),
    ("RC5-074", "corrigido",
     "alg 1990/91 r28-30 em 1991-09-18, 09-21 e 10-01 (24); 1991/92 r30 em 1992-10-12 (8); 1992/93 r28-30 em 1993-10-11/14/21 "
     "(24); rodadas em ordem, 0 fora da janela. banco/site: falta recarga"),
    ("RC5-075", "corrigido",
     "sdn 2019/20: r27-34 em set-out/2020 e adiados das r23-26 em 2020-10-20; Al-Hilal de Al-Fasher 0-0 Al-Hilal de Omdurman "
     "(r9) em 2020-10-18 (ano da página); 2019: 135 / 2020: 137; 0 clube com 2 jogos no dia (eram 20). banco/site: falta recarga"),
    ("RC5-079", "corrigido",
     "0 nome com aspa sem par nas 14 ligas da África; egy '\"Henkesh\"' (5), '\"Shikabala\"' (3), '\"Hamada Shannah\"' (3) e "
     "mais 23; cod '\"Patou\" Kabangu Mulota' (7) e '\"King\"' (3). banco/site: falta recarga"),
    ("RC5-080", "aberto",
     "Voltaram os autores do parecer (alg MC Oran 0-3 OMR El Annasser com Nabil Hemani 45 e 57, USM Annaba 4-1 CS "
     "Constantine, RC Kouba 3-3 CA BBA, GC Mascara 1-2 MC Alger; ang 2005 os 6 jogos; cod Mbilingos 1-6 Mazembe e Maniema 1-2 "
     "Mazembe) e 0 'result stood'/'revoked' como jogador. Falta: tun 2010/11 Olympique Béja 2-1 AS Marsa ficou sem nenhum "
     "autor (saíram Nidhal Nefzi 70 e Fakhreddine Galbi 71; a página separa os lados: '[Nidhal Nefzi 70, Fakhreddine Galbi "
     "71; ... Amir Bouzgarou 7]', tun2011 linhas 312-313; a coleta diz que não separa); cod gols_texto ainda com texto de nota "
     "em 5 jogos (2001 Lupopo x DCMP 'the match was originally scheduled for Oct 14...', 2007/08 Maniema x New Soger e volta "
     "'match cancelled...', 2008/09 Vita x Lupopo 'as this was officially the home match...', 2023/24 AC Rangers x Les Aigles "
     "'match initially stopped by referee after 87''). no ar: sim"),
    ("RC5-081", "corrigido",
     "rsa 1993: 20º Welkom Eagles 38 J 8 pts 'rebaixado' (rebaixados Dynamos, Jomo Cosmos, Santos e Welkom Eagles, como a "
     "zaf93). banco/site: falta recarga"),
    ("RC5-085", "aberto",
     "Piorou: as rodadas 1-3 continuam em 2005 (Asante Kotoko 4-1 Brong Ahafo 2005-05-23) e agora as rodadas 4-14 (90 jogos, "
     "que estavam certas em 2004 no 773deb0b) também foram para 2005 (2005-09-18 a 11-21); os 117 jogos de 2004/05 estão "
     "em 2005; Final Hearts 1-0 Kotoko segue 2005-03-13 (página: 'Championship Playoff [Apr 3, 2005'); desempate Okwahu 1-0 "
     "Hasaacas segue 2005-12-19 (deve ser 2004-12-19). Ver AF3-N01. no ar: sim (r1-3, final e desempate; r4-14 só no pacote)"),
    ("RC5-087", "corrigido",
     "tan 2002-06-15 Bandari 2-0 Polisi Morogoro 'awd' com a observação inteira (\"abd in 88' due to referee attack by Police "
     "players, awarded 2-0 to Bandari?\"); gols da edição 300 -> 302. banco/site: falta recarga"),
]

NOVOS = [
    ("AF3-N01", "gha-1", "C datas (ano errado; regressão do acerto de ano de 15/12)", "2004/05",
     "todos (Hearts of Oak, Asante Kotoko, Okwahu United, Hasaacas...)",
     "pacote: os 117 jogos de 2004/05 em 2005: rodadas 1-3 (24) de 2005-05-23 a 06-13, rodadas 4-14 (90) de 2005-09-18 a "
     "2005-11-21, Final Hearts of Oak 1-0 Asante Kotoko 2005-03-13, desempate Okwahu United 1-0 Hasaacas 2005-12-19. No "
     "773deb0b as rodadas 4-14 estavam certas em 2004 (2004: 90, 2005: 27); o commit c2b02e7a ('RC5-085 corrigido, 90 jogos') "
     "moveu as 90 para 2005",
     "RSSSF gha04 ('Ghana 2004'): Round 1 [May 23], Round 4 [Sep 18] ... Round 14 [Nov 20-21] de 2004; 'Relegation Playoff "
     "[Dec 19' antes do 'Promotion/Relegation Playoff [Mar 18'; 'Championship Playoff [Apr 3, 2005' (a ficha da coleta também "
     "diz 'abril de 2005') | SUGESTÃO: rodadas 1-14 em 2004 (2004-05-23 a 2004-11-21), desempate 2004-12-19, final "
     "2005-04-03, 3º lugar 2005-03-13; fonte: https://www.rsssf.org/tablesg/gha04.html ; mexer em: coleta/gha-1/ler_rsssf.py "
     "INICIO_TEMPORADA['2004/05'] = (5, 23) (o acerto pela janela põe as rodadas de maio-junho no ano de fim e o "
     "rsssf_africa._rodadas_em_ordem empurra o resto atrás) e o cabeçalho com data partido em duas linhas "
     "(rsssf_africa.rotulo_com_data)",
     "https://www.rsssf.org/tablesg/gha04.html", "media", "coleta-africa", "aberto"),
    ("AF3-N02", "tun-1", "C observação (nota em duas colunas leva o autor para a observação; regressão)",
     "tun-1 2010/11; rsa-1 2006/07; cod-1 2006/07; tan-1 2007/08", "AS Marsa; Wits University; AS Kabasha; Simba",
     "pacote: tun 2010/11 AS Marsa awd Stade Tunisien obs \"... actual score 1-1 but Marsa used ineligible Kwasy Marisal 70]"
     "                      player (Hassene Bejaoui)\"; rsa 2006/07 Wits University x Bloemfontein Celtic obs \"... threat "
     "of Moses Spandeel 14]                              lightning\"; cod 2006/07 AS Kabasha awd AS Vita Club obs \"... "
     "Kabasha fielded ineligible Kabengele 34]                     player Ikuku Ajiribonda\" (tun, rsa e cod novos depois de "
     "773deb0b; tan 2007/08 Simba x Coastal Union já tinha lixo e segue com 'Uhuru Selemani 37]')",
     "a regra nova de nota em duas colunas (b92c5b59) junta a linha de autores da coluna da esquerda com a nota da direita; "
     "ex. tun2011 linhas 447-449: 'AS Marsa awd Stade Tunisien [awarded 0-2; actual score 1-1' / '[Bilel Ben Messaoud 63pen;  "
     "but Marsa used ineligible' / 'Kwasy Marisal 70]   player (Hassene Bejaoui)]' | SUGESTÃO: observação 'awarded 0-2; "
     "actual score 1-1 but Marsa used ineligible player (Hassene Bejaoui)' (o 'Kwasy Marisal 70' é autor, não nota); o "
     "mesmo nos outros 3; fonte: https://www.rsssf.org/tablest/tun2011.html ; mexer em: coleta/comum-africa/rsssf_africa.py "
     "(continuação de nota em duas colunas: cortar o pedaço da coluna esquerda até o ']')",
     "https://www.rsssf.org/tablest/tun2011.html", "baixa", "coleta-africa", "aberto"),
    ("AF3-N03", "egy-1", "D autores (nota da página gravada como jogador)", "1999/00", "El-Mansoura",
     "pacote gols.csv: 1999/00 El-Mansoura 3-1 Dina Farms (1999-11-17) com o jogador 'one scorer missing' (sem minuto) do "
     "El-Mansoura; igual no 773deb0b (não é regressão)",
     "RSSSF egy00 linha 211: '[Walid Abdullatif 52, 57, one scorer missing; Majdi Mohamed 87]' | SUGESTÃO: gol sem autor "
     "(não gravar 'one scorer missing' como jogador), como o RC5-080 pede para 'result stood'; fonte: "
     "https://www.rsssf.org/tablese/egy00.html ; mexer em: coleta/egy-1/autores.py _limpa_jogador() (e as cópias)",
     "https://www.rsssf.org/tablese/egy00.html", "baixa", "coleta-africa", "aberto"),
    ("AF3-N04", "cod-1", "C jogo repetido (mesmo dia, mesmos clubes)", "2006/07", "AS Kabasha; DC Motema Pembe",
     "pacote: 2006/07 Fase final r9, dois jogos AS Kabasha x DC Motema Pembe em 2007-08-12, os dois sem placar (n/p), um com "
     "a observação 'DCMP were late for the match in Aug 12 due refused to play on Aug 13' e o outro vazio (igual em 773deb0b e "
     "fd10782e, com a nota cortada)",
     "RSSSF zaire07: 'Kabasha n/p DCMP [DCMP were late for the match in Aug 12 due' / '[Oct 3, in Lukala, closed doors]  "
     "to a delay with their flight; Kabasha' / 'Kabasha n/p DCMP  refused to play on Aug 13]': é o mesmo jogo marcado de "
     "novo para 3/10 e de novo não jogado | SUGESTÃO: 2º registro em 2007-10-03 (em Lukala, portões fechados) e a nota "
     "inteira ('DCMP were late for the match in Aug 12 due to a delay with their flight; Kabasha refused to play on Aug "
     "13'), ou um registro só; fonte: https://www.rsssf.org/tablesz/zaire07.html ; mexer em: coleta/cod-1/explicacoes.py "
     "(CORRIGE) ou rsssf_africa (cabeçalho de data dentro da nota em duas colunas)",
     "https://www.rsssf.org/tablesz/zaire07.html", "baixa", "coleta-africa", "aberto"),
]

with open(SCRATCH / "reconf_AF3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(RECONF)
with open(SCRATCH / "novos_AF3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    w.writerows(NOVOS)
print(len(RECONF), len(NOVOS))
