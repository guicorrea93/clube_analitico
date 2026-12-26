# Campeonato Húngaro (1ª divisão) — coleta de dados

Gerado por `python coleta/hun-1/importar.py`. Pacote em `data/coleta/hun-1/pacote/`.

**Edições:** 124, de 1901 a 2025/26: os 124 títulos que a federação (MLSZ) reconhece, como a lista da RSSSF (com os campeonatos da guerra de 1916/17 a 1918/19 e os de ano civil de 1945, 1950 a 1957 e 1963 a 1970). Ficam de fora 1914 e 1915 (não oficiais), 1944 e 1956 (abandonados) e 2026/27 (em andamento).

**Total:** 24015 jogos, 75847 gols, 114 clubes. Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga). Sem datas antes de 2000/01 (o ogol só tem os jogos desde então).

**Hora:** a hora local do jogo, no horário de Budapeste (`Europe/Budapest`; PE-T1): 4609 pelo ogol (no horário de Brasília), convertidas por `coleta/comum-europa/fuso.py`. A ESPN vem na frente; depois, o ogol; depois, o football-data. 575 horas do ogol ficam de fora (574 passam da meia-noite no horário local e 1 cai antes das 08:00 ou depois das 22:59): é a marca de hora desconhecida do ogol.

**Datas (D-228):** 16 jogos sem data (da matriz da Wikipédia) estão sob um intervalo de datas na página da temporada na RSSSF ("[Sep 26,27]") e levam "data entre ... (a página dá só o intervalo)" na observação; 0 não casam. Nos jogos com data (do ogol), fica o dia do ogol (D-245, 26/12/2026): 0 dentro do intervalo, com "data entre ... (a página dá só o intervalo; dia do ogol)" na observação, e os de fora do intervalo com aviso.

**Fontes:**
- Wikipédia (en): matriz de resultados de cada temporada (base dos jogos até 1999/00 e em 2000/01 e 2001/02, cujas fases o ogol não separa), tabelas (ordem oficial, punições) e confrontos de colocação de 1970;
- ogol (zerozero): base dos jogos desde 2002/03, com data, hora e rodada; datas de 2000/01 e 2001/02; calendários em `data/cache/ogol-hun-1/`;
- RSSSF: tabelas de todas as temporadas (páginas por década, honghist1900 a honghist1980, e a de cada temporada desde 1992/93), a fase nacional da era amadora, lista de campeões e de artilheiros;
- 3ª fonte nos casos que a revisão de 10/12 apontou (HUN1): magyarfutball.hu (tabelas finais oficiais e as notas de cada temporada: punições, fusões, desistências), transfermarkt (datas, mandos e os jogos do Gázszer em 1999/00) e a Wikipédia húngara (placares da matriz); cada correção fica no código com a fonte.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Quando os jogos da matriz não fecham e as duas tabelas concordam entre si, a classificação final fica com os números publicados (observação na linha); um placar invertido na matriz só é corrigido quando, com isso, os dois clubes fecham com as duas tabelas. W.O. ("+:-" na matriz): 3-0 para o vencedor, sem gols nas tabelas (`awd`). Pontos 2-1-0; 3-1-0 em 1988/89 (com o empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor), em 1989/90 e desde 1994/95. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo: fusão, extinção, desistência ou vaga vendida viram "não caiu" com o motivo (NAO_REBAIXADOS, pelas notas do magyarfutball); em 1943/44 e 1955 (a temporada seguinte foi abandonada), quem o magyarfutball dá como caído. Punição que a Wikipédia não tem só entra com a 3ª fonte (RSSSF e magyarfutball). Mando invertido no ogol: quando a matriz da Wikipédia tem o par ao contrário com o mesmo placar, vale a matriz (o transfermarkt desempata quando é preciso). Era amadora (1901 a 1925/26): a liga de Budapeste; a fase nacional contra os campeões do interior (1908/09, 1922/23 a 1925/26, pela RSSSF, sem data e sem mando) é uma fase à parte, fora dos números da liga (D-72). Temporadas com fases (1945/46 e 2000/01): a classificação é a tabela publicada da última fase (D-74); de 2001/02 a 2003/04, os grupos do título e de rebaixamento somam os pontos da fase regular.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 65 tabelas, saldo em 61, confronto direto em 10).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1901 | 5 | 20 | 104 | 0 | 2 / 0 | BTC | — |
| 1902 | 5 | 20 | 79 | 0 | 1 / 1 | BTC | — |
| 1903 | 8 | 56 | 235 | 0 | 2 / 0 | Ferencváros | — |
| 1904 | 9 | 72 | 231 | 0 | 2 / 0 | MTK | — |
| 1905 | 9 | 71 | 304 | 0 | 0 / 1 | Ferencváros | — |
| 1906/07 | 8 | 56 | 324 | 0 | 2 / 0 | Ferencváros | — |
| 1907/08 | 9 | 72 | 359 | 0 | 2 / 0 | MTK | — |
| 1908/09 | 9 | 73 | 308 | 0 | 2 / 0 | Ferencváros | — |
| 1909/10 | 9 | 72 | 276 | 0 | 2 / 0 | Ferencváros | — |
| 1910/11 | 10 | 90 | 341 | 0 | 0 / 2 | Ferencváros | 33 FC -2 pontos |
| 1911/12 | 10 | 90 | 330 | 0 | 2 / 0 | Ferencváros | — |
| 1912/13 | 10 | 90 | 356 | 0 | 2 / 0 | Ferencváros | — |
| 1913/14 | 10 | 90 | 331 | 0 | 2 / 0 | MTK | — |
| 1916/17 | 12 | 132 | 492 | 0 | 2 / 0 | MTK | — |
| 1917/18 | 12 | 132 | 491 | 0 | 2 / 0 | MTK | — |
| 1918/19 | 12 | 129 | 416 | 0 | 0 / 2 | MTK | — |
| 1919/20 | 15 | 210 | 533 | 0 | 2 / 0 | MTK | — |
| 1920/21 | 13 | 156 | 385 | 0 | 2 / 0 | MTK | — |
| 1921/22 | 12 | 132 | 327 | 0 | 2 / 0 | MTK | — |
| 1922/23 | 12 | 133 | 349 | 0 | 2 / 0 | MTK | — |
| 1923/24 | 12 | 134 | 322 | 0 | 2 / 0 | MTK | — |
| 1924/25 | 12 | 141 | 376 | 0 | 1 / 1 | MTK | — |
| 1925/26 | 12 | 138 | 507 | 0 | 2 / 0 | Ferencváros | — |
| 1926/27 | 10 | 90 | 315 | 0 | 2 / 0 | Ferencváros | — |
| 1927/28 | 12 | 132 | 521 | 0 | 2 / 0 | Ferencváros | — |
| 1928/29 | 12 | 132 | 506 | 0 | 2 / 0 | MTK | — |
| 1929/30 | 12 | 132 | 487 | 0 | 2 / 0 | Újpest | — |
| 1930/31 | 12 | 132 | 535 | 0 | 2 / 0 | Újpest | — |
| 1931/32 | 12 | 132 | 526 | 0 | 2 / 0 | Ferencváros | — |
| 1932/33 | 12 | 132 | 558 | 0 | 0 / 2 | Újpest | — |
| 1933/34 | 12 | 132 | 567 | 0 | 2 / 0 | Ferencváros | — |
| 1934/35 | 12 | 132 | 523 | 0 | 2 / 0 | Újpest | — |
| 1935/36 | 14 | 182 | 808 | 0 | 1 / 1 | MTK | Miskolci AK -2 pontos |
| 1936/37 | 14 | 182 | 815 | 0 | 1 / 1 | MTK | — |
| 1937/38 | 14 | 182 | 797 | 0 | 2 / 0 | Ferencváros | — |
| 1938/39 | 14 | 182 | 831 | 0 | 0 / 2 | Újpest | — |
| 1939/40 | 14 | 182 | 712 | 0 | 2 / 0 | Ferencváros | — |
| 1940/41 | 14 | 182 | 812 | 0 | 2 / 0 | Ferencváros | — |
| 1941/42 | 16 | 240 | 1140 | 0 | 2 / 0 | Csepel | — |
| 1942/43 | 16 | 240 | 1057 | 0 | 0 / 2 | Csepel | — |
| 1943/44 | 16 | 240 | 987 | 0 | 0 / 2 | Nagyváradi AC | — |
| 1945 | 12 | 132 | 732 | 0 | 2 / 0 | Újpest | — |
| 1945/46 | 28 | 464 | 2206 | 0 | 2 / 3 | Újpest | — |
| 1946/47 | 16 | 240 | 944 | 0 | 2 / 0 | Újpest | — |
| 1947/48 | 17 | 272 | 917 | 0 | 2 / 0 | Csepel | — |
| 1948/49 | 16 | 240 | 1020 | 0 | 2 / 0 | Ferencváros | — |
| 1949/50 | 16 | 240 | 945 | 0 | 2 / 0 | Honvéd | — |
| 1950 | 16 | 120 | 479 | 0 | 1 / 1 | Honvéd | — |
| 1951 | 14 | 182 | 640 | 0 | 2 / 0 | MTK | — |
| 1952 | 14 | 182 | 678 | 0 | 2 / 0 | Honvéd | — |
| 1953 | 14 | 182 | 629 | 0 | 2 / 0 | MTK | — |
| 1954 | 14 | 182 | 669 | 0 | 2 / 0 | Honvéd | — |
| 1955 | 14 | 182 | 640 | 0 | 2 / 0 | Honvéd | — |
| 1957 | 12 | 66 | 227 | 0 | 2 / 0 | Vasas | — |
| 1957/58 | 14 | 182 | 516 | 0 | 2 / 0 | MTK | — |
| 1958/59 | 14 | 182 | 476 | 0 | 2 / 0 | Csepel | Haladás -2 pontos |
| 1959/60 | 14 | 182 | 528 | 0 | 1 / 1 | Újpest | — |
| 1960/61 | 14 | 182 | 571 | 0 | 1 / 1 | Vasas | — |
| 1961/62 | 14 | 182 | 551 | 0 | 2 / 0 | Vasas | — |
| 1962/63 | 14 | 182 | 504 | 0 | 2 / 0 | Ferencváros | — |
| 1963 | 14 | 91 | 255 | 0 | 1 / 1 | Győri ETO | — |
| 1964 | 14 | 182 | 527 | 0 | 2 / 0 | Ferencváros | — |
| 1965 | 14 | 182 | 504 | 0 | 1 / 1 | Vasas | — |
| 1966 | 14 | 182 | 547 | 0 | 2 / 0 | Vasas | — |
| 1967 | 16 | 240 | 774 | 0 | 2 / 0 | Ferencváros | — |
| 1968 | 16 | 240 | 690 | 0 | 2 / 0 | Ferencváros | — |
| 1969 | 16 | 240 | 670 | 0 | 2 / 0 | Újpest | — |
| 1970 | 16 | 128 | 344 | 0 | 1 / 2 | Újpest | — |
| 1970/71 | 16 | 240 | 656 | 0 | 2 / 0 | Újpest | — |
| 1971/72 | 16 | 238 | 666 | 0 | 0 / 2 | Újpest | MTK -2 pontos; Vörös Meteor -2 pontos |
| 1972/73 | 16 | 240 | 670 | 0 | 0 / 2 | Újpest | — |
| 1973/74 | 16 | 240 | 608 | 0 | 2 / 0 | Újpest | — |
| 1974/75 | 15 | 210 | 551 | 0 | 2 / 0 | Újpest | — |
| 1975/76 | 16 | 240 | 724 | 0 | 1 / 1 | Ferencváros | — |
| 1976/77 | 18 | 306 | 963 | 0 | 2 / 0 | Vasas | — |
| 1977/78 | 18 | 306 | 920 | 0 | 2 / 0 | Újpest | — |
| 1978/79 | 18 | 306 | 883 | 0 | 2 / 0 | Újpest | — |
| 1979/80 | 18 | 306 | 965 | 0 | 2 / 0 | Honvéd | — |
| 1980/81 | 18 | 306 | 821 | 0 | 2 / 0 | Ferencváros | — |
| 1981/82 | 18 | 306 | 904 | 0 | 2 / 0 | Győri ETO | — |
| 1982/83 | 16 | 240 | 751 | 0 | 2 / 0 | Győri ETO | — |
| 1983/84 | 16 | 240 | 669 | 0 | 0 / 2 | Honvéd | — |
| 1984/85 | 16 | 240 | 639 | 0 | 2 / 0 | Honvéd | — |
| 1985/86 | 16 | 240 | 607 | 0 | 0 / 2 | Honvéd | — |
| 1986/87 | 16 | 240 | 585 | 0 | 2 / 0 | MTK | — |
| 1987/88 | 16 | 240 | 621 | 0 | 2 / 0 | Honvéd | — |
| 1988/89 | 16 | 240 | 605 | 0 | 0 / 1 | Honvéd | — |
| 1989/90 | 16 | 240 | 520 | 0 | 1 / 0 | Újpest | — |
| 1990/91 | 16 | 240 | 545 | 0 | 1 / 0 | Honvéd | — |
| 1991/92 | 16 | 240 | 600 | 0 | 1 / 0 | Ferencváros | — |
| 1992/93 | 16 | 240 | 597 | 0 | 2 / 0 | Honvéd | — |
| 1993/94 | 16 | 240 | 659 | 0 | 2 / 0 | Vác | — |
| 1994/95 | 16 | 240 | 683 | 0 | 1 / 1 | Ferencváros | Győri ETO -3 pontos |
| 1995/96 | 16 | 240 | 678 | 0 | 1 / 1 | Ferencváros | Pécsi MFC -3 pontos |
| 1996/97 | 18 | 306 | 842 | 0 | 2 / 0 | MTK | — |
| 1997/98 | 18 | 306 | 850 | 0 | 1 / 0 | Újpest | — |
| 1998/99 | 18 | 306 | 859 | 0 | 1 / 1 | MTK | — |
| 1999/00 | 18 | 291 | 721 | 0 | 0 / 1 | Dunaújváros FC | — |
| 2000/01 | 16 | 244 | 750 | 0 | 3 / 0 | Ferencváros | — |
| 2001/02 | 12 | 228 | 698 | 0 | 3 / 0 | Zalaegerszeg | — |
| 2002/03 | 12 | 192 | 584 | 0 | 3 / 0 | MTK | — |
| 2003/04 | 12 | 192 | 499 | 0 | 3 / 0 | Ferencváros | — |
| 2004/05 | 16 | 240 | 681 | 0 | 2 / 0 | Debrecen | MTK -1 pontos; Videoton -3 pontos; Békéscsaba -15 pontos |
| 2005/06 | 16 | 240 | 707 | 0 | 2 / 0 | Debrecen | — |
| 2006/07 | 16 | 240 | 677 | 0 | 2 / 0 | Debrecen | Újpest -3 pontos |
| 2007/08 | 16 | 240 | 740 | 0 | 2 / 0 | MTK | Sopron -11 pontos |
| 2008/09 | 16 | 240 | 710 | 0 | 2 / 0 | Debrecen | — |
| 2009/10 | 16 | 240 | 707 | 0 | 2 / 0 | Debrecen | — |
| 2010/11 | 16 | 240 | 690 | 0 | 1 / 1 | Videoton | — |
| 2011/12 | 16 | 240 | 648 | 0 | 1 / 1 | Debrecen | Vasas -2 pontos |
| 2012/13 | 16 | 240 | 639 | 0 | 2 / 0 | Győri ETO | — |
| 2013/14 | 16 | 240 | 662 | 0 | 2 / 0 | Debrecen | — |
| 2014/15 | 16 | 240 | 586 | 0 | 2 / 0 | Videoton | Dunaújváros PASE -1 pontos |
| 2015/16 | 12 | 198 | 483 | 0 | 2 / 0 | Ferencváros | — |
| 2016/17 | 12 | 198 | 521 | 0 | 2 / 0 | Honvéd | — |
| 2017/18 | 12 | 198 | 553 | 0 | 2 / 0 | Videoton | — |
| 2018/19 | 12 | 198 | 512 | 0 | 2 / 0 | Ferencváros | — |
| 2019/20 | 12 | 198 | 543 | 0 | 2 / 0 | Ferencváros | — |
| 2020/21 | 12 | 198 | 597 | 0 | 2 / 0 | Ferencváros | — |
| 2021/22 | 12 | 198 | 562 | 0 | 2 / 0 | Ferencváros | — |
| 2022/23 | 12 | 198 | 530 | 0 | 2 / 0 | Ferencváros | — |
| 2023/24 | 12 | 198 | 603 | 0 | 2 / 0 | Ferencváros | — |
| 2024/25 | 12 | 198 | 553 | 0 | 2 / 0 | Ferencváros | — |
| 2025/26 | 12 | 198 | 594 | 0 | 2 / 0 | Győri ETO | — |

## Conferência e ocorrências, temporada a temporada

### 1901

- artilheiro com o clube sem cadastro na lista da RSSSF: Miltiades Manno (Budapesti FC)

### 1902

- tabela da Wikipédia x jogos — MÚE tabela [8, 1, 1, 6, 7, 8, 3] jogos [8, 1, 1, 6, 7, 5, 3] (a tabela da RSSSF fecha com os jogos)
- Budapesti SC não está na temporada seguinte, mas não caiu: não está em 1903, quando a 1ª divisão passou de 5 para 8 clubes; as fontes (Wikipédia, RSSSF, magyarfutball) não dizem por quê (o clube acabou em 1905, pela en.wikipedia)
- rebaixados (—) diferentes da marca da Wikipédia (Budapesti SC)
- artilheiro com o clube sem cadastro na lista da RSSSF: Miltiades Manno (Budapesti FC)

### 1903

- sem ocorrências

### 1904

- BTC não está na temporada seguinte, mas não caiu: não se inscreveu para 1905, alegando os compromissos internacionais (magyarfutball, 1905)

### 1905

- tabela da Wikipédia x jogos — 33 FC tabela [16, 5, 2, 9, 15, 42, 12] jogos [16, 4, 2, 10, 15, 42, 10]
- tabela da Wikipédia x jogos — MAFC tabela [16, 1, 0, 15, 6, 70, 2] jogos [16, 2, 0, 14, 6, 70, 4]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- Postás não está na temporada seguinte, mas não caiu: deixou a federação e o campeonato depois que o título de 1905 lhe foi tirado na mesa (magyarfutball, 1906/07)
- artilheiro: as fontes divergem nos gols, sem 3ª fonte; fica a RSSSF (Károly: 23 gols na RSSSF e 15 na Wikipédia húngara)

### 1906/07

- sem ocorrências

### 1907/08

- sem ocorrências

### 1908/09

- sem ocorrências

### 1909/10

- sem ocorrências

### 1910/11

- tabela da Wikipédia x jogos — BTC tabela [18, 7, 4, 7, 29, 33, 18] jogos [18, 7, 4, 7, 28, 33, 18]
- tabela da Wikipédia x jogos — Magyar AC tabela [18, 8, 1, 9, 32, 35, 17] jogos [18, 8, 1, 9, 32, 34, 17]
- tabela da RSSSF x jogos — BTC tabela [18, 7, 4, 7, 29, 33, 18] jogos [18, 7, 4, 7, 28, 33, 18]
- tabela da RSSSF x jogos — Magyar AC tabela [18, 8, 1, 9, 32, 35, 17] jogos [18, 8, 1, 9, 32, 34, 17]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1911/12

- Terézvárosi TC x III. Kerületi TVE: fica 0-1; a matriz da Wikipédia dá 1-0 (invertido), que não fecha com as tabelas

### 1912/13

- sem ocorrências

### 1913/14

- sem ocorrências

### 1916/17

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['BAK', 'Magyar AC'])

### 1917/18

- artilheiro: as fontes divergem nos gols, sem 3ª fonte; fica a RSSSF (Schaffer: 42 na RSSSF e 46 na Wikipédia húngara)

### 1918/19

- tabela da Wikipédia x jogos — BAK tabela [22, 3, 7, 12, 21, 41, 13] jogos [21, 4, 5, 12, 21, 41, 13]
- tabela da RSSSF x jogos — BAK tabela [21, 3, 7, 12, 21, 41, 13] jogos [21, 4, 5, 12, 21, 41, 13]

### 1919/20

- sem ocorrências

### 1920/21

- sem ocorrências

### 1921/22

- sem ocorrências

### 1922/23

- sem ocorrências

### 1923/24

- sem ocorrências

### 1924/25

- tabela da RSSSF x jogos — BTC tabela [22, 3, 6, 13, 13, 26, 12] jogos [22, 3, 6, 13, 13, 36, 12] (a tabela da Wikipédia fecha com os jogos)

### 1925/26

- VAC em 12º: perdeu os pontos por irregularidades graves, foi posto em último e suspenso por um ano (magyarfutball); a Wikipédia o deixa em 10º
- BEAC não está na temporada seguinte, mas não caiu: amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o magyarfutball não o marca como saído)
- Erzsébeti TC não está na temporada seguinte, mas não caiu: amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o magyarfutball não o marca como saído)
- Törekvés não está na temporada seguinte, mas não caiu: amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o magyarfutball não o marca como saído)
- rebaixados (VAC) diferentes da marca da Wikipédia (BEAC, Erzsébeti TC, Törekvés, VAC)

### 1926/27

- sem ocorrências

### 1927/28

- sem ocorrências

### 1928/29

- sem ocorrências

### 1929/30

- sem ocorrências

### 1930/31

- sem ocorrências

### 1931/32

- sem ocorrências

### 1932/33

- tabela da Wikipédia x jogos — Honvéd tabela [22, 6, 7, 9, 40, 55, 19] jogos [22, 7, 6, 9, 40, 54, 20]
- tabela da Wikipédia x jogos — Szegedi AK tabela [22, 7, 5, 10, 32, 47, 19] jogos [22, 7, 4, 11, 31, 47, 18]
- tabela da RSSSF x jogos — Honvéd tabela [22, 6, 7, 9, 40, 55, 19] jogos [22, 7, 6, 9, 40, 54, 20]
- tabela da RSSSF x jogos — Szegedi AK tabela [22, 7, 5, 10, 32, 47, 19] jogos [22, 7, 4, 11, 31, 47, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1933/34

- artilheiro: as fontes divergem nos gols, sem 3ª fonte; fica a RSSSF (Toldi: 24 na RSSSF e 27 na Wikipédia húngara)

### 1934/35

- sem ocorrências

### 1935/36

- tabela da RSSSF x jogos — Honvéd tabela [26, 12, 5, 6, 60, 56, 29] jogos [26, 12, 5, 9, 60, 56, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Bocskai tabela [26, 9, 6, 9, 55, 51, 24] jogos [26, 9, 6, 11, 55, 51, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Szegedi AK tabela [26, 9, 5, 11, 35, 52, 23] jogos [26, 9, 5, 12, 35, 52, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — III. Kerületi TVE tabela [26, 10, 3, 12, 38, 57, 23] jogos [26, 10, 3, 13, 38, 57, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Törekvés tabela [26, 6, 3, 13, 40, 86, 15] jogos [26, 6, 3, 17, 40, 86, 15] (a tabela da Wikipédia fecha com os jogos)

### 1936/37

- tabela da RSSSF x jogos — MTK tabela [22, 20, 3, 3, 95, 34, 43] jogos [26, 20, 3, 3, 95, 34, 43] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ferencváros tabela [22, 20, 2, 4, 102, 32, 42] jogos [26, 20, 2, 4, 102, 32, 42] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Újpest tabela [22, 17, 3, 6, 101, 39, 37] jogos [26, 17, 3, 6, 101, 39, 37] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Phöbus tabela [22, 17, 2, 7, 54, 31, 36] jogos [26, 17, 2, 7, 54, 31, 36] (a tabela da Wikipédia fecha com os jogos)

### 1937/38

- sem ocorrências

### 1938/39

- tabela da Wikipédia x jogos — MTK tabela [26, 18, 5, 3, 74, 32, 41] jogos [26, 18, 5, 3, 74, 33, 41]
- tabela da Wikipédia x jogos — Bocskai tabela [26, 4, 5, 17, 33, 80, 13] jogos [26, 4, 5, 17, 34, 80, 13]
- tabela da RSSSF x jogos — MTK tabela [26, 18, 5, 3, 74, 32, 41] jogos [26, 18, 5, 3, 74, 33, 41]
- tabela da RSSSF x jogos — Bocskai tabela [26, 4, 5, 17, 33, 80, 13] jogos [26, 4, 5, 17, 34, 80, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- Phöbus não está na temporada seguinte, mas não caiu: 8º de 14; em 1939 o Phöbus FC virou Phöbus SE e não jogou 1939/40 (en.wikipedia; o magyarfutball não o marca como saído)

### 1939/40

- MTK não está na temporada seguinte, mas não caiu: o clube (Hungária) foi dissolvido em 1940 pelas leis antijudaicas e voltou em 1945 (o magyarfutball não o marca como saído)

### 1940/41

- sem ocorrências

### 1941/42

- sem ocorrências

### 1942/43

- Újpest x Csepel: fica 0-4; a matriz da Wikipédia dá 4-0 (invertido), que não fecha com as tabelas
- tabela da Wikipédia x jogos — Elektromos tabela [30, 10, 5, 15, 63, 54, 25] jogos [30, 10, 5, 15, 63, 52, 25]
- tabela da Wikipédia x jogos — Szegedi AK tabela [30, 8, 3, 19, 60, 115, 19] jogos [30, 8, 3, 19, 58, 115, 19]
- tabela da RSSSF x jogos — Elektromos tabela [30, 10, 5, 15, 63, 54, 25] jogos [30, 10, 5, 15, 63, 52, 25]
- tabela da RSSSF x jogos — Szegedi AK tabela [30, 8, 3, 19, 60, 115, 19] jogos [30, 8, 3, 19, 58, 115, 19]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1943/44

- tabela da Wikipédia x jogos — Honvéd tabela [30, 11, 6, 13, 66, 64, 28] jogos [30, 11, 5, 14, 64, 64, 27]
- tabela da Wikipédia x jogos — Vasas tabela [30, 8, 11, 11, 54, 61, 27] jogos [30, 9, 10, 11, 54, 59, 28]
- tabela da RSSSF x jogos — Honvéd tabela [30, 11, 6, 13, 66, 64, 28] jogos [30, 11, 5, 14, 64, 64, 27]
- tabela da RSSSF x jogos — Vasas tabela [30, 8, 11, 11, 54, 61, 27] jogos [30, 9, 10, 11, 54, 59, 28]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Honvéd', 'Vasas'])

### 1945

- sem ocorrências

### 1945/46

- classificação pelos grupos finais (o do título, 1º a 10º, e o de rebaixamento, 11º a 20º, com os números publicados: os 8 jogos da 1ª fase entre os clubes do grupo mais os 10 novos), depois os eliminados na 1ª fase (11º a 14º de cada grupo regional, 21º a 28º) (D-74)
- tabela (Grupo Leste) da Wikipédia x jogos — Salgótarján tabela [26, 9, 5, 12, 56, 61, 23] jogos [26, 9, 5, 12, 56, 64, 23] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Szegedi AK tabela [18, 8, 1, 9, 47, 47, 17] jogos [18, 9, 1, 8, 47, 47, 19]
- tabela da Wikipédia x jogos — Haladás tabela [18, 6, 1, 11, 29, 27, 13] jogos [18, 5, 1, 12, 29, 27, 11]
- tabela da Wikipédia x jogos — Soroksár tabela [18, 10, 2, 6, 42, 29, 22] jogos [18, 9, 4, 5, 42, 29, 22]
- tabela da Wikipédia x jogos — Dorog tabela [18, 8, 5, 5, 36, 38, 21] jogos [18, 9, 3, 6, 36, 38, 21]

### 1946/47

- rebaixados (Dorog, Perecesi TK, Soroksár, Testvériség) diferentes da marca da Wikipédia (Perecesi TK, Testvériség)

### 1947/48

- sem ocorrências

### 1948/49

- Szentlőrinci AC não está na temporada seguinte, mas não caiu: fundiu-se com o Postás SE (magyarfutball)

### 1949/50

- Gamma FC não está na temporada seguinte, mas não caiu: o Teherfuvar MSE fundiu-se com o Előre SE, que por isso ficou na NB I em 1950 (magyarfutball)

### 1950

- tabela da RSSSF x jogos — MTK tabela [15, 11, 3, 2, 54, 25, 24] jogos [15, 11, 2, 2, 54, 25, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Újpest tabela [15, 9, 2, 3, 37, 23, 21] jogos [15, 9, 3, 3, 37, 23, 21] (a tabela da Wikipédia fecha com os jogos)

### 1951

- sem ocorrências

### 1952

- sem ocorrências

### 1953

- Szegedi Honvéd não está na temporada seguinte, mas não caiu: extinto em 22/12/1953; a vaga na NB I passou ao Szegedi Haladás (magyarfutball)

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1957

- sem ocorrências

### 1957/58

- sem ocorrências

### 1958/59

- sem ocorrências

### 1959/60

- tabela da RSSSF x jogos — Ferencváros tabela [26, 14, 4, 5, 56, 31, 35] jogos [26, 14, 7, 5, 56, 31, 35] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Vasas tabela [26, 12, 7, 6, 44, 29, 32] jogos [26, 12, 8, 6, 44, 29, 32] (a tabela da Wikipédia fecha com os jogos)

### 1960/61

- tabela da RSSSF x jogos — MTK tabela [26, 13, 4, 7, 53, 42, 32] jogos [26, 13, 6, 7, 53, 42, 32] (a tabela da Wikipédia fecha com os jogos)

### 1961/62

- sem ocorrências

### 1962/63

- sem ocorrências

### 1963

- tabela da Wikipédia x jogos — Ferencváros tabela [13, 7, 3, 3, 15, 9, 17] jogos [13, 7, 3, 3, 33, 18, 17] (a tabela da RSSSF fecha com os jogos)

### 1964

- sem ocorrências

### 1965

- tabela da RSSSF x jogos — Újpest tabela [26, 14, 7, 7, 52, 30, 33] jogos [26, 14, 5, 7, 52, 30, 33] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Honvéd tabela [26, 12, 6, 7, 47, 30, 31] jogos [26, 12, 7, 7, 47, 30, 31] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Győri ETO tabela [26, 12, 9, 8, 41, 30, 30] jogos [26, 12, 6, 8, 41, 30, 30] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Tatabánya tabela [26, 9, 6, 8, 30, 32, 27] jogos [26, 9, 9, 8, 30, 32, 27] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ózd tabela [26, 9, 9, 13, 29, 57, 22] jogos [26, 9, 4, 13, 29, 57, 22] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Dorog tabela [26, 6, 6, 11, 26, 40, 21] jogos [26, 6, 9, 11, 26, 40, 21] (a tabela da Wikipédia fecha com os jogos)

### 1966

- sem ocorrências

### 1967

- sem ocorrências

### 1968

- sem ocorrências

### 1969

- sem ocorrências

### 1970

- tabela (Grupo A) da Wikipédia x jogos — Diósgyőr tabela [14, 7, 4, 3, 16, 13, 18] jogos [14, 6, 4, 4, 17, 15, 16]
- tabela (Grupo A) da Wikipédia x jogos — Tatabánya tabela [14, 4, 4, 6, 15, 17, 12] jogos [14, 5, 4, 5, 14, 15, 14]
- tabela (Grupo A) da RSSSF x jogos — Diósgyőr tabela [14, 7, 4, 3, 16, 13, 18] jogos [14, 6, 4, 4, 17, 15, 16]
- tabela (Grupo A) da RSSSF x jogos — Tatabánya tabela [14, 4, 4, 6, 15, 17, 12] jogos [14, 5, 4, 5, 14, 15, 14]

### 1970/71

- sem ocorrências

### 1971/72

- tabela da Wikipédia x jogos — Ferencváros tabela [30, 14, 8, 8, 59, 36, 34] jogos [29, 14, 8, 7, 59, 36, 34]
- tabela da Wikipédia x jogos — MTK tabela [30, 8, 8, 14, 37, 41, 22] jogos [29, 8, 8, 13, 37, 41, 22]
- tabela da Wikipédia x jogos — Vörös Meteor tabela [30, 5, 13, 12, 26, 35, 21] jogos [28, 5, 13, 10, 26, 35, 21]
- tabela da RSSSF x jogos — Ferencváros tabela [30, 14, 8, 8, 59, 36, 36] jogos [29, 14, 8, 7, 59, 36, 34]
- tabela da RSSSF x jogos — MTK tabela [30, 8, 8, 14, 37, 41, 22] jogos [29, 8, 8, 13, 37, 41, 22]
- tabela da RSSSF x jogos — Vörös Meteor tabela [30, 5, 13, 12, 26, 35, 21] jogos [28, 5, 13, 10, 26, 35, 21]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- 238 jogos para 16 clubes (esperados 240)

### 1972/73

- tabela da Wikipédia x jogos — Salgótarján tabela [30, 9, 7, 14, 40, 50, 25] jogos [30, 10, 6, 14, 42, 50, 26]
- tabela da Wikipédia x jogos — Pécsi MFC tabela [30, 7, 11, 12, 27, 41, 25] jogos [30, 7, 10, 13, 27, 43, 24]
- tabela da RSSSF x jogos — Salgótarján tabela [30, 9, 7, 14, 40, 50, 25] jogos [30, 10, 6, 14, 42, 50, 26]
- tabela da RSSSF x jogos — Pécsi MFC tabela [30, 7, 11, 12, 27, 41, 25] jogos [30, 7, 10, 13, 27, 43, 24]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1973/74

- Vörös Meteor não está na temporada seguinte, mas não caiu: começou 1974/75 e fundiu-se com o MTK no meio da temporada (magyarfutball)

### 1974/75

- sem ocorrências

### 1975/76

- tabela da RSSSF x jogos — Haladás tabela [30, 11, 7, 11, 36, 43, 29] jogos [30, 11, 7, 12, 36, 43, 29] (a tabela da Wikipédia fecha com os jogos)

### 1976/77

- sem ocorrências

### 1977/78

- sem ocorrências

### 1978/79

- sem ocorrências

### 1979/80

- sem ocorrências

### 1980/81

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Pécsi MFC', 'Győri ETO'])

### 1981/82

- sem ocorrências

### 1982/83

- artilheiro com o clube sem cadastro na lista da RSSSF: Lajos Dobány (Pécsi MSC / Haladás VSE)

### 1983/84

- Volán x Honvéd: a matriz da Wikipédia não tem o jogo; entra 0-0 decidido fora de campo, sem pontos (resultado de campo anulado pela federação; registrado 0-0, sem pontos para os dois (magyarfutball; na matriz da Wikipédia, "–" com a nota "declared void, no points for both teams"))
- Diósgyőr x Nyíregyháza: a matriz da Wikipédia não tem o jogo; entra 0-0 decidido fora de campo, sem pontos (resultado de campo anulado pela federação; registrado 0-0, sem pontos para os dois (magyarfutball; na matriz da Wikipédia, "–" com a nota "declared void"))
- tabela da Wikipédia x jogos — Honvéd tabela [30, 19, 6, 5, 63, 24, 44] jogos [30, 19, 7, 4, 63, 24, 45]
- tabela da Wikipédia x jogos — Volán tabela [30, 7, 10, 13, 42, 54, 24] jogos [30, 7, 11, 12, 42, 54, 25]
- tabela da Wikipédia x jogos — Nyíregyháza tabela [30, 7, 8, 15, 28, 47, 22] jogos [30, 7, 9, 14, 28, 47, 23]
- tabela da Wikipédia x jogos — Diósgyőr tabela [30, 2, 9, 19, 25, 53, 13] jogos [30, 2, 10, 18, 25, 53, 14]
- tabela da RSSSF x jogos — Honvéd tabela [30, 19, 6, 5, 63, 24, 40] jogos [30, 19, 7, 4, 63, 24, 45]
- tabela da RSSSF x jogos — Volán tabela [30, 7, 10, 13, 42, 54, 24] jogos [30, 7, 11, 12, 42, 54, 25]
- tabela da RSSSF x jogos — Nyíregyháza tabela [30, 7, 8, 15, 28, 47, 22] jogos [30, 7, 9, 14, 28, 47, 23]
- tabela da RSSSF x jogos — Diósgyőr tabela [30, 2, 9, 19, 25, 53, 13] jogos [30, 2, 10, 18, 25, 53, 14]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)

### 1984/85

- sem ocorrências

### 1985/86

- tabela da Wikipédia x jogos — Győri ETO tabela [30, 13, 11, 6, 60, 43, 37] jogos [30, 13, 11, 6, 60, 44, 37]
- tabela da Wikipédia x jogos — Újpest tabela [30, 8, 9, 13, 32, 44, 25] jogos [30, 8, 9, 13, 33, 44, 25]
- tabela da RSSSF x jogos — Győri ETO tabela [30, 13, 11, 6, 60, 43, 37] jogos [30, 13, 11, 6, 60, 44, 37]
- tabela da RSSSF x jogos — Újpest tabela [30, 8, 9, 13, 32, 44, 25] jogos [30, 8, 9, 13, 33, 44, 25]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1986/87

- sem ocorrências

### 1987/88

- sem ocorrências

### 1988/89

- Békéscsaba x Ferencváros: Békéscsaba venceu nos pênaltis (a matriz da Wikipédia dá 4-5 para o Ferencváros, mas as tabelas da Wikipédia e do magyarfutball contam 4 vitórias nos pênaltis do Ferencváros (59 pontos) e uma a mais do Békéscsaba (46); o placar dos pênaltis não está nas fontes)
- tabela da Wikipédia x jogos — Győri ETO tabela [30, 16, 5, 9, 44, 31, 56] jogos [30, 16, 5, 9, 43, 31, 56]
- tabela da Wikipédia x jogos — Zalaegerszeg tabela [30, 7, 9, 14, 37, 44, 34] jogos [30, 7, 9, 14, 38, 44, 34]
- tabela da Wikipédia x jogos — Dunaújváros FC tabela [30, 3, 11, 16, 27, 53, 26] jogos [30, 3, 11, 16, 26, 52, 26]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)

### 1989/90

- sem ocorrências

### 1990/91

- sem ocorrências

### 1991/92

- sem ocorrências

### 1992/93

- sem ocorrências

### 1993/94

- sem ocorrências

### 1994/95

- tabela da RSSSF x jogos — SFAC Sopron tabela [30, 6, 10, 14, 36, 56, 25] jogos [30, 6, 10, 14, 36, 56, 28] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Nagykanizsa', 'SFAC Sopron'])

### 1995/96

- tabela da RSSSF x jogos — Győri ETO tabela [30, 6, 9, 15, 34, 55, 27] jogos [30, 6, 9, 15, 34, 54, 27] (a tabela da Wikipédia fecha com os jogos)
- artilheiro com o clube sem cadastro na lista da RSSSF: Igor Nicsenko (Stadler FC / Ferencvárosi)

### 1996/97

- sem ocorrências

### 1997/98

- sem ocorrências

### 1998/99

- tabela da RSSSF x jogos — BVSC tabela [34, 7, 6, 21, 34, 53, 26] jogos [34, 7, 6, 21, 34, 53, 27] (a tabela da Wikipédia fecha com os jogos)
- Gázszer não está na temporada seguinte, mas não caiu: jogou 1999/00 até a 17ª rodada e vendeu a vaga ao Pécsi MFC (magyarfutball; D-70)
- D-228: 8 jogos sem data sob um intervalo de datas na página da RSSSF ("[Sep 26,27]"): "data entre ... (a página dá só o intervalo)" na observação

### 1999/00

- os 17 jogos do Gázszer (rodadas 1 a 17) estão na matriz com o nome do Pécsi MFC: voltam ao Gázszer (transfermarkt; D-70); a classificação fica com a linha oficial do Pécsi MFC
- 19 jogos do Szeged LC anulados (n/p, sem placar; o de campo na observação): o Szeged LC desistiu depois da 17ª rodada e os resultados dele foram apagados (magyarfutball; nota da matriz da Wikipédia)
- tabela da Wikipédia x jogos — Pécsi MFC tabela [32, 11, 12, 9, 41, 47, 45] jogos [16, 5, 5, 6, 22, 26, 20]
- tabela da Wikipédia x jogos — Győri ETO tabela [32, 12, 8, 12, 52, 36, 44] jogos [32, 13, 8, 11, 53, 34, 47]
- tabela da Wikipédia x jogos — Nyíregyháza tabela [32, 12, 8, 12, 32, 42, 44] jogos [32, 12, 8, 12, 31, 42, 44]
- tabela da Wikipédia x jogos — Nagykanizsa tabela [32, 7, 10, 15, 27, 44, 31] jogos [32, 7, 10, 15, 27, 43, 31]
- tabela da Wikipédia x jogos — Diósgyőr tabela [32, 5, 9, 18, 26, 56, 24] jogos [32, 4, 9, 19, 24, 57, 21]
- tabela da Wikipédia x jogos — Szeged LC tabela [0, 0, 0, 0, 0, 0, 0] jogos None
- os jogos da matriz não fecham com as tabelas publicadas em 6 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 10 posições (ex.: ['Pécsi MFC', 'Győri ETO'])
- 291 jogos para 18 clubes (esperados 272)
- D-228: 8 jogos sem data sob um intervalo de datas na página da RSSSF ("[Sep 26,27]"): "data entre ... (a página dá só o intervalo)" na observação

### 2000/01

- classificação pela tabela da 2ª fase com o bônus da 1ª (D-74); os eliminados na 1ª fase em 13º a 16º
- Újpest e Győri ETO empatados com 40 pontos: a Wikipédia e a RSSSF põem o Újpest em 4º, o magyarfutball o Győri ETO; fica a ordem das duas
- Debrecen (11º) caiu em campo e ficou na NB I com a licença do BKV Előre, que subiu e desistiu (magyarfutball, RSSSF); o Haladás (7º do grupo A) caiu para a 2ª fase da NB I/B e voltou no mesmo ano, por isso está em 2001/02
- rebaixados (Nagykanizsa, Nyíregyháza, Pécsi MFC, Tatabánya) diferentes da marca da Wikipédia (Haladás, Nagykanizsa, Nyíregyháza, Pécsi MFC, Tatabánya)
- hora do ogol que passa da meia-noite no horário de Budapeste (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 2001/02

- Haladás x Győri ETO: 0-3 decidido fora de campo (0-3 dado pela federação; em campo, 0-0 (o Haladás escalou seis estrangeiros, e só cinco eram permitidos; RSSSF: "Haladás awd Györ [awarded 0-3; originally 0-0]", e nota da matriz da Wikipédia))
- hora do ogol que passa da meia-noite no horário de Budapeste (a marca de hora desconhecida do ogol), fica sem hora: 198 jogos

### 2002/03

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dunaújváros FC x Honvéd, ogol 2003-04-16, RSSSF 2003-09-14)
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Békéscsaba: ogol 3-0, 4-2; Wikipédia 4-2, 3-2
- hora do ogol que passa da meia-noite no horário de Budapeste (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 2003/04

- 60 jogos dos grupos finais sem rodada no ogol: rodada da RSSSF (Round 23 a 32), contada dentro da fase (1 a 10)
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Békéscsaba x Győri ETO, ogol 2004-05-19, RSSSF 2003-11-22)
- placar diferente na matriz da Wikipédia — Újpest x Debrecen: ogol 3-0, 3-1; Wikipédia 3-1, 0-2
- Siófok não está na temporada seguinte, mas não caiu: fusão: o Balaton FC (Siófok) fundiu-se com o Diósgyőri VTK, que seguiu em Miskolc como DVTK (RSSSF; D-73)
- rebaixados (Haladás) diferentes da marca da Wikipédia (Siófok)

### 2004/05

- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Pécsi MFC x Honvéd, ogol 2004-08-14, RSSSF 2004-08-15)
- hora do ogol que passa da meia-noite no horário de Budapeste (a marca de hora desconhecida do ogol), fica sem hora: 93 jogos

### 2005/06

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Diósgyőr x Videoton, ogol 2005-08-07, RSSSF 2005-08-06)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Tatabánya', 'Ferencváros'])
- Ferencváros não está na temporada seguinte, mas não caiu: expulso da 1ª divisão: a licença de 2006/07 foi retirada em 25/07/2006, três dias antes do início da temporada, por não cumprir as exigências financeiras (RSSSF hong06: "Expelled"; o Vasas, 15º, ficou com a vaga)
- rebaixados (Pápa) diferentes da marca da Wikipédia (Ferencváros, Pápa)
- hora do ogol que passa da meia-noite no horário de Budapeste (a marca de hora desconhecida do ogol), fica sem hora: 15 jogos

### 2006/07

- Honvéd x REAC (2006-09-10): fica REAC 3-4 Honvéd (mando da matriz da Wikipédia); o ogol dá Honvéd 4-3 REAC
- REAC x Honvéd (2007-03-10): fica Honvéd 2-1 REAC (mando da matriz da Wikipédia); o ogol dá REAC 1-2 Honvéd
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Zalaegerszeg x Újpest, ogol 2007-03-12, RSSSF 2007-03-11)
- placar diferente na matriz da Wikipédia — Videoton x Sopron: ogol 3-1; Wikipédia 3-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Kaposvár', 'Honvéd'])

### 2007/08

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Diósgyőr x Honvéd, ogol 2007-08-25, RSSSF 2007-08-24)
- rebaixados (Sopron, Tatabánya) diferentes da marca da Wikipédia (Tatabánya)
- artilheiro pela Wikipédia (en e hu): Róbert Waltner (Zalaegerszeg), 18; a lista da RSSSF erra ("Gábor Urbán,", MTK, 11)

### 2008/09

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Honvéd', 'Nyíregyháza'])

### 2009/10

- Zalaegerszeg x Debrecen (2009-11-29): fica Debrecen 5-3 Zalaegerszeg (mando da matriz da Wikipédia); o ogol dá Zalaegerszeg 3-5 Debrecen
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Haladás x Kaposvár, ogol 2010-03-06, RSSSF 2010-03-05)
- artilheiro com o clube sem cadastro na lista da RSSSF: Nemanja Nikolic (Kaposvár / Videoton)

### 2010/11

- Szolnoki MÁV x Debrecen (2010-11-07): fica Debrecen 4-0 Szolnoki MÁV (mando da matriz da Wikipédia); o ogol dá Szolnoki MÁV 0-4 Debrecen
- Debrecen x Szolnoki MÁV (2011-05-10): fica Szolnoki MÁV 1-2 Debrecen (mando da matriz da Wikipédia); o ogol dá Debrecen 2-1 Szolnoki MÁV
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: MTK x Győri ETO, ogol 2011-03-11, RSSSF 2010-11-09)
- tabela da Wikipédia x jogos — Paks tabela [30, 17, 5, 8, 54, 37, 56] jogos [30, 17, 5, 8, 54, 38, 56] (a tabela da RSSSF fecha com os jogos)

### 2011/12

- Ferencváros x Kecskemét (2012-04-21): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 2-1
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Videoton x Haladás, ogol 2011-09-10, RSSSF 2011-10-26)
- placar diferente na matriz da Wikipédia — Haladás x Pécsi MFC: ogol 0-0; Wikipédia 1-1
- tabela da Wikipédia x jogos — Kecskemét tabela [30, 13, 6, 11, 48, 38, 45] jogos [30, 13, 6, 11, 47, 39, 45] (a tabela da RSSSF fecha com os jogos)

### 2012/13

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: Paks x Videoton (2012-09-29, 18:30 no ogol)

### 2013/14

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Kecskemét x Haladás, ogol 2013-08-23, RSSSF 2013-08-13)
- placar diferente na matriz da Wikipédia — Haladás x Paks: ogol 0-1; Wikipédia 1-3

### 2014/15

- Kecskemét x Pápa (2014-08-09): fica Pápa 3-2 Kecskemét (mando da matriz da Wikipédia); o ogol dá Kecskemét 2-3 Pápa
- Puskás Akadémia x Videoton (2014-08-30): fica Videoton 3-0 Puskás Akadémia (mando da matriz da Wikipédia); o ogol dá Puskás Akadémia 0-3 Videoton
- Dunaújváros PASE x Nyíregyháza (2014-09-13): fica Nyíregyháza 0-0 Dunaújváros PASE (mando da matriz da Wikipédia); o ogol dá Dunaújváros PASE 0-0 Nyíregyháza
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Videoton x Pápa, ogol 2014-07-26, RSSSF 2014-07-25)
- Győri ETO não está na temporada seguinte, mas não caiu: não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: "Denied Licence"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)
- Kecskemét não está na temporada seguinte, mas não caiu: não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: "Denied Licence"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)
- Pécsi MFC não está na temporada seguinte, mas não caiu: não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: "Denied Licence"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)
- Nyíregyháza não está na temporada seguinte, mas não caiu: não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: "Denied Licence"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)
- rebaixados (Dunaújváros PASE, Pápa) diferentes da marca da Wikipédia (Dunaújváros PASE, Győri ETO, Kecskemét, Nyíregyháza, Pápa, Pécsi MFC)

### 2015/16

- Debrecen x Ferencváros (2015-08-22): fica 0-3 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas
- 13 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: MTK x Honvéd, ogol 2015-10-23, RSSSF 2015-10-24)
- placar diferente na matriz da Wikipédia — Debrecen x MTK: ogol 1-0, 3-1; Wikipédia 3-1, 3-1
- hora do ogol que passa da meia-noite no horário de Budapeste (a marca de hora desconhecida do ogol), fica sem hora: MTK x Honvéd (2015-10-23, 20:00 no ogol)

### 2016/17

- placar diferente na matriz da Wikipédia — Diósgyőr x Vasas: ogol 1-1, 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Ferencváros x Mezőkövesd: ogol 2-2, 3-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Gyirmót x Ferencváros: ogol 0-1, 2-3; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Újpest x MTK: ogol 0-0, 1-2; Wikipédia 0-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Diósgyőr', 'MTK'])

### 2017/18

- Vasas x Haladás (2017-10-17): SUSP no ogol; fica 1-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Haladás x Diósgyőr: ogol 0-3, 0-3; Wikipédia 0-3
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Diósgyőr', 'Balmazújváros'])

### 2018/19

- Mezőkövesd x Puskás Akadémia (2018-09-01): fica 2-0 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas

### 2019/20

- nota de W.O. da RSSSF sem um jogo do ogol: ['Ózd'] x ['Kaposvár'] [[awarded 0-3, Ózdi forfeited]]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Újpest', 'Zalaegerszeg'])

### 2020/21

- Diósgyőr x Újpest (2020-11-06): DA no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Videoton x Puskás Akadémia: ogol 1-1, 3-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Puskás Akadémia x Videoton: ogol 1-0; Wikipédia 1-1, 1-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Újpest', 'MTK'])

### 2021/22

- Zalaegerszeg x Puskás Akadémia (2021-08-18): SUSP no ogol; fica 1-3 pela matriz da Wikipédia
- Mezőkövesd x Gyirmót (2021-08-22): SUSP no ogol; fica 0-0 pela matriz da Wikipédia

### 2022/23

- hora do ogol que passa da meia-noite no horário de Budapeste (a marca de hora desconhecida do ogol), fica sem hora: Debrecen x Újpest (2023-05-27, 21:00 no ogol); Puskás Akadémia x Honvéd (2023-05-27, 21:00 no ogol); Vasas x Videoton (2023-05-27, 21:00 no ogol)

### 2023/24

- sem ocorrências

### 2024/25

- sem ocorrências

### 2025/26

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Kisvárda', 'Nyíregyháza'])

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_hun.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os redirecionamentos): Kispest e Honvéd; MTK, Hungária, Bástya e Vörös Lobogó; Ferencváros e Kinizsi (1950-1956); Újpest e Dózsa; Videoton, Fehérvár e Vidi; Dunaferr e o Dunaújváros FC de 1952 são o mesmo clube. Exceções aos links: o artigo do Dunaújváros PASE (1998) aparece em 1969, 1977/78 e de 1998/99 a 2002/03 para o clube de 1952 (o PASE só jogou a 1ª divisão em 2014/15); o "MOGÜRT" de 1947/48 está ligado ao artigo da fábrica Ikarus na matriz e ao FőTAXI na tabela (fica o FőTAXI); "FC Nagykanizsa" e "Nagykanizsai Olajbányász" são o mesmo time em 1994/95 (um cadastro só, "Nagykanizsa"). Zugló (D-71): o VII. Kerületi SC (1920/21 e 1921/22, o artigo "Turul FC") e o Zuglói AC são dois cadastros; o Zuglói MADISZ de 1945 e 1945/46 é o Zuglói SE. O SZEOL (Szegedi EOL, 1975/76-1976/77) é o Szegedi EAC. Em 1999/00 os jogos do Gázszer (rodadas 1 a 17) ficam com ele, e a classificação com a linha oficial do Pécsi MFC, que comprou a vaga (D-70).
- Os clubes das regiões anexadas na guerra (1938-1944) têm o país de hoje: Nagyváradi AC (Oradea) e Kolozsvári AC (Cluj-Napoca), Romênia; Újvidéki AC (Novi Sad), Sérvia; VSS Košice (o Kassai AC, também na fase nacional de 1908/09), Eslováquia, o mesmo clube do tch-1.
- Nas fontes sem link (ogol, RSSSF), o nome pelos padrões do cadastro (`PADROES`), com os nomes de época da RSSSF ("Bp.Kinizsi" = Ferencváros, "Bp.Dózsa" = Újpest, "KAC" = Kispest = Honvéd, "Bástya" = Szegedi AK até 1931 e "Bp.Bástya" = MTK em 1951-1952).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.
- Nomes de época (D-03, item 6 do parecer de 26/12/2026): o nome da tabela da Wikipédia em cada temporada vira `epoca:<nome>:<faixa>` no `nomes_fonte` quando traz palavra nova ou não tem a palavra principal do nome de hoje (regra comum, `coleta/comum-europa/epocas.py`); a sigla por extenso ("Budapesti AK" do BAK, "FTC") e o nome de hoje mais longo que o de exibição ficam de fora (EPOCAS_IGNORAR).

## O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; só a ficha de cada jogo no ogol.
- **Datas antes de 2000/01:** o ogol não tem os jogos (a página da edição vem vazia); a RSSSF e a Wikipédia só têm a matriz. Fonte possível: magyarfutball.hu (jogo a jogo).
- **Diferenças de um gol entre a matriz e as tabelas** em algumas temporadas antigas: as duas matrizes (Wikipédia e RSSSF) dão o mesmo placar e as duas tabelas outro; fica a matriz nos jogos e os números publicados na classificação (temporada a temporada acima).
- **Matrizes que não fecham por um gol ou um jogo** em temporadas antigas (1905, 1910/11, 1932/33, 1938/39, 1942/43, 1943/44, 1945/46, 1972/73, 1985/86, 1999/00): sem 3ª fonte jogo a jogo, a classificação fica com os números publicados; a Wikipédia húngara (uma página por temporada) pode resolver.
- **1902 Budapesti SC:** não está em 1903 e nenhuma fonte diz por quê (fica "não caiu", com a observação).
