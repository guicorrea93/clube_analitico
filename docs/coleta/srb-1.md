# Campeonato Sérvio — coleta de dados

Gerado por `python coleta/srb-1/importar.py`. Pacote em `data/coleta/srb-1/pacote/`.

**Edições:** 34, de 1992/93 a 2025/26: a liga do país depois da dissolução da Iugoslávia. A Primeira Liga da RF Iugoslávia (1992/93 a 2001/02), a da Sérvia e Montenegro (2002/03 a 2004/05), a SuperLiga da Sérvia e Montenegro (2005/06) e a SuperLiga da Sérvia (desde 2006/07). Os clubes de Montenegro jogaram até 2005/06 (país MNE). Ficam de fora a liga iugoslava de 1923 a 1991/92 (a competição seguinte, yug-1), as barragens com a 2ª divisão e 2026/27.

**Total:** 9800 jogos (7785 com data, 5258 com a hora local, 7826 com rodada), 24879 gols, 65 clubes. Sem a ESPN e sem o football-data (não têm a liga sérvia): sem autores dos gols nem cartões.

**Fontes:**
- ogol (zerozero: "liga-jugoslava", "liga-servia-e-montenegro" e "liga-servia"): base dos jogos em 1999/00 e desde 2003/04, com data, hora (no horário de Brasília; no pacote, a hora local da Sérvia) e rodada (as outras edições vêm vazias); calendários em `data/cache/ogol-srb-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992/93 a 1998/99 e de 2000/01 a 2002/03, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, bônus, notas);
- RSSSF: a página de cada temporada (tablesj/joeg93.html a joeg06.html, tabless/serv07.html a serv2026.html): as tabelas e, de 1995/96 a 2002/03, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas; desde 1999/00, voto na conferência do ogol); a lista de campeões (joegchamp.html) e a de artilheiros (joegtops.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo. Pontos: 2 por vitória até 1994/95, 3 desde 1995/96.

**Formatos:** pontos corridos (turno e returno; em 2007/08 e 2008/09, três turnos). De 1993/94 a 1995/96, a 1ª divisão em duas ligas de 10 (IA e IB), com outono e primavera e troca de clubes no inverno, e pontos de bônus na primavera; em 1996/97 e 1997/98, IA e IB de 12 em três turnos (a classificação traz a IA e depois a IB). 2006/07 e desde 2015/16 (menos 2019/20 e 2020/21): fase regular e depois o grupo do título e o de rebaixamento (de 2015/16 a 2018/19, com a metade dos pontos da fase regular). 1998/99: parado depois da 24ª rodada pelos bombardeios da OTAN, com o Partizan declarado campeão e sem rebaixamento.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 47 tabelas, confronto direto em 16, número de vitórias em 2).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992/93 | 19 | 342 | 921 | 0 | 2 / 0 | Partizan | — |
| 1993/94 | 20 | 360 | 919 | 0 | 4 / 2 | Partizan | — |
| 1994/95 | 20 | 360 | 950 | 0 | 7 / 0 | Red Star Belgrade | — |
| 1995/96 | 20 | 360 | 974 | 0 | 8 / 0 | Partizan | — |
| 1996/97 | 24 | 396 | 1032 | 0 | 3 / 1 | Partizan | — |
| 1997/98 | 24 | 396 | 1079 | 0 | 2 / 2 | Obilić | — |
| 1998/99 | 18 | 216 | 616 | 0 | 2 / 0 | Partizan | — |
| 1999/00 | 21 | 420 | 1094 | 0 | 1 / 1 | Red Star Belgrade | — |
| 2000/01 | 18 | 306 | 869 | 0 | 2 / 0 | Red Star Belgrade | — |
| 2001/02 | 18 | 306 | 771 | 0 | 2 / 0 | Partizan | — |
| 2002/03 | 18 | 306 | 793 | 0 | 1 / 1 | Partizan | — |
| 2003/04 | 16 | 240 | 567 | 0 | 1 / 1 | Red Star Belgrade | — |
| 2004/05 | 16 | 240 | 624 | 0 | 2 / 0 | Partizan | — |
| 2005/06 | 16 | 240 | 568 | 0 | 2 / 0 | Red Star Belgrade | Budućnost Podgorica -3 pontos |
| 2006/07 | 12 | 192 | 429 | 0 | 6 / 0 | Red Star Belgrade | — |
| 2007/08 | 12 | 198 | 452 | 0 | 1 / 1 | Partizan | — |
| 2008/09 | 12 | 198 | 420 | 0 | 2 / 0 | Partizan | — |
| 2009/10 | 16 | 240 | 534 | 0 | 2 / 0 | Partizan | — |
| 2010/11 | 16 | 240 | 505 | 0 | 1 / 1 | Partizan | — |
| 2011/12 | 16 | 240 | 527 | 0 | 2 / 0 | Partizan | — |
| 2012/13 | 16 | 240 | 570 | 0 | 2 / 0 | Partizan | — |
| 2013/14 | 16 | 240 | 557 | 0 | 2 / 0 | Red Star Belgrade | — |
| 2014/15 | 16 | 240 | 557 | 0 | 2 / 0 | Partizan | — |
| 2015/16 | 16 | 296 | 708 | 0 | 6 / 0 | Red Star Belgrade | Spartak Subotica -2 pontos |
| 2016/17 | 16 | 296 | 718 | 0 | 6 / 0 | Partizan | — |
| 2017/18 | 16 | 296 | 802 | 0 | 6 / 0 | Red Star Belgrade | Red Star Belgrade -2 pontos; Partizan -2 pontos |
| 2018/19 | 16 | 296 | 697 | 0 | 6 / 0 | Red Star Belgrade | — |
| 2019/20 | 16 | 240 | 665 | 0 | 2 / 0 | Red Star Belgrade | — |
| 2020/21 | 20 | 380 | 1024 | 0 | 2 / 0 | Red Star Belgrade | — |
| 2021/22 | 16 | 296 | 758 | 0 | 6 / 0 | Red Star Belgrade | — |
| 2022/23 | 16 | 296 | 718 | 0 | 5 / 1 | Red Star Belgrade | Kolubara -6 pontos |
| 2023/24 | 16 | 296 | 820 | 0 | 6 / 0 | Red Star Belgrade | — |
| 2024/25 | 16 | 296 | 853 | 0 | 6 / 0 | Red Star Belgrade | Tekstilac Odžaci -6 pontos |
| 2025/26 | 16 | 296 | 788 | 0 | 6 / 0 | Red Star Belgrade | — |

## Conferência e ocorrências, temporada a temporada

### 1992/93

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Priština', 'Borac Banja Luka'])

### 1993/94

- as tabelas da primavera da Wikipédia vêm sem os pontos de bônus do outono e na ordem dos pontos da primavera; o bônus e a ordem oficial são os da "Final table" do artigo, como na RSSSF ("Bonus Points from fall")
- tabela (Liga IA) da RSSSF x jogos — Red Star Belgrade tabela [18, 10, 5, 5, 38, 16, 25] jogos [18, 10, 5, 3, 38, 16, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela (Liga IB) da Wikipédia x jogos — Rudar Pljevlja tabela [18, 8, 6, 4, 23, 10, 29] jogos [18, 8, 6, 4, 23, 20, 29]
- tabela (Liga IB) da Wikipédia x jogos — Hajduk Kula tabela [18, 8, 6, 4, 22, 16, 25] jogos [18, 8, 4, 6, 22, 16, 23]
- tabela (Liga IB) da Wikipédia x jogos — Jastrebac Niš tabela [18, 4, 3, 11, 14, 18, 13] jogos [18, 5, 3, 10, 14, 18, 15]

### 1994/95

- nenhum critério calculado reproduz a ordem oficial (Liga IA); o mais próximo (confronto) difere em 2 posições (ex.: ['OFK Beograd', 'Radnički Niš'])
- nenhum critério calculado reproduz a ordem oficial (Liga IB); o mais próximo (saldo) difere em 2 posições (ex.: ['Loznica', 'Sloboda Užice'])

### 1995/96

- RSSSF rodada a rodada: 180 de 360 jogos da matriz com a rodada (0 com a data)

### 1996/97

- Rad 1-2 Mladost Lučani: jogo a mais na matriz da Wikipédia (a RSSSF tem os 198 jogos da Liga IA, sem este; sem ele, as tabelas fecham): fora do pacote
- RSSSF rodada a rodada: 396 de 396 jogos da matriz com a rodada (156 com a data; 48 sem data, com o intervalo da rodada na observação, D-228); 2 jogos da RSSSF sem par na matriz (ex.: Loznica 0-0 Buducnost, rodada 33)
- tabela (Liga IA) da Wikipédia x jogos — Proleter Zrenjanin tabela [33, 12, 6, 15, 48, 46, 42] jogos [33, 12, 6, 15, 48, 49, 42] (a tabela da RSSSF fecha com os jogos)

### 1997/98

- Obilić x Red Star Belgrade (rodada 6): fica 4-3 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 4-2
- Rad x Čukarički (rodada 23): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Budućnost Podgorica x Čukarički (rodada 24): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- Budućnost Podgorica x Hajduk Kula (rodada 26): fica 1-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- RSSSF rodada a rodada: 198 de 396 jogos da matriz com a rodada (52 com a data; 104 sem data, com o intervalo da rodada na observação, D-228)
- tabela (Liga IB) da Wikipédia x jogos — OFK Beograd tabela [33, 19, 8, 6, 61, 34, 65] jogos [33, 19, 8, 6, 61, 35, 65]
- tabela (Liga IB) da Wikipédia x jogos — Smederevo tabela [33, 19, 6, 8, 46, 23, 63] jogos [33, 19, 6, 8, 45, 23, 63]
- tabela (Liga IB) da Wikipédia x jogos — Sutjeska Nikšić tabela [33, 8, 8, 17, 34, 43, 32] jogos [33, 8, 8, 17, 34, 44, 32]
- tabela (Liga IB) da Wikipédia x jogos — Loznica tabela [33, 7, 7, 19, 24, 46, 28] jogos [33, 8, 7, 18, 25, 45, 31]
- tabela (Liga IB) da Wikipédia x jogos — Borac Čačak tabela [33, 7, 7, 19, 32, 65, 28] jogos [33, 7, 7, 19, 34, 64, 28]
- tabela (Liga IB) da Wikipédia x jogos — Bečej tabela [33, 8, 3, 22, 22, 54, 27] jogos [33, 7, 3, 23, 21, 56, 24]
- tabela (Liga IB) da RSSSF x jogos — OFK Beograd tabela [33, 19, 8, 6, 61, 34, 65] jogos [33, 19, 8, 6, 61, 35, 65]
- tabela (Liga IB) da RSSSF x jogos — Smederevo tabela [33, 19, 6, 8, 46, 23, 63] jogos [33, 19, 6, 8, 45, 23, 63]
- tabela (Liga IB) da RSSSF x jogos — Sutjeska Nikšić tabela [33, 8, 8, 17, 34, 43, 32] jogos [33, 8, 8, 17, 34, 44, 32]
- tabela (Liga IB) da RSSSF x jogos — Loznica tabela [33, 7, 7, 19, 24, 46, 28] jogos [33, 8, 7, 18, 25, 45, 31]
- tabela (Liga IB) da RSSSF x jogos — Borac Čačak tabela [33, 7, 7, 19, 32, 65, 28] jogos [33, 7, 7, 19, 34, 64, 28]
- tabela (Liga IB) da RSSSF x jogos — Bečej tabela [33, 8, 3, 22, 22, 54, 27] jogos [33, 7, 3, 23, 21, 56, 24]
- os jogos da matriz não fecham com as tabelas publicadas em 6 clubes: a classificação final fica com os números publicados (observação na linha)
- artilheiro por dois clubes na temporada (Železnik / C. zvezda): fica o primeiro, Železnik

### 1998/99

- temporada parada em 14/05/1999 pelos bombardeios da OTAN, depois de 24 rodadas; o Partizan foi declarado campeão em 12/06/1999 e ninguém caiu (Wikipédia: "relegated = none"; RSSSF: "On June 12, 1999, Partizan were declared champions")
- Budućnost Podgorica x Obilić (rodada 2): fica 1-3 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- Železnik x Obilić (rodada 6): fica 1-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- RSSSF rodada a rodada: 216 de 216 jogos da matriz com a rodada (216 com a data)
- Priština não está na temporada seguinte, mas não caiu: a temporada parou sem rebaixamento (Wikipédia: "relegated = none"); o clube de Priština, no Kosovo, não voltou à liga depois da guerra de 1999 (a Wikipédia e a RSSSF de 1999/00 não o trazem)

### 1999/00

- Milicionar x OFK Beograd (1999-09-18): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-2
- Vojvodina x Mogren (1999-11-09): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 4-0
- Radnički Niš x Spartak Subotica (2000-05-03): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 4-0
- Mogren x Milicionar (2000-05-03): fica 3-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- Partizan x OFK Beograd (2000-05-03): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-2
- Partizan x Radnički Niš (1999-12-15): fica 5-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 5-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Hajduk Kula x Smederevo: ogol 0-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Radnički Kragujevac x Budućnost Podgorica: ogol 0-0; Wikipédia 1-2
- tabela da RSSSF x jogos — Milicionar tabela [40, 14, 9, 19, 52, 52, 51] jogos [40, 14, 9, 17, 52, 52, 51] (a tabela da Wikipédia fecha com os jogos)

### 2000/01

- Napredak Kruševac x Radnički Kragujevac (rodada 28): fica 3-5 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-4
- RSSSF rodada a rodada: 306 de 306 jogos da matriz com a rodada (306 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Crvena zvezda  abd Partizan          [abandoned at 0-0 in 3'], rodada 8)

### 2001/02

- Rad x Železnik (rodada 34): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- RSSSF rodada a rodada: 306 de 306 jogos da matriz com a rodada (306 com a data)

### 2002/03

- Rudar Pljevlja x Čukarički (rodada 23): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- RSSSF rodada a rodada: 306 de 306 jogos da matriz com a rodada (297 com a data)
- tabela da RSSSF x jogos — Radnički Niš tabela [34, 2, 5, 27, 23, 78, 10] jogos [34, 2, 5, 27, 23, 78, 11] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Sutjeska Nikšić', 'Železnik'])

### 2003/04

- tabela da Wikipédia x jogos — OFK Beograd tabela [30, 14, 9, 7, 50, 57, 51] jogos [30, 14, 9, 7, 36, 31, 51] (a tabela da RSSSF fecha com os jogos)

### 2004/05

- Železnik: o ogol põe o Železnik de 2004/05 na página do Voždovac (o Železnik se fundiu com o Voždovac em 2005); a Wikipédia e a RSSSF dão o Železnik
- Smederevo x Železnik (2004-11-20): fica Vojvodina no lugar do Železnik (o ogol dá Smederevo 1-0 Voždovac (Železnik) na 13ª rodada (20/11/2004); a matriz da Wikipédia e a RSSSF dão Smederevo 1-0 Vojvodina, e o Železnik ficava com 31 jogos)
- Radnički Beograd x Sutjeska Nikšić (2004-08-28): fica 0-1 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- Smederevo x Red Star Belgrade (2004-10-30): fica 0-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- Red Star Belgrade x Železnik (2005-05-24): fica 3-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Železnik x Borac Čačak: ogol 3-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Železnik x Čukarički: ogol 2-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Železnik x Hajduk Beograd: ogol 3-0; Wikipédia 4-2
- placar diferente na matriz da Wikipédia — Železnik x Obilić: ogol 4-3; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Železnik x Radnički Beograd: ogol 3-2; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Železnik x Smederevo: ogol 0-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Železnik x Sutjeska Nikšić: ogol 1-0; Wikipédia 5-0
- Železnik não está na temporada seguinte, mas não caiu: fundiu-se com o Voždovac em 28/06/2005, e o Voždovac ficou com a vaga dele na 1ª divisão (Wikipédia, artigo do FK Voždovac: "merged with Voždovac... Voždovac gained access to the 2005–06 First League")
- Radnički Beograd não está na temporada seguinte, mas não caiu: desistiu da liga depois da temporada, 12º colocado, fora da zona (RSSSF, joeg05.html: "Withdraw")
- rebaixados (Hajduk Beograd, Sutjeska Nikšić, Čukarički) diferentes da marca da Wikipédia (Hajduk Beograd, Radnički Beograd, Sutjeska Nikšić, Čukarički)
- 122 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hajduk Beograd x Smederevo (2004-08-07, 20:00 no ogol); Red Star Belgrade x Borac Čačak (2004-08-07, 20:00 no ogol); Zemun x Budućnost Podgorica (2004-08-07, 20:00 no ogol); Zeta x Radnički Beograd (2004-08-07, 20:00 no ogol); Čukarički x Hajduk Kula (2004-08-07, 20:00 no ogol); e mais 117

### 2005/06

- Budućnost Banatski Dvor: o ogol põe o Budućnost Banatski Dvor de 2005/06 na página do Banat Zrenjanin (que nasceu dele em 2006); a Wikipédia e a RSSSF dão o Budućnost Banatski Dvor
- Zeta não está na temporada seguinte, mas não caiu: com a independência de Montenegro (junho de 2006), foi para a 1ª divisão montenegrina (tabela da Wikipédia: "Qualification for Montenegrin First League")
- Budućnost Banatski Dvor não está na temporada seguinte, mas não caiu: fundiu-se com o Banat Zrenjanin em junho de 2006, e o Banat ficou com a vaga na SuperLiga (Wikipédia, artigo do FK Banat Zrenjanin: "founded in June 2006 by the merger of Budućnost Banatski Dvor and Proleter Zrenjanin"; RSSSF)
- Budućnost Podgorica não está na temporada seguinte, mas não caiu: com a independência de Montenegro (junho de 2006), foi para a 1ª divisão montenegrina (tabela da Wikipédia: "Qualification for Montenegrin First League")
- Jedinstvo Bijelo Polje não está na temporada seguinte, mas não caiu: com a independência de Montenegro (junho de 2006), foi para a 1ª divisão montenegrina (tabela da Wikipédia: "Qualification for Montenegrin First League")
- 18 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hajduk Kula x Red Star Belgrade (2005-08-06, 20:00 no ogol); Javor Ivanjica x Obilić (2005-08-06, 20:00 no ogol); OFK Beograd x Rad (2005-08-06, 20:00 no ogol); Partizan x Jedinstvo Bijelo Polje (2005-08-06, 20:00 no ogol); Smederevo x Budućnost Podgorica (2005-08-06, 20:00 no ogol); e mais 13

### 2006/07

- placar diferente na matriz da Wikipédia — Smederevo x Banat Zrenjanin: ogol 0-1, 3-2; Wikipédia 0-1, 3-1
- Mladost Apatin não está na temporada seguinte, mas não caiu: desistiu no fim de julho de 2007, por problemas financeiros, e foi substituído pelo Napredak (RSSSF, serv08.html: "withdrew at the end of July for financial problems and were replaced by Napredak")

### 2007/08

- a tabela da Wikipédia marca o Banat e o Bežanija como rebaixados; o quadro do artigo dá Bežanija, Mladost Lučani e Smederevo, os que não estão em 2008/09 (o Banat está)
- placar diferente na matriz da Wikipédia — Vojvodina x Bežanija: ogol 3-1, 3-2; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Vojvodina x Partizan: ogol 0-1, 1-1; Wikipédia 0-1, 3-2
- placar diferente na matriz da Wikipédia — Vojvodina x Smederevo: ogol 2-1; Wikipédia 2-1, 1-1
- tabela da RSSSF x jogos — Bežanija tabela [33, 5, 4, 24, 31, 58, 17] jogos [33, 5, 4, 24, 31, 58, 19] (a tabela da Wikipédia fecha com os jogos)
- Mladost Lučani não está na temporada seguinte, mas não caiu: desistiu da SuperLiga de 2008/09 por problemas financeiros em 02/07/2008, 7º colocado; a vaga foi para o Banat (Wikipédia, 2008/09: "Mladost Lučani declined their participation for the 2008–09 season due to financial problems")
- rebaixados (Bežanija, Smederevo) diferentes da marca da Wikipédia (Banat Zrenjanin, Bežanija)

### 2008/09

- Borac Čačak x Vojvodina (2009-05-02): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — OFK Beograd x Rad: ogol 0-2, 1-1; Wikipédia 0-1, 0-2

### 2009/10

- sem ocorrências

### 2010/11

- placar diferente na matriz da Wikipédia — Borac Čačak x BSK Borča: ogol 1-3; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Javor Ivanjica x OFK Beograd: ogol 1-0; Wikipédia 0-0
- tabela da RSSSF x jogos — OFK Beograd tabela [30, 12, 7, 11, 27, 25, 43] jogos [30, 12, 6, 12, 27, 26, 42] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Javor Ivanjica tabela [30, 9, 12, 9, 20, 24, 39] jogos [30, 10, 11, 9, 21, 24, 41] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Borac Čačak tabela [30, 9, 12, 9, 22, 28, 39] jogos [30, 8, 12, 10, 22, 31, 36] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — BSK Borča tabela [30, 7, 9, 14, 20, 37, 30] jogos [30, 8, 9, 13, 23, 37, 33] (a tabela da Wikipédia fecha com os jogos)

### 2011/12

- sem ocorrências

### 2012/13

- Hajduk Kula não está na temporada seguinte, mas não caiu: dissolvido em 30/07/2013 por problemas financeiros (RSSSF, serv2013.html: "Hajduk Kula were dissolved because of financial problems")

### 2013/14

- 4 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Donji Srem x Radnički Kragujevac (2014-03-29, 21:00 no ogol); Javor Ivanjica x Novi Pazar (2014-03-29, 21:00 no ogol); Red Star Belgrade x Voždovac (2014-03-29, 21:00 no ogol); Sloboda Užice x Rad (2014-03-29, 21:00 no ogol)

### 2014/15

- sem ocorrências

### 2015/16

- Vojvodina x Radnički Niš: placar corrigido para 4-0 (o ogol repete no play-off o Vojvodina 0-2 Radnički Niš da 14ª rodada; a RSSSF dá Vojvodina 4-0 Radnički Niš na 31ª (16/04/2016), como a matriz da Wikipédia)
- Metalac Gornji Milanovac x OFK Beograd: data corrigida para 2016-04-10 (o ogol dá 16/04/2016, o dia do Metalac x OFK Beograd do play-out; a RSSSF dá a 30ª rodada em 10/04/2016, como os outros jogos dela no ogol)
- Metalac Gornji Milanovac x OFK Beograd: placar corrigido para 1-1 (o ogol repete no play-out o Metalac 3-1 OFK Beograd da 30ª rodada; a RSSSF dá Metalac 1-1 OFK Beograd, como a matriz da Wikipédia)
- Borac Čačak x Red Star Belgrade: data corrigida para 2016-04-10 (o ogol dá 18/05/2016, o dia do Borac x Red Star do play-off; a RSSSF dá a 30ª rodada em 10/04/2016, como os outros jogos dela no ogol)
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Mladost Lučani x Spartak Subotica (2016-04-28, 20:00 no ogol)

### 2016/17

- sem ocorrências

### 2017/18

- placar diferente na matriz da Wikipédia — Borac Čačak x Zemun: ogol 0-0; Wikipédia 0-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Zemun', 'Mladost Lučani'])
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Radnički Niš', 'Spartak Subotica'])

### 2018/19

- Spartak Subotica x Rad: data corrigida para 2019-04-07 (o ogol dá 12/04/2019, o dia do Spartak x Rad do play-out; a RSSSF dá a 30ª rodada em 07/04/2019, como os outros jogos dela no ogol)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Vojvodina', 'Proleter Novi Sad'])

### 2019/20

- sem ocorrências

### 2020/21

- Radnički Niš x Proleter Novi Sad (2020-08-29): fica 3-0 pela matriz da Wikipédia; o ogol dá 2-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — TSC x Rad: ogol 0-0; Wikipédia 1-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Metalac Gornji Milanovac', 'Spartak Subotica'])

### 2021/22

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Proleter Novi Sad x Radnički Niš: ogol 0-3; Wikipédia 2-0

### 2022/23

- tabela da RSSSF x jogos — Kolubara tabela [37, 11, 8, 18, 28, 57, 32] jogos [37, 11, 8, 18, 28, 57, 35] (a tabela da Wikipédia fecha com os jogos)
- 2 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Red Star Belgrade x Čukarički (2023-04-30, 21:00 no ogol); Radnički Kragujevac x Red Star Belgrade (2023-05-20, 21:00 no ogol)

### 2023/24

- Radnički Kragujevac x Red Star Belgrade (2023-10-08): fica 0-3 pela matriz da Wikipédia; o ogol dá 3-4, que fecha pior com as tabelas
- 19 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Vojvodina x Radnički Niš (2023-08-19, 21:00 no ogol); TSC x IMT (2023-08-26, 21:00 no ogol); Voždovac x TSC (2023-10-21, 21:00 no ogol); Vojvodina x Mladost Lučani (2024-02-10, 21:00 no ogol); Red Star Belgrade x Partizan (2024-04-19, 19:00 no ogol); e mais 14

### 2024/25

- Jedinstvo UB x Radnicki Kragujevac (2025-03-14): fica 2-2 (o ogol dá Jedinstvo Ub x Radnički Kragujevac (28ª rodada, 14/03/2025) como adiado, sem placar; a RSSSF dá 2-2 nesse dia, como a matriz da Wikipédia)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['OFK Beograd', 'Vojvodina'])

### 2025/26

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Javor Ivanjica', 'TSC'])

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_srb.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026 (o Sartid com o Smederevo, o Spartak Zlatibor Voda com o Spartak Subotica); o Železnik e o Voždovac (que se fundiram em 2005) ficam separados.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Radnicki K", "Hajduk K") entre os clubes da temporada (`nome_rs_curto`). O ogol põe o Železnik de 2004/05 na página do Voždovac e o Budućnost Banatski Dvor de 2005/06 na do Banat: corrigido pela temporada (`OGOL_CLUBE_ERRADO`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1992/93 a 1997/98:** o ogol não tem os jogos e a RSSSF só tem as rodadas da IA (1995/96 a 1997/98), quase sempre sem o dia do jogo ("Aug 9,10"); de 1992/93 a 1994/95, nem as rodadas.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores nas rodadas desde 1998/99 (fonte possível para depois).
