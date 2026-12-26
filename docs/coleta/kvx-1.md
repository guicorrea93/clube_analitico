# Campeonato Kosovar — coleta de dados

Gerado por `python coleta/kvx-1/importar.py`. Pacote em `data/coleta/kvx-1/pacote/`.

**Edições:** 33, de 1991/92 a 2025/26: os títulos do Kosovo "as independent entity in football" da lista de campeões da RSSSF (escopo A, Guilherme, 23/12/2026). 1991/92 a 1996/97: a liga paralela da FFK, não reconhecida na época (1991/92 a 1995/96 só com o campeão; 1996/97 só com a tabela final da RSSSF, cujos números não fecham). Desde 1999/00, a Superliga. Ficam de fora 1997/98 (abandonada; a tabela "Most titles" do artigo da liga na Wikipédia dá o título à Besa, mas a RSSSF diz "tournament abandoned", o ogol "Não Disputada" e a lista de campeões do mesmo artigo "Competition not held"), 1998/99 (não disputada, a guerra), a liga provincial da Iugoslávia (1945 a 1990/91), as barragens com a Liga e Parë e 2026/27.

**Total:** 4904 jogos (4454 com data, 4904 com rodada), 12519 gols, 39 clubes. Gols com autor: 1159, os das rodadas da RSSSF de 2003/04 a 2006/07 (só nos jogos em que os autores batem com o placar). Sem a ESPN e sem o football-data (não têm a liga): sem cartões.

**Intervalo de datas (D-228, 25/12/2026):** 397 jogos sob intervalo de datas nas rodadas da RSSSF ("Round 4 [Sep 13,14]", "[Oct 30,31]"), de 2002/03 a 2005/06 e em 2011/12 e 2012/13: ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação; nenhuma outra fonte dá o dia deles (0 com a data de outra fonte; a D-245 não tem caso). Dia marcado "?" na página (D-246, 26/12/2026): 1 jogos com o dia, com "data incerta (a página: 14/05?)".

**W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py):** 1 jogos cuja nota (da matriz da Wikipédia ou da RSSSF) diz que o resultado foi dado fora de campo ganham a marca "awd", com "W.O.: vitória dada ao ..." na observação (o placar fica o da matriz, que as tabelas contam): 2002/03 1.

**Fontes:**
- ogol (zerozero: "liga-kosovo"): base dos jogos desde 2016/17, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-kvx-1/`;
- Wikipédia (en): os artigos de temporada desde 2007/08 ("2007–08 Football Superleague of Kosovo"...): a matriz de resultados (base dos jogos de 2007/08 a 2015/16; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas) e os artilheiros (a ficha do artigo e a tabela "Top goalscorers"); não há artigo antes de 2007/08;
- RSSSF: a página de cada temporada (tablesk/kosovo97.html, kosovo00.html a kosovo09.html, kosovo2010.html a kosovo2026.html; não há página de 1991/92 a 1995/96), lida por `coleta/kvx-1/rsssf_kvx.py`: as tabelas e os jogos rodada a rodada (de 2001/02 a 2006/07, a base dos jogos, com os autores dos gols de 2003/04 a 2006/07; de 2007/08 a 2015/16, a rodada, a data e o 3º placar dos jogos da matriz; desde 2016/17, os W.O., o jogo que o ogol não tem, o voto na conferência e as datas); a lista de campeões (kosovochamp.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (2007/08 a 2015/16): fica a RSSSF só quando fecha melhor com as tabelas (duas passadas). De 2001/02 a 2006/07, a tabela da RSSSF é a única publicada (sem artigo na Wikipédia); de 1996/97 a 2000/01, a classificação é a tabela da RSSSF, sem outra para conferir. Rebaixado = clube que não está na 1ª divisão na temporada seguinte do escopo, depois de buscar o motivo (D-18). 3 pontos por vitória em todas as temporadas.

**Formatos:** 1996/97 e 1999/00, 18 clubes; 2000/01, 16; 2001/02 a 2003/04, 14 (em 2003/04 o Gjilani foi desclassificado e os jogos dele anulados); 2004/05 e 2005/06, 12 clubes em 22 rodadas e depois o grupo do título e o de rebaixamento (6 e 6, mais 10 rodadas, com os pontos da fase regular); 2006/07 a 2008/09, 16; 2009/10 a 2019/20, 12 em três turnos (33 rodadas); desde 2020/21, 10 em quatro turnos (36 rodadas).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 22 tabelas, confronto direto em 6, número de vitórias em 1).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1991/92 | — | 0 | 0 | 0 | 0 / 0 | Prishtina | — |
| 1992/93 | — | 0 | 0 | 0 | 0 / 0 | Trepça | — |
| 1993/94 | — | 0 | 0 | 0 | 0 / 0 | Dukagjini | — |
| 1994/95 | — | 0 | 0 | 0 | 0 / 0 | Liria Prizren | — |
| 1995/96 | — | 0 | 0 | 0 | 0 / 0 | Prishtina | — |
| 1996/97 | 18 | 0 | 0 | 0 | 0 / 0 | Prishtina | — |
| 1999/00 | 18 | 9 | 28 | 0 | 0 / 0 | Prishtina | — |
| 2000/01 | 16 | 0 | 0 | 0 | 0 / 0 | Prishtina | — |
| 2001/02 | 14 | 182 | 511 | 0 | 1 / 0 | Besiana | — |
| 2002/03 | 14 | 182 | 471 | 0 | 1 / 0 | Drita | Dukagjini -3 pontos |
| 2003/04 | 14 | 169 | 428 | 397 | 1 / 0 | Prishtina | — |
| 2004/05 | 12 | 192 | 485 | 141 | 3 / 0 | Besa Peja | — |
| 2005/06 | 12 | 192 | 501 | 269 | 3 / 0 | Besa Peja | — |
| 2006/07 | 16 | 240 | 701 | 352 | 1 / 0 | Besa Peja | Liria Prizren -3 pontos |
| 2007/08 | 16 | 240 | 715 | 0 | 2 / 0 | Prishtina | — |
| 2008/09 | 16 | 240 | 670 | 0 | 2 / 0 | Prishtina | — |
| 2009/10 | 12 | 198 | 464 | 0 | 1 / 1 | Trepça | — |
| 2010/11 | 12 | 198 | 545 | 0 | 1 / 1 | Hysi | — |
| 2011/12 | 12 | 198 | 523 | 0 | 2 / 0 | Prishtina | — |
| 2012/13 | 12 | 198 | 459 | 0 | 2 / 0 | Prishtina | — |
| 2013/14 | 12 | 198 | 443 | 0 | 2 / 0 | Vushtrria | — |
| 2014/15 | 12 | 198 | 453 | 0 | 2 / 0 | Feronikeli | — |
| 2015/16 | 12 | 198 | 443 | 0 | 2 / 0 | Feronikeli | — |
| 2016/17 | 12 | 198 | 473 | 0 | 2 / 0 | Trepça '89 | — |
| 2017/18 | 12 | 198 | 414 | 0 | 2 / 0 | Drita | — |
| 2018/19 | 12 | 198 | 485 | 0 | 2 / 0 | Feronikeli | — |
| 2019/20 | 12 | 198 | 568 | 0 | 2 / 0 | Drita | — |
| 2020/21 | 10 | 180 | 474 | 0 | 2 / 0 | Prishtina | — |
| 2021/22 | 10 | 180 | 463 | 0 | 2 / 0 | Ballkani | — |
| 2022/23 | 10 | 180 | 446 | 0 | 2 / 0 | Ballkani | — |
| 2023/24 | 10 | 180 | 432 | 0 | 2 / 0 | Ballkani | — |
| 2024/25 | 10 | 180 | 446 | 0 | 2 / 0 | Drita | — |
| 2025/26 | 10 | 180 | 478 | 0 | 0 / 2 | Drita | — |

## Conferência e ocorrências, temporada a temporada

### 1991/92

- só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos

### 1992/93

- só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos

### 1993/94

- só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos

### 1994/95

- só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos

### 1995/96

- só o campeão (lista de campeões da RSSSF, kosovochamp.html): a RSSSF não tem página da temporada, o ogol tem a edição vazia e a Wikipédia não tem artigo; sem a tabela nem os jogos

### 1996/97

- tabela final da RSSSF (uma fonte só, sem outra para conferir): as contas não fecham — Prishtina: 85 pontos e o V-E-D dá 83 ([?!]  Champions); Gjilani: 34 jogos e 19-5-14; Dukagjini: 35 pontos e o V-E-D dá 33 ([?!]); a soma dos gols pró (959) não é a dos gols contra (956); a soma das vitórias (261) não é a das derrotas (265)
- a RSSSF (kosovo97.html, "Reported Final Table") anota que os números não fecham: há 4 derrotas a mais que vitórias, o Prishtina e o Dukagjini têm 2 pontos a mais que o V-E-D dá (talvez 26-7-1 e 9-8-17), o saldo geral é +3 e o Ulpiana e o Dukagjini têm os mesmos gols

### 1999/00

- tabela final da RSSSF (uma fonte só, sem outra para conferir): as contas fecham (jogos, pontos, gols e vitórias x derrotas)
- 9 jogos da RSSSF: só a 14ª rodada (a RSSSF não tem as outras), sem data

### 2000/01

- Drita: -3 pontos de punição na tabela da RSSSF
- tabela final da RSSSF (uma fonte só, sem outra para conferir): as contas fecham (jogos, pontos, gols e vitórias x derrotas)

### 2001/02

- RSSSF rodada a rodada: 182 jogos (182 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2002/03

- RSSSF rodada a rodada: 182 jogos (168 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- 14 jogos sob intervalo de datas na RSSSF ("Round 4 [Sep 13,14]", "[Oct 30,31]"): ficam sem data, com "data entre ..." (D-228)

### 2003/04

- RSSSF rodada a rodada: 169 jogos (34 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- Gjilani: o Gjilani foi desclassificado depois de não comparecer na 12ª e na 13ª rodadas, e todos os jogos dele foram anulados (RSSSF, kosovo04.html: "Gjilani have been automatically relegated following two no-shows in rounds 12 and 13 [...] All their matches were annulled"); os 13 jogos dele ficam no pacote sem placar (n/p), com o de campo na observação, e ele fica no fim da classificação, sem números
- Getoari não está na temporada seguinte, mas não caiu: desistiu ou foi excluído antes de 2004/05, sem se inscrever em nenhuma das 3 primeiras divisões, o que salvou o Vëllaznimi da queda (RSSSF, kosovo04.html: "Getoari either withdrew or were disqualified for the 2004/05 season")
- rebaixados (Besiana, Vushtrria) diferentes da marca da RSSSF (Besiana, Getoari, Vushtrria)
- 98 jogos sob intervalo de datas na RSSSF ("Round 4 [Sep 13,14]", "[Oct 30,31]"): ficam sem data, com "data entre ..." (D-228)

### 2004/05

- Llapi x Kosova VR Prishtinë (rodada 13): abandonado (abandoned at 1-1 in 45') e jogado de novo (1-0): fica o jogo novo
- RSSSF rodada a rodada: 192 jogos (124 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Ferizaj', 'Drita'])
- 66 jogos sob intervalo de datas na RSSSF ("Round 4 [Sep 13,14]", "[Oct 30,31]"): ficam sem data, com "data entre ..." (D-228)
- 1 jogos sob dia incerto na RSSSF ("Round 18 [May 14?]"): 1 com o dia, com "data incerta (a página: ...?)" (D-246)

### 2005/06

- RSSSF rodada a rodada: 192 jogos (177 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- 15 jogos sob intervalo de datas na RSSSF ("Round 4 [Sep 13,14]", "[Oct 30,31]"): ficam sem data, com "data entre ..." (D-228)

### 2006/07

- RSSSF rodada a rodada: 240 jogos (240 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- Ferizaj não está na temporada seguinte, mas não caiu: excluído da competição depois da 25ª rodada, com os jogos que faltavam dados por 0-3 (RSSSF, kosovo07.html: "Ferizaji excluded from competition after round 25"); exclusão não é queda em campo (D-18)

### 2007/08

- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (240 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Drenica', "Trepça '89"])
- Trepça '89 em 10º: à frente do Drenica, com os mesmos 39 pontos, pelo confronto direto (3-1 e 1-1) e pelo saldo, como na tabela da RSSSF; a da Wikipédia põe o Drenica em 10º
- Fushë Kosova em 13º: à frente do Besiana, com os mesmos 37 pontos, pelo saldo (o confronto direto empata: 2-1 e 1-2), como na tabela da RSSSF; a da Wikipédia põe o Besiana em 13º

### 2008/09

- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (240 com a data)

### 2009/10

- Flamurtari x Ferizaj (rodada 1): fica 3-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 4-1
- Ferizaj x Hysi (rodada 6): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Hysi x Ferizaj (rodada 28): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- Ferizaj x Drenica (rodada 27): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (198 com a data)
- tabela da Wikipédia x jogos — Besa Peja tabela [33, 15, 6, 12, 43, 38, 51] jogos [33, 15, 6, 12, 43, 28, 51] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Drenica tabela [33, 14, 7, 12, 43, 28, 49] jogos [33, 14, 7, 12, 38, 44, 49] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Vëllaznimi Gjakovë tabela [33, 12, 6, 15, 33, 42, 42] jogos [33, 12, 6, 15, 34, 42, 42] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Gjilani tabela [33, 5, 10, 18, 28, 52, 25] jogos [33, 5, 10, 18, 28, 53, 25] (a tabela da RSSSF fecha com os jogos)

### 2010/11

- placar diferente na RSSSF — Ballkani x Ferizaj (rodada 31): matriz 5-1, RSSSF 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Liria Prizren x Drenica (rodada 32): matriz 2-1, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Ballkani x Trepça (rodada 33): matriz 6-0, RSSSF 1-0 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (192 com a data)
- tabela da RSSSF x jogos — Liria Prizren tabela [33, 13, 8, 12, 56, 48, 47] jogos [33, 13, 8, 12, 56, 49, 47] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Drenica tabela [33, 13, 5, 15, 43, 42, 44] jogos [33, 13, 5, 15, 44, 42, 44] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Trepça tabela [33, 11, 9, 13, 37, 43, 42] jogos [33, 11, 9, 13, 37, 48, 42] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ballkani tabela [33, 11, 8, 14, 33, 47, 41] jogos [33, 11, 8, 14, 40, 47, 41] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ferizaj tabela [33, 7, 8, 18, 28, 62, 29] jogos [33, 7, 8, 18, 28, 64, 29] (a tabela da Wikipédia fecha com os jogos)

### 2011/12

- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (132 com a data)
- 66 jogos sob intervalo de datas na RSSSF ("Round 4 [Sep 13,14]", "[Oct 30,31]"): ficam sem data, com "data entre ..." (D-228)

### 2012/13

- Besa Peja 2-0 Drita: a RSSSF dá o mando ao contrário (Drita 0-2 Besa, rodada 28); fica o da matriz, com a rodada da RSSSF
- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (60 com a data)
- 138 jogos sob intervalo de datas na RSSSF ("Round 4 [Sep 13,14]", "[Oct 30,31]"): ficam sem data, com "data entre ..." (D-228)

### 2013/14

- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (198 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ["Trepça '89", 'Prishtina'])
- Hysi não está na temporada seguinte, mas não caiu: desistiu na pausa de inverno, com os jogos que faltavam dados por 0-3 (RSSSF, kosovo2014.html: "Hysi withdrew during winter break"; Wikipédia: "Match awarded due to the exclusion of Hysi"); desistência não é queda em campo (D-18)
- rebaixados (Fushë Kosova) diferentes da marca da Wikipédia (Fushë Kosova, Hysi)

### 2014/15

- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (198 com a data)

### 2015/16

- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (198 com a data)
- artilheiro: Kastriot Rexha (12 gols, ficha do artigo) sem a linha na tabela "Top goalscorers": sem o clube

### 2016/17

- Liria Prizren x Drita (2017-05-06): fica 3-0, decidido fora de campo (RSSSF: "awarded 3-0; abandoned at 1-0 in 90' due to pitch invasion by Drita supporters"); o ogol dá 0-0
- Hajvalia x Trepça (2017-05-21): fica 1-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- 15 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Hajvalia x Prishtina, ogol 2016-11-16, RSSSF 2016-11-15)

### 2017/18

- Gjilani x Vllaznia Pozheran: placar corrigido para 4-0 (o ogol dá Gjilani 1-0 Vllaznia Pozheran também na 25ª rodada (o placar da 22ª); a matriz da Wikipédia e a RSSSF dão 4-0, e as duas tabelas fecham com 4-0)
- Vëllaznimi Gjakovë x Besa Peja (2018-05-12): fica Vllaznia Pozheran no lugar do Vëllaznimi Gjakovë (o ogol põe o Vëllaznimi (código 28147) no lugar do Vllaznia Pozheran (214742) neste jogo da 32ª rodada; a RSSSF dá "Vllaznia 1-4 Besa", a matriz da Wikipédia tem o 1-4 no Vllaznia x Besa e o Vëllaznimi já jogou com a Besa as 3 vezes)
- Flamurtari x Vëllaznimi Gjakovë (2017-10-21): fica 0-3, decidido fora de campo (RSSSF: "awarded 0-3, originally 1-1"); o ogol não dá o placar ("SUSP")
- 55 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Besa Peja x Drita, ogol 2017-08-26, RSSSF 2017-08-27)
- artilheiro: Otto John com 16 gols na ficha do artigo e 17 na tabela "Top goalscorers" (fica o da ficha)
- artilheiro: Mirlind Daku com 16 gols na ficha do artigo e 17 na tabela "Top goalscorers" (fica o da ficha)

### 2018/19

- Flamurtari x Prishtina (2019-03-27): fica Prishtina 3-0 Flamurtari (mando da matriz da Wikipédia); o ogol dá Flamurtari 0-3 Prishtina
- Ballkani x Ferizaj (2018-10-06): fica 0-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- Drenica x KEK-u (2018-12-01): fica 5-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 4-1, que fecha pior com as tabelas
- Liria Prizren x Drenica (2019-05-19): fica 2-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-3, que fecha pior com as tabelas
- 13 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Flamurtari x KEK-u, ogol 2018-09-01, RSSSF 2018-09-02)
- placar diferente na matriz da Wikipédia — Flamurtari x Liria Prizren: ogol 1-0, 3-1; Wikipédia 3-1, 0-1
- placar diferente na matriz da Wikipédia — Trepça '89 x Ferizaj: ogol 1-0, 1-2; Wikipédia 2-0, 1-2

### 2019/20

- 26 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Vushtrria x Trepça '89, ogol 2019-02-25, RSSSF 2019-08-25)
- placar diferente na matriz da Wikipédia — Vushtrria x Ferizaj: ogol 1-3, 3-1; Wikipédia 3-1, 1-0

### 2020/21

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Llapi x Gjilani, ogol 2021-02-21, RSSSF 2021-02-20)
- RSSSF — Gjilani x Drita: ogol 2-3, 1-1, RSSSF 0-0

### 2021/22

- Ballkani x Ulpiana: o ogol dá 2022-02-26, o dia de outro jogo do clube; fica 2022-02-23, a data da RSSSF
- Llapi x Feronikeli: o ogol dá 2022-02-26, o dia de outro jogo do clube; fica 2022-02-23, a data da RSSSF
- Malisheva x Drita: o ogol dá 2022-02-26, o dia de outro jogo do clube; fica 2022-02-23, a data da RSSSF
- Gjilani x Ballkani (2022-04-03): fica 0-3, decidido fora de campo (RSSSF: "awarded 0-3; abandoned at 1-1 in 94' due to crowd trouble"); o ogol dá 1-1
- Ulpiana x Ballkani (2022-04-23): fica 0-3, decidido fora de campo (RSSSF: "awarded 0-3; originally 1-1; Ulpiana used"); o ogol dá 1-1
- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dukagjini x Malisheva, ogol 2021-10-15, RSSSF 2021-10-16)

### 2022/23

- 23 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dukagjini x Llapi, ogol 2022-08-25, RSSSF 2022-08-24)

### 2023/24

- Gjilani x Llapi (rodada 15, 2023-11-26): o ogol não tem o jogo; entra 0-2 pela RSSSF
- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Feronikeli x Dukagjini, ogol 2024-05-19, RSSSF 2024-05-18)

### 2024/25

- Ballkani x Feronikeli (2025-02-21): fica 3-0, decidido fora de campo (RSSSF: "awarded 3-0, originally 1-1"); o ogol não dá o placar ("DA")
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Drita x Suhareka, ogol 2024-08-25, RSSSF 2024-11-20)
- placar diferente na matriz da Wikipédia — Malisheva x Suhareka: ogol 1-2, 1-2; Wikipédia 2-2, 1-2
- artilheiro: a ficha do artigo dá Mevlan Zeka com 17 gols, com a consulta de 11/08/2024 (no começo da temporada); fica a tabela "Top goalscorers" do artigo, do fim da temporada

### 2025/26

- tabela da Wikipédia x jogos — Drenica tabela [36, 15, 5, 16, 46, 55, 50] jogos [36, 15, 6, 15, 46, 52, 51]
- tabela da Wikipédia x jogos — Prishtina e Re tabela [36, 8, 7, 21, 39, 60, 31] jogos [36, 7, 8, 21, 36, 60, 29]
- tabela da RSSSF x jogos — Drenica tabela [36, 15, 5, 16, 46, 55, 50] jogos [36, 15, 6, 15, 46, 52, 51]
- tabela da RSSSF x jogos — Prishtina e Re tabela [36, 8, 7, 21, 39, 60, 31] jogos [36, 7, 8, 21, 36, 60, 29]

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_kvx.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/kvx-1/wikipedia/_redirecionamentos.json`). O "Prishtina KF" da RSSSF é o artigo FC Prishtina, com a chave "Prishtina" do clubes_yug.py; o FK Priština do srb-1 é outro clube e não entra. O KF Trepça (chave "Trepça" do clubes_yug.py) e o KF Trepça '89 (o Minatori '89 até 1999/00) ficam separados.
- Juntos pelo artigo: o Kosova de Vushtrri, o Llamkos Kosova e o Vushtrria (FC Vushtrria); o Kosova de Prishtinë (KF Kosova VR Prishtinë); o Gjilani '95 e o Gjilani KF (SC Gjilani, "formed in 1995"); o Feronikeli de 1996/97 e o de hoje (FC Feronikeli 74). O "Kitka" de 1996/97 fica no KF Kika (não há artigo "KF Kitka"; o nome de 1999/00 é "Kika").
- Sem artigo em inglês (chave pelo nome da RSSSF): Skenderaj (1996/97) e Getoari (2003/04).
- O Flamurtari de Prishtinë aparece como "Flamurtari (Prishtinë)" (o de Vlorë, da Albânia, tem o mesmo nome).
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Kosova (P)", "Trepça 89", "Flmurtari", "Dukgjini") entre os clubes da temporada (`nome_rs_curto`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **1991/92 a 1995/96:** só o campeão (nenhuma fonte acessível tem a tabela ou os jogos; o livro da FFK "Futbolli 1991–2011" no web.archive.org é a única fonte candidata, não conferida).
- **1996/97, 1999/00 e 2000/01:** só a tabela final da RSSSF (e a 14ª rodada de 1999/00); os números de 1996/97 não fecham, segundo a própria RSSSF.
- **Datas:** de 2001/02 a 2015/16, só a data da rodada ou do dia na RSSSF (as rodadas de mais de um dia ficam sem a data); hora só desde 2016/17 (ogol).
- **Autores dos gols e cartões:** só os das rodadas da RSSSF de 2003/04 a 2006/07, em parte; a ESPN e o football-data não têm a liga; a ficha do ogol traz os autores em 2025/26 (não baixada).
- **Artilheiros:** a RSSSF em 1999/00, 2000/01 (sem o clube), 2001/02 e 2003/04; a Wikipédia desde 2007/08 (a ficha vazia em algumas temporadas: a tabela "Top goalscorers" quando há).
