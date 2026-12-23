# RC6/OC2: grava reconf_OC2.csv e novos_OC2.csv no SCRATCH/RC6.
import csv
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
R = [
 ("NZL1-004", "aberto", "pacote igual ao de 10/12 nas finais: datas de 1993 (17/10), 1996 (19/05), 1996/97 (06/04), 1997/98 (18/04/1998), 2001 (08/09), 2003 (15/06) e 'após prorrogação' em 1993, 2012/13, 2015/16 e 2024 certos; falta a data do mata-mata de 1994 (semifinais, final preliminar e final Napier 1-3 North Shore, os 4 sem data); 3ª fonte tentada em 23/12: Wikipédia es 'Liga Nacional de Nueva Zelanda 1994' (só o ano) e ultimatenzsoccer Classics id1023/id927 (só jogos de 1994/95 da fase de liga): nenhuma dá o dia; no ar: não (o site não mostra datas de jogos)"),
 ("RC5-047", "corrigido", "tah-1 2003/04 AS Vénus 0-1 AS Pirae (rodada 7) sem data e com 'data: 15 ou 16/11 (RSSSF)' (antes herdava 2003-10-26); os 2 jogos do '[Oct 26?]' (Tefana x Manu-Ura, PTT x Dragon) ficam em 26/10 com 'data aproximada'; o leitor comum aceita '[Mon D or D]' (rsssf_oce._data_com_texto); já no banco (recarga de 16/12); banco/site: o site não mostra datas, nada a recarregar"),
 ("RC5-048", "corrigido", "os 15 exemplos conferidos no pacote: cok-1 2004 Tupapa 11-1 Titikaveka 22/09 (aprox.), 2001 Tupapa x Nikao e Puaikura x Avatiu sem data ('Nov ?'); tah-1 2006/07 Taravao x Tefana e Manu-Ura x Vénus 29/01/2007, Temanava x Pirae sem data ('May ?'), 2004/05 Vénus x Central sem data, 2002/03 Vénus x Manu-Ura 03/04/2003, 2008/09 rodada 18 em 07/02/2009; ncl-1 2002/03 rodada 12 em 15/02/2003, 2002 replay Poya x Auteuil 08/06, 2004/05 replay Koumac x Saint-Louis 26/02/2005, 2023 Wetr x Lössi e Gaïca x Magenta 06/08; fij-1 2003 Olympians x Navua 02/04, 2006 Labasa x Nasinu sem data; sol-1 2009/10 em 25/05; nzl-1 2000 Christchurch City x Napier 02/07; o texto de data saiu dos autores (3 gols-lixo da fij-1 2004 e 1 da tah-1 2002/03 sumiram); sobram formas que o leitor ainda não lê ('[date?]', '[dates?]', '[Jan]', '[Jun]', '[May 2]   texto;'): achado novo OC2-N01; banco: já recarregado (16/12); banco/site: o site não mostra datas"),
 ("RC5-049", "corrigido", "png-1 2014: Lae City e Admiralty Island citam 'Wikipédia (en), 2014 Papua New Guinea National Soccer League (a RSSSF não conta o replay)' na tabela publicada e na classificação (12 jogos, 22 e 10 pts); já no banco (classificacao_final.fonte); banco/site: o site não mostra a fonte da linha"),
 ("RC5-050", "corrigido", "nenhum 'None-None' nos 9 pacotes (fij-1 15, ncl-1 40, tah-1 25, nzl-1 5 viraram 'decidido fora de campo') nem no banco; resta que o placar em campo que está na nota ('originally 1-1', 'abandoned at 1-1') não entra e a nota de 2 linhas vai para o jogo de baixo: achado novo OC2-N02; banco/site: já recarregado (16/12)"),
]
with open(S + r"\reconf_OC2.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(R)

N = [
 ("OC2-N01", "varias (tah-1, ncl-1, fij-1, png-1, cok-1, sam-1)", "C datas (linhas de data que o leitor ainda não lê)",
  "tah-1 2001/02, 2005/06, 2006/07, 2014/15; ncl-1 2002/03, 2011; fij-1 2001, 2010; png-1 2013", "",
  "pacote: 19 jogos sob '[date?]', '[dates?]', '[date ?]', '[dates unknown]', '[Jan]', '[Apr]', '[Jun]' ou '[May 2]   texto;' herdam a data de cima: "
  "tah-1 2001/02 Pirae 6-0 Dragon e Dragon 2-0 Manu-Ura em 2001-12-09 ('[Jan]'); 2005/06 Temanava x Dragon (anulado) 2005-12-09 e Temanava x Central Sport (anulado) 2005-12-18; "
  "2006/07 Pirae 7-0 Vairao e Vénus 3-2 Manu-Ura 2006-10-23, Temanava 1-1 Tefana e Manu-Ura 2-1 Vairao 2006-11-02; 2014/15 Central Sport 4-2 Dragon 2015-01-24; "
  "ncl-1 2002/03 FC Koh 0-2 JS Tiéta 2002-11-30 e Magenta 3-0 Olympique Nouméa 2002-12-14 ('[Apr]'); 2011 Hienghène 3-2 Mouli 2011-04-16; "
  "fij-1 2001 Lautoka x Rewa (awd) e Navua 2-1 Labasa 2001-02-24 ('[dates unknown]'), Nasinu x Lautoka (awd) 2001-06-16 ('[Jun]'); 2010 Rewa 2-1 Nadi e Suva 0-2 Navua 2010-05-01 (a página dá May 2); "
  "png-1 2013 Welgris 1-2 Besta 2013-03-23 e Oro 0-1 Besta 2013-04-01. O texto da linha vai para o gols_texto do jogo de cima (12 jogos, também cok-1 2000 e sam-1 2001: 'date?', 'Apr', 'Dec', 'Sep'...) "
  "e na fij-1 2001 vira o gol 'Jun' do Lautoka no Lautoka 1-0 Navua (gols.csv; no site, na lista de artilheiros do Lautoka). Já era assim em 10/12 (o RC5-048 listou outras formas)",
  "RSSSF (cache da coleta; linhas de rsssf_oce.texto): tahiti02 31 '[Jan]'; tahiti06 116 e 129, tahiti07 83 e 92, tahiti2015 196 '[date?]'/'[date ?]'/'[dates?]'; newcal03 111 '[date?]' e 130 '[Apr]'; "
  "newcal2011 167 '[date?]'; fiji01 50 '[dates unknown]' e 142 '[Jun]'; fiji2010 215 '[May 2]   not taken any reserve players;'; png2012a 95 e 105 '[date?]' (lista em revisao/RC6/OC2/datas_nao_lidas_pacote_saida.txt) "
  "| SUGESTÃO: '[date?]', '[dates?]', '[date ?]', '[dates unknown]' e '[Mon]' (só o mês) zeram a data em vigor, com 'data desconhecida (RSSSF: ...)' (no '[Mon]', o mês na observação); "
  "'[Mon D]' seguido de texto sem ']' é a data + continuação da nota de cima (fij-1 2010: 2010-05-02); o texto não entra nos autores; apagar o gol 'Jun' (fij-1 2001 Lautoka 1-0 Navua); "
  "fonte: https://www.rsssf.org/tablesf/fiji01.html ; mexer em: coleta/comum-oceania/rsssf_oce.py _data_com_texto() e o ramo de autores ('ult_jogo ... _autores') de ler()",
  "https://www.rsssf.org/tablesf/fiji01.html", "baixa", "coleta-oceania", "aberto"),
 ("OC2-N02", "varias (nzl-1, ncl-1, fij-1, png-1, tah-1)", "C observação (nota de 2 linhas no jogo errado)",
  "várias (nzl-1 2006/07 a 2019/20; ncl-1 2002 a 2017; fij-1 2005 a 2018; png-1 2009/10 a 2022; tah-1 2004/05, 2009/10)", "",
  "pacote: 43 jogos com nota partida (lista em revisao/RC6/OC2/notas_quebradas_saida.txt): a 2ª linha da nota (escrita à direita do jogo de baixo) vira a observação do jogo de baixo ou entra no gols_texto: "
  "nzl-1 2017/18 Canterbury United 3-0 Hawke's Bay United obs \"ineligible player (Micah Lea'alafa)]\", 2018/19 Wellington Phoenix Reserves 3-1 Hawke's Bay United obs 'of terrorist attack in Christchurch]', "
  "2019/20 Hawke's Bay United 2-3 Auckland City obs 'Southern fielded ineligible player]', e os awd de cima ficam cortados ('awarded 0-3; originally 4-0,'); ncl-1 2017 três jogos com 'ineligible player]'; "
  "png-1 2010/11 três com 'Gigira used ineligible player]'; fij-1 2008-2010 gols_texto com 'Labasa used ineligib...'. Nos awd da fij-1, ncl-1 e tah-1 a nota não entra (importar: 'not esp') e a obs diz "
  "'decidido fora de campo' mesmo com o placar em campo na nota (fij-1 2003 Nadroga x Tavua 'originally 1-1'; 2006 Nasinu x Nadi 'originally 3-3'; ncl-1 2011 Mont-Dore x Magenta 'originally 2-4'; "
  "2023 Tiga x Horizon Patho 'abandoned at 1-1'). Já era assim em 10/12; o mesmo defeito do VIN1-010",
  "RSSSF nz2018 linhas 110-111 '[awarded 0-3; originally 3-1, Auckland fielded' / 'ineligible player (Micah Lea'alafa)]'; nz2019 186-187; nz2020 39-40; fiji03 111-112; newcal2023 192-193 "
  "| SUGESTÃO: juntar à nota do jogo com '[' aberto o texto da direita das linhas de baixo até o ']' (como no VIN1-010); nos awd, guardar a nota e ler 'originally X-Y' / 'abandoned at X-Y' como placar em campo; "
  "fonte: https://www.rsssf.org/tablesn/nz2018.html ; mexer em: coleta/comum-oceania/rsssf_oce.py _separa_b()/ler() e coleta/fij-1, ncl-1, tah-1/importar.py (obs dos jogos 'esp')",
  "https://www.rsssf.org/tablesn/nz2018.html", "baixa", "coleta-oceania", "aberto"),
 ("OC2-N03", "tah-1", "C autores (lixo no nome)", "2007/08", "AS Dragon",
  "pacote: gols.csv, 2007/08 AS Tamarii Temanava 0-1 AS Dragon (09/02/2008): autor 'Christian Shan Sei Faiv ~' (minuto 90); no site, na lista de artilheiros do AS Dragon",
  "RSSSF tahiti08 (linha 194 do texto): '[Christian Shan Sei Faiv ~90]' (minuto aproximado) | SUGESTÃO: autor 'Christian Shan Sei Faiv', minuto 90 (aproximado); "
  "fonte: https://www.rsssf.org/tablest/tahiti08.html ; mexer em: coleta/comum-oceania/rsssf_oce.py (leitura dos autores: tirar o '~' do minuto)",
  "https://www.rsssf.org/tablest/tahiti08.html", "baixa", "coleta-oceania", "aberto"),
 ("OC2-N04", "nzl-copa", "B clube (identidade)", "1971", "Waterside; Waterside Karori",
  "pacote: 1971 4ª fase Seatoun 3-2 'Waterside Karori' (fonte Ultimate NZ Soccer + RSSSF + Wikipédia); nas fases 2 e 3 de 1971 o mesmo clube é 'Waterside' (2-1 Naenae, 6-2 Adriatic); "
  "o Waterside Karori só existe desde a fusão de 1988 (coleta/nzl-copa/clubes_copa.py) e não tem nenhum outro jogo antes de 1988; igual no banco local",
  "RSSSF nz71 (linha 222 do texto): 'Seatoun 3-2 Waterside' (o vencedor do Waterside 6-2 Adriatic da linha 218); a Wikipédia en (1971 Chatham Cup) liga 'Waterside' ao artigo do Waterside Karori (pela regra da coleta, o link não decide) "
  "| SUGESTÃO: visitante 'Waterside' (Wellington); conferir os nomes 'Waterside Karori' do Ultimate NZ Soccer antes de 1988; fonte: https://www.rsssf.org/tablesn/nz71.html ; "
  "mexer em: coleta/nzl-copa/clubes_copa.py (regra por ano) ou explicacoes.py",
  "https://www.rsssf.org/tablesn/nz71.html", "media", "coleta-oceania", "aberto"),
]
with open(S + r"\novos_OC2.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    w.writerows(N)
print("ok", len(R), len(N))
