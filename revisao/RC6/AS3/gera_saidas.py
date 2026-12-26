"""RC6/AS3: grava SCRATCH/RC6/reconf_AS3.csv e novos_AS3.csv (reconferência de 25/12/2026, tha-1 e mas-1).
Uso: python revisao/RC6/AS3/gera_saidas.py <dir SCRATCH/RC6>"""
import csv
import sys

D = sys.argv[1]
F = "banco/site: falta recarga"
L = [
    ("THA1-001", "corrigido", "pacote (d008a76e): Air Force United (1996/97 a 2018; nomes Royal Thai Air Force/Air Force Central) separado do Uthai Thani (só 2023/24 a 2025/26); campeão 1997 e 1999 e vice 1998 e 2000 = Air Force United; 1996/97 7º, 2014 19º e 2018 18º (rebaixados) também; nenhum título com o Uthai Thani; o nome de exibição Air Force United (no lugar do Royal Thai Air Force da D-90) é decisão de 24/12 citada só no recado, não está em decisoes-guilherme.md; D-90 aplicada: sim; " + F),
    ("THA1-002", "corrigido", "pacote: Sinthana virou BBCU (1996/97 a 2003/04): campeão 1998 e vice 1997 com o BBCU, Sinthana/Chula-Sinthana como nomes de fonte em clubes.csv; D-91 aplicada: sim; " + F),
    ("THA1-003", "corrigido", "pacote: SET, BMA e Rattana Bundit = RBAC (vice 1996/97 RBAC; 2001/02 12º RBAC rebaixado); D-92 aplicada: sim; " + F),
    ("THA1-004", "corrigido", "pacote: um clube só Sisaket (2010-2017; Esan United 2012 e Sisaket United 2014-2017 como nomes de fonte); os cadastros Esan United e Sisaket United sumiram; D-93 aplicada: sim; " + F),
    ("THA1-006", "corrigido", "pacote: os 11 jogos de 2002/03 a 2006 com o mando do Soccerway, mesma data e placar invertido (ex.: 12/11/2002 Krung Thai Bank 1-1 Port; 22/03/2003 Port 1-3 Air Force United; 17/06/2006 Krung Thai Bank 2-2 TTM); " + F),
    ("THA1-007", "corrigido", "pacote: 12 dos 13 invertidos (2011 MTU x Police, TTM x TOT, SPC x Army 24/12, MTU x Buriram e o Esan x TOT de 10/12 pela THA1-008; 2014 os 4; 2018 Navy x MTU; 2019 os 2); o 2012 Police United x BG (10/10) fica, com nota, e não é erro: o Soccerway dá o BG mandante nos dois jogos do par (07/04 2-0 em data/cache/sw-tha-1/feed_2012_p2.txt e 10/10 1-3 no cache da 1ª revisão); " + F),
    ("THA1-008", "corrigido", "pacote: 28/05/2011 Sisaket (Esan) 2-0 TOT, 10/12/2011 TOT 0-0 Sisaket, 04/06/2011 Army United 3-3 Samut Prakan City, 04/01/2012 TOT 1-0 Samut Songkhram (era 22/01 Samut Songkhram 0-1 TOT); " + F),
    ("THA1-009", "corrigido", "pacote: 23/08/2014 PTT Rayong 2-0 Chainat, 24/08/2014 Samut Songkhram 0-2 SPSP e Suphanburi 2-0 Sisaket, 04/08/2018 Chiangrai 1-1 Air Force United, 10/02/2021 Nakhon Ratchasima 1-0 Ratchaburi; " + F),
    ("THA1-011", "corrigido", "pacote x transfermarkt (cache THA1; revisao/RC6/AS3/rodadas_tm_rc6.py): 2019, 2020/21, 2021/22, 2023/24 e 2024/25 agora sem diferença (eram 3, 2, 16, 6 e 2); 2016 tem a rodada 1 (9 jogos; 'Round 1 [postponed from Feb 26-28]' da RSSSF) e fica com a numeração oficial da RSSSF (36 jogos diferem do transfermarkt, que numera pelo calendário): resolve o 'não há rodada 1'; 2011 x Soccerway: 4 -> 2 diferenças; " + F),
    ("THA1-012", "corrigido", "pacote: hora do ogol na hora da Tailândia (2023/24 Nakhon Pathom x Port 19:00; 2009 06:00 -> 16:00); 3.195 jogos com hora (perdeu a hora só o 13/09/2020 Port x Police Tero, placar dado pela RSSSF); " + F),
    ("THA1-013", "corrigido", "pacote: nota nos 6 jogos de janeiro de 1997 (TOT x Bangkok Bank 08 e 09/01; bloco '23/25- 1-97', Port e Navy com 2 jogos em 23/01) e na observação da edição; a varredura ainda acusa os 2 clubes com 2 jogos em 23/01, como esperado; " + F),
    ("THA1-015", "corrigido", "pacote: os 13 com situacao rebaixado e o motivo (1996/97 13º-18º, redução para 12; 1997 Police na repescagem e Navy; 1999 Army; 2001/02 Navy, Police e RBAC, redução para 10; 2010 Bangkok United na repescagem); " + F),
    ("THA1-016", "corrigido", "pacote: observação de saída no Thai Farmers Bank 2000 (desfeito), Krung Thai Bank 2008 (vaga vendida ao Bangkok Glass), Saraburi 2015 (saiu) e PTT Rayong 2019 (desfeito); " + F),
    ("THA1-017", "corrigido", "pacote: 2014 Muangthong -9 e Port -9 com o motivo (briga das torcidas, Wikipédia en 2014); 2008 Customs United 5-5-20 18-39 20 pontos sem ajuste, 16º e rebaixado: confere com a th 2551 (cache THA1: '30 || 5 || 5 || 20 || 18 || 39 || -21 || 20'), com a tabela da en (sem ajuste) e com os 30 jogos do pacote (5-5-20, 18-39); os 17 da RSSSF não fecham com o 5-5-20 dela; " + F),
    ("THA1-018", "corrigido", "pacote: 1996/97 Air Force United 48-35 e Singha-Thamrongthai 26-101 (Wikipédia en e th), com a nota; Sinthana/BBCU 45-45 e Police 53-39 ficam; tabelas_publicadas com os da RSSSF; nota nova: a tabela da federação (tpl1996) também não fecha; " + F),
    ("THA1-021", "aberto", "pacote: 31 artilheiros em 28 temporadas; conferi 1997 Worrawoot Srimaka 17 (FAT tpl1997: 'ดาวซัลโวประจำฤดูกาล วรวุธ ศรีมะฆะ (เทโรศาสน) จำนวน 17'; lista da th ไทยลีก: 17), 2010 Kengne Ludovick 17 e 2011 Franck Ohandza 19 (lista da th ไทยลีก: ลูโดวิด ทาคาม 17 e แฟรงค์ โอฮานด์ซา 19, mais a lista da en: as duas fontes que a sugestão aceitava; o transfermarkt não tem 2010 e 2011, as páginas do cache redirecionam para 26/27); falta 2025/26, e o motivo 'só uma fonte' não é verdadeiro: o artigo en da temporada que a própria coleta baixou (data/coleta/tha-1/wikipedia/temporadas/2025-26.txt: 'top_goalscorer = Guilherme Bissoli (23 goals)', tabela 'As of 10 May 2026', fim da temporada) e o transfermarkt 25/26 (data/cache/revisao/RC6/AS3/tm_artilheiros_2025.html: Bissoli 23) conferem; a lista da th ainda não tem 2025/26; D-75 aplicada: parcial; no ar: não"),
    ("MAS1-001", "corrigido", "pacote: 1995 com a linha inteira: Pahang 28 20-5-3 46-23 65, Selangor 54, Sarawak 54, Kedah 45, Sabah 44, Johor FA 42, Perak 40, Terengganu 39, Brunei 36, Perlis 32, NS 30, KL 28, Melaka 26, Penang 24, Kelantan 23; pontos_vitoria 3; tabelas_publicadas igual; o campeão (Pahang) não mudou; " + F),
    ("MAS1-002", "corrigido", "pacote: 1990 pontos_vitoria 2; Selangor 25 (campeão), Singapore 25, Perak 24, Johor 20 (4º, nota: o 8-3-7 dá 19), KL 19 (5º), Kedah 19, Pahang 18, Sabah 15, Perlis 11, Sarawak 5; tabelas_publicadas igual; " + F),
    ("MAS1-003", "corrigido", "pacote: rebaixado com o motivo em todos os da lista (1988 10º-17º; 1989 Penang e Kelantan; 1990 Perlis e Sarawak; 1992 Sabah; 1997 Johor e Kelantan; 1999 Kedah; 2003 JDT, Melaka Telekom e Kelantan; 2004 Sarawak e Kedah; 2011 Sri Pahang e Perlis; 2012 Sarawak, Kedah e Sabah; 2015 ATM) e mais o Melaka United 2006/07 (Wikipédia en, no recado); rebaixados 43 -> 70; D-18 aplicada: sim; " + F),
    ("MAS1-004", "corrigido", "pacote: 2009 Sri Pahang 13º sem marca, nota 'rebaixado em campo e readmitido' (RSSSF malay09); D-18 aplicada: sim; " + F),
    ("MAS1-005", "corrigido", "pacote: 2020 PDRM 11 0-2-9 5-29, -1 ponto, ajuste -3 (salários atrasados, ms), rebaixado; " + F),
    ("MAS1-006", "corrigido", "pacote: 14/07/2001 Melaka United 2-1 Kelantan (gols da edição 361 -> 362); " + F),
    ("MAS1-007", "corrigido", "pacote: as 15 datas: 26/05/2009 Kelantan x Plus; os 7 de 17/07/2010; 21/02, 12/04 e 28/10/2017; 09/03/2018; 27/04, 14/06 e 16/07/2019 (placar da RSSSF junto nos 3 casos); " + F),
    ("MAS1-008", "corrigido", "pacote: 1993 Perak 23-13 (era 3-13); " + F),
    ("MAS1-009", "corrigido", "pacote: Kelantan Darul Naim virou Kelantan The Real Warriors (2023 12º e 2024/25 13º), cadastro único; D-97 aplicada: sim; " + F),
    ("MAS1-010", "corrigido", "pacote: 1988 17º ATM, com o nome da época Air Force na observação; o Royal Malaysian Air Force sumiu de clubes.csv; D-96 aplicada: sim; " + F),
    ("MAS1-011", "corrigido", "pacote: 2004 Indra Putra Mahayuddin (Sri Pahang) 15, sozinho; nenhum 'Mahayudin' em gols.csv; " + F),
    ("MAS1-012", "corrigido", "pacote: nenhum ' og' no nome do jogador; gols contra 13 -> 24 (os 11); " + F),
    ("MAS1-013", "corrigido", "pacote: observação de saída nos 22 (Sabah 1985/86, com nota na edição de 1986; 1994 Singapore; 2002 NS Chempaka; 2005/06 Selangor MPPJ; 2006/07 Melaka Telekom; 2007/08 DPMM; 2009 Kuala Muda e UPB; 2010 Plus; 2011 Harimau Muda A; 2015 Lions XII; 2017 Felda e T-Team; 2022 PJ City, Melaka e Sarawak United; 2023 Kelantan; 2024/25 Perak, Kedah e Sri Pahang); o Melaka United 2006/07 virou rebaixado (MAS1-003); " + F),
    ("MAS1-014", "corrigido", "pacote: 2013 Perak 7º (29) e PKNS 8º (28); tabelas_publicadas com a ordem da RSSSF; " + F),
    ("MAS1-015", "corrigido", "pacote: pontos_vitoria 1986 3, 1987 3, 1991 2, 1995 3, 1999 3; 1982 num_clubes 16, com a observação (3 primeiros, 5 do 4º-8º sem ordem e os outros 8); " + F),
    ("MAS1-016", "corrigido", "pacote: hora do ogol na hora da Malásia (24/02/2023 JDT x Terengganu 21:00; +11 h, +10 h no horário de verão do Brasil); mas 7 jogos perderam a hora, não 1 como diz o recado (achado novo AS3-N01); " + F),
    ("MAS1-017", "corrigido", "pacote: 09/05/2017 Sarawak 1-1 Selangor e PKNS 4-4 Kedah, 20/04/2019 JDT 3-1 PKNS (ogol, transfermarkt e Soccerway); " + F),
    ("MAS1-018", "aberto", "pacote igual (os 4 pares de 1997 e 1998 com o mesmo mandante); o motivo 'sem 2ª fonte' não é verdadeiro: o arquivo dimos tem a Liga Perdana 1997 e 1998 com data, placar e estádio (https://malaysiafootball-dimos.blogspot.com/search/label/Liga%20Malaysia%201997 e .../Liga%20Malaysia%201998; cache data/cache/revisao/RC6/AS3/dimos_label_1997.html e _1998.html; trechos em revisao/RC6/AS3/mas1_018_trechos.txt) e dá o outro mando, com a mesma data e o mesmo placar: 09/08/1997 Kelantan 0-1 Brunei (Std Sultan Mohamed IV, Kota Bharu), 02/09/1997 Perak 2-1 Selangor (Std Perak, Ipoh), 04/04/1998 Olimpik 2000 0-0 Brunei (Std Merdeka, KL), 09/05/1998 Negeri Sembilan 1-1 Brunei (Std Tuanku Abdul Rahman, Paroi); dá para fazer a SUGESTÃO: inverter os 4, com nota; no ar: não"),
    ("MAS1-019", "corrigido", "pacote: 1989 com os 72 jogos do dimos (25 -> 72); 01/07 Selangor 0-3 KL e 05/07 Pahang 2-1 Johor como no dimos, com nota; Kelantan 1989 gols contra 26 -> 25; D-98 aplicada: sim; " + F),
    ("MAS1-021", "corrigido", "pacote: 16 linhas; novas 1994 Hashim Mustapha 25, 1995 Scott Ollerenshaw 22, 1997 Laszlo Repasi 19, 1999 Azman Adnan 13, 2024/25 Bergson 32 (RSSSF + ms) e 2017-2022 (transfermarkt + ms); de fora 2005/06-2016 (motivo verdadeiro: as páginas do transfermarkt em data/cache/tmart-mas-1/ estão vazias até 2015, e 2016 só tem 2 gols) e 2023 (22 x 23); 2025/26 não é citada (a RSSSF malay2026 não tem artilheiros); D-75 aplicada: sim; " + F),
    ("MAS1-022", "aberto", "pacote: 1987 com os 136 jogos e a tabela do dimos e 1989 com os 72 (D-98); 1986, 1988, 1990, 1991 e 1992 de fora, com o motivo na observação da edição (ex.: 1990 '88 jogos ... refazem a tabela de 7 dos 10 clubes'), motivo verdadeiro pela D-98; falta a nota de 2011 e 2012 que o recado diz existir: edicoes.csv e conferencia.csv de 2011 e 2012 sem observação; e a 'decisão do Guilherme de 24/12, opção A' para 2011 e 2012 não está em decisoes-guilherme.md; D-98 aplicada: sim; no ar: não"),
]
ent = [r["id"] for r in csv.DictReader(open(f"{D}/abertos_AS3.csv", encoding="utf-8"))]
assert sorted(ent) == sorted(x[0] for x in L), set(ent) ^ {x[0] for x in L}
with open(f"{D}/reconf_AS3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(L)

N = [
    ("AS3-N01", "mas-1", "C hora", "2009; 2016; 2017", "",
     "pacote: 7 jogos do ogol que tinham hora no pacote da 1ª revisão (f3bef587c) estão sem hora: 2009 Perlis x Perak (21/03, era 10:45), Kedah x Kelantan (04/04, 09:45), Kedah x Sri Pahang (28/04, 10:00), Kelantan x Plus FC (26/05, 09:45); 2016 JDT x Sarawak (20/04, 20:00); 2017 Selangor x Felda United (17/02, 11:00), JDT x PKNS (15/04, 10:00); o recado diz '1 jogo ficou sem hora'",
     "a conversão da MAS1-016 (hora de Brasília -> hora da Malásia) apagou a hora destes 7 (em 2 deles a data foi trocada pela da RSSSF; nos outros 5 não há nota) | SUGESTÃO: a hora do ogol convertida (+11 h; +10 h no horário de verão do Brasil) também nestes 7, ou nota dizendo por que ficam sem hora; fonte: https://www.ogol.com.br (calendário da liga malaia; data/coleta/mas-1/ogol/); mexer em: coleta/mas-1/importar.py (conversão da hora do ogol)",
     "https://www.ogol.com.br", "baixa", "coleta-asia", "aberto"),
    ("AS3-N02", "tha-1", "pacote no disco x commit", "1996/97 a 2025/26", "",
     "pacote: o data/coleta/tha-1/pacote/ no disco (25/12, 10:48) não é o do commit d008a76e: gols.csv 167 -> 10.334 gols com autor, partidas.csv reescrito (+1 jogo em 2001/02, 131 -> 132), artilheiros 31 -> 32, edicoes, conferencia e classificacao_final mudados; coleta/tha-1/explicacoes.py, importar.py e relatorio.py modificados; site_oficial.py, tm_rodadas.py, data/coleta/tha-1/thaileague/ e transfermarkt/ sem commit",
     "o recado de 25/12 diz que as pendências de fonte do multiagente (lote 1, com a tha) 'ficaram fora do git' e só voltam com ordem do Guilherme; esta reconferência usou o commit (git show HEAD), não o disco | SUGESTÃO: o agente 1 recarrega a tha-1 pelo commit d008a76e, não pelo disco, até essas mudanças passarem pela revisão; a coleta guarda essas mudanças fora da pasta do pacote (ou num worktree/ramo próprio) para ninguém carregá-las por engano; fonte: git status e git diff --stat -- data/coleta/tha-1 (25/12/2026); mexer em: data/coleta/tha-1/pacote/ (cópia de trabalho)",
     "git status (25/12/2026)", "media", "coleta-asia", "aberto"),
]
with open(f"{D}/novos_AS3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(N)
print(len(L), len(N))
