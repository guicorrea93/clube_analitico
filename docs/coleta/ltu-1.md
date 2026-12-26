# Campeonato Lituano — coleta de dados

Gerado por `python coleta/ltu-1/importar.py`. Pacote em `data/coleta/ltu-1/pacote/`.

**Edições:** 56, de 1922 a 2026: os títulos da Lituânia independente na lista da RSSSF ("as independent state"). O campeonato de 1922 a 1938/39 (a liga de Kaunas em 1922 e 1923; grupos regionais e final de 1924 a 1930 e em 1935; liga nacional nos outros anos; "1937" é a 1ª temporada de outono a primavera, como na RSSSF) e o de desde 1990 (1990 com a Aukščiausioji lyga e o mata-mata de 8; outono-primavera de 1991/92 a 1998/99; o outono de transição de 1999; ano civil desde 2000). Ficam de fora 1939/40 (abandonada), 1941 e 1943/44 (incompletas), 1942 e 1942/43 (guerra), a liga da RSS da Lituânia (1945-1989), o grupo B de 1996/97 (2º nível pela RSSSF), as barragens com a I Lyga e 2027.

**Total:** 5719 jogos (4825 com data, 5124 com rodada), 15700 gols, 120 clubes, 1834 gols com autor (33 no mata-mata de 1990, pela Wikipédia em lituano, e 1801 pela RSSSF: o jogo extra de 1994/95 e as rodadas de 2004, 2006, do começo de 2007, de 2022 e de 2026). Sem a ESPN e sem o football-data (não têm a liga lituana): sem cartões, e sem autores dos gols nas outras temporadas. De 1922 a 1938/39, só as tabelas finais e os placares das finais, dos desempates e dos jogos regionais sem tabela.

**Fontes:**
- ogol (zerozero, "liga-lituana"): base dos jogos desde 2005, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (as edições de 1990 a 2004 vêm vazias; 2007 sem a rodada, que fica a da RSSSF); calendários em `data/cache/ogol-ltu-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1991 a 2004, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); antes da guerra, as tabelas (cópia da RSSSF), conferidas com a RSSSF; Wikipédia (lt): o mata-mata de 1990 ("1990 m. Lietuvos futbolo lyga");
- RSSSF: as tabelas finais e os placares das finais de 1922 a 1938/39 (tablesl/litohist.html), a página de cada temporada (lito90.html a lito99b.html, lito00.html a lito09.html, lito2010.html a lito2026.html: as tabelas; os jogos rodada a rodada de 1991, 1991/92, 1995/96, 1996/97 e de 1997/98 a 2026, menos 2011, 2012 e 2025, com a rodada e a data dos jogos da matriz e o voto na conferência do ogol; o mata-mata de 1991 e o jogo extra de 1994/95; os autores dos gols, debaixo de cada jogo, em 2004, 2006, no começo de 2007, em 2022 e em 2026, só no jogo do mesmo par e do mesmo placar, quando a conta fecha: `coleta/lva-1/rsssf_autores.py`), a lista de campeões (litochamp.html) e a de artilheiros (litotops.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); com a RSSSF como 3ª fonte, as correções ficam listadas. Rebaixado = clube que não está na temporada seguinte, depois de buscar o motivo (fusão, desistência, licença negada e exclusão não são queda em campo: D-18). Clube excluído com os resultados anulados: os jogos ficam sem placar (n/p) e ele fica no fim, sem números. Pontos: 2 por vitória até 1994/95, 3 desde 1995/96. Nas edições com grupos regionais, mata-mata ou jogo extra, os números da classificação são os da liga ou dos grupos (o mata-mata e os desempates ficam fora, como as finais da lva-1), e a ordem é a do título: o campeão, o vice e os eliminados em cada fase.

**Formatos:** 1922 e 1923, a liga de Kaunas; 1924 a 1930 e 1935, grupos regionais (Kaunas, Klaipėda, Šiauliai e outros) e o mata-mata entre os campeões (duas finais em 1926; semifinais e a final em dois jogos em 1930; das oitavas à final em 1935); 1931 a 1934, 1936, "1937", 1937/38 e 1938/39, liga nacional (jogo extra pelo título em 1932, 1934 e 1937/38); 1990, a Aukščiausioji lyga e o mata-mata de 8 com os clubes da Liga Báltica; 1991, turno único e mata-mata dos 4 primeiros; 1991/92 a 1994/95, liga (jogo extra em 1994/95); 1992/93 e 1995/96, 1ª fase e depois o grupo do título e o de rebaixamento (1995/96 com o bônus do outono); 1996/97, o grupo A em quatro turnos (o grupo B, 2º nível, fora); 1997/98 a 2026, liga de dois a quatro turnos; 2016 a 2019, fase regular em quatro turnos e o grupo do título com 6 clubes, em turno único.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 35 tabelas, confronto direto em 10, número de vitórias em 0; antes da guerra e em 1990, a ordem publicada).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1922 | 6 | 0 | 0 | 0 | 1 / 0 | LFLS Kaunas | — |
| 1923 | 4 | 0 | 0 | 0 | 1 / 0 | LFLS Kaunas | — |
| 1924 | 10 | 1 | 3 | 0 | 2 / 0 | Kovas Kaunas | — |
| 1925 | 13 | 1 | 2 | 0 | 3 / 0 | Kovas Kaunas | — |
| 1926 | 17 | 3 | 14 | 0 | 3 / 0 | Kovas Kaunas | — |
| 1927 | 16 | 2 | 7 | 0 | 2 / 1 | LFLS Kaunas | — |
| 1928 | 20 | 4 | 19 | 0 | 2 / 1 | KSS Klaipėda | — |
| 1929 | 11 | 1 | 6 | 0 | 2 / 0 | KSS Klaipėda | — |
| 1930 | 19 | 4 | 25 | 0 | 4 / 0 | KSS Klaipėda | — |
| 1931 | 7 | 0 | 0 | 0 | 1 / 0 | KSS Klaipėda | — |
| 1932 | 8 | 1 | 7 | 0 | 0 / 1 | LFLS Kaunas | — |
| 1933 | 7 | 0 | 0 | 0 | 1 / 0 | Kovas Kaunas | — |
| 1934 | 7 | 2 | 10 | 0 | 1 / 0 | MSK Kaunas | — |
| 1935 | 25 | 10 | 46 | 0 | 4 / 0 | Kovas Kaunas | — |
| 1936 | 8 | 0 | 0 | 0 | 1 / 0 | Kovas Kaunas | — |
| 1937 | 9 | 0 | 0 | 0 | 1 / 0 | KSS Klaipėda | — |
| 1937/38 | 10 | 1 | 4 | 0 | 1 / 0 | KSS Klaipėda | — |
| 1938/39 | 8 | 0 | 0 | 0 | 1 / 0 | LGSF Kaunas | — |
| 1990 | 20 | 14 | 33 | 33 | 1 / 0 | Sirijus Klaipėda | — |
| 1991 | 15 | 111 | 269 | 0 | 2 / 0 | Žalgiris | — |
| 1991/92 | 14 | 169 | 384 | 0 | 2 / 0 | Žalgiris | — |
| 1992/93 | 14 | 177 | 427 | 0 | 3 / 3 | Ekranas | — |
| 1993/94 | 12 | 132 | 366 | 0 | 1 / 1 | ROMAR Mažeikiai | — |
| 1994/95 | 12 | 133 | 374 | 2 | 1 / 1 | Inkaras Kaunas | — |
| 1995/96 | 16 | 207 | 603 | 0 | 4 / 0 | Inkaras Kaunas | — |
| 1996/97 | 8 | 112 | 282 | 0 | 1 / 1 | Kareda Kaunas | — |
| 1997/98 | 16 | 240 | 719 | 0 | 2 / 0 | Kareda Kaunas | — |
| 1998/99 | 14 | 150 | 430 | 0 | 2 / 0 | Žalgiris | — |
| 1999 | 10 | 90 | 225 | 0 | 2 / 0 | FBK Kaunas | — |
| 2000 | 10 | 180 | 545 | 0 | 2 / 0 | FBK Kaunas | — |
| 2001 | 10 | 180 | 487 | 0 | 1 / 1 | FBK Kaunas | — |
| 2002 | 9 | 144 | 385 | 0 | 2 / 0 | FBK Kaunas | — |
| 2003 | 8 | 112 | 297 | 0 | 2 / 0 | FBK Kaunas | — |
| 2004 | 8 | 112 | 289 | 287 | 2 / 0 | FBK Kaunas | — |
| 2005 | 10 | 180 | 506 | 0 | 2 / 0 | Ekranas | — |
| 2006 | 10 | 180 | 491 | 491 | 2 / 0 | FBK Kaunas | — |
| 2007 | 10 | 180 | 558 | 169 | 2 / 0 | FBK Kaunas | — |
| 2008 | 8 | 112 | 266 | 0 | 2 / 0 | Ekranas | — |
| 2009 | 8 | 112 | 302 | 0 | 2 / 0 | Ekranas | — |
| 2010 | 11 | 151 | 370 | 0 | 2 / 0 | Ekranas | Atletas Kaunas -6 pontos |
| 2011 | 12 | 198 | 560 | 0 | 2 / 0 | Ekranas | FBK Kaunas -6 pontos |
| 2012 | 10 | 180 | 554 | 0 | 2 / 0 | Ekranas | — |
| 2013 | 9 | 144 | 443 | 0 | 2 / 0 | Žalgiris | — |
| 2014 | 10 | 180 | 559 | 0 | 2 / 0 | Žalgiris | — |
| 2015 | 10 | 180 | 573 | 0 | 2 / 0 | Žalgiris | — |
| 2016 | 8 | 127 | 351 | 0 | 4 / 0 | Žalgiris | — |
| 2017 | 8 | 127 | 339 | 0 | 4 / 0 | Sūduva | — |
| 2018 | 8 | 127 | 331 | 0 | 4 / 0 | Sūduva | — |
| 2019 | 8 | 127 | 405 | 0 | 4 / 0 | Sūduva | — |
| 2020 | 6 | 60 | 156 | 0 | 2 / 0 | Žalgiris | — |
| 2021 | 10 | 180 | 493 | 0 | 2 / 0 | Žalgiris | Dainava -3 pontos |
| 2022 | 10 | 180 | 471 | 471 | 2 / 0 | Žalgiris | — |
| 2023 | 10 | 180 | 431 | 0 | 2 / 0 | Panevėžys | — |
| 2024 | 10 | 180 | 423 | 0 | 2 / 0 | Žalgiris | — |
| 2025 | 10 | 180 | 479 | 0 | 2 / 0 | Kauno Žalgiris | — |
| 2026 | 10 | 161 | 381 | 381 | 2 / 0 | Kauno Žalgiris | — |

## Conferência e ocorrências, temporada a temporada

### 1922

- LFLS Kaunas II: o LFLS Kaunas II, o time B do LFLS, tem o link do LFLS Kaunas na Wikipédia, mas jogou a mesma liga que ele (o artigo do clube: "LFLS second team ... won third place in 1922"): clube à parte
- LFLS Kaunas: o LFLS Kaunas I é o LFLS Kaunas (o time principal)

### 1923

- sem ocorrências

### 1924

- Kovas Kaunas 2-1 Sportverein Klaipėda: final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)

### 1925

- Kovas Kaunas 2-0 LFLS Šiauliai: final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)

### 1926

- tabela da RSSSF (Klaipėda (interior)) sem a da Wikipédia (não conferida)
- KSS Klaipėda 6-1 Sportverein Pagėgiai: final do grupo de Klaipėda (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Kovas Kaunas 2-0 LFLS Šiauliai: final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Kovas Kaunas 3-2 KSS Klaipėda: final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- duas finais: o Kovas venceu o LFLS Šiauliai (2:0) e o KSS Klaipėda (3:2) (RSSSF e Wikipédia, sem datas); o vice é o KSS, o adversário da última

### 1927

- na zona do interior de Klaipėda, a RSSSF dá em 3º o Natkiškių Sportverein e a Wikipédia (que a cita) o SV Juknaičiai, com os mesmos pontos: fica a RSSSF (as tabelas antigas vêm dela)
- Spielvereinigung Klaipėda II: o time B do Spielvereinigung, com o mesmo link vermelho, jogou o mesmo grupo: clube à parte
- tabela (Klaipėda (interior)) da Wikipédia x RSSSF: 3º da Wikipédia (SV Juknaičiai) fora da RSSSF
- tabela da RSSSF (Šiauliai) sem a da Wikipédia (não conferida)
- Sportverein Pagėgiai 2-1 Spielvereinigung Klaipėda: final do grupo de Klaipėda (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- LFLS Kaunas 3-1 Sportverein Pagėgiai: final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- o grupo de Šiauliai só tem a ordem (LFLS Šiauliai e Makabi Šiauliai), sem números nem jogos (RSSSF)

### 1928

- tabela da RSSSF (Klaipėda (interior)): Sportverein Stoniškiai-2 com 3 pontos para 1-0-3 (fica o que a RSSSF dá)
- tabela (Klaipėda (interior)) da Wikipédia x RSSSF: Sportverein Pagėgiai: 18 pontos na Wikipédia, 8 na RSSSF; Sportverein Stoniškiai: 16 pontos na Wikipédia, 6 na RSSSF; Sportverein Stoniškiai-2: 2 pontos na Wikipédia, 3 na RSSSF
- LDS Šiauliai 6-0 Kraft Šiauliai: jogo do grupo de Šiauliai (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- ŠSK Šiauliai 3-0 Makabi Šiauliai: jogo do grupo de Šiauliai; W.O.: vitória dada ao ŠSK Šiauliai ("+:-" na RSSSF; o 3-0 é o placar do pacote para o W.O.) (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- LDS Šiauliai 5-1 ŠSK Šiauliai: jogo do grupo de Šiauliai (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- KSS Klaipėda 3-1 LFLS Kaunas: final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- a final regional de Klaipėda (o KSS venceu o Pagėgiai, pela Wikipédia) não tem o placar em nenhuma fonte: fica fora; o campeão de Šiauliai não foi a Klaipėda (Wikipédia: "Šiauliai Champion didn't arrive to Klaipėda"), e a final foi só KSS x LFLS Kaunas

### 1929

- KSS Klaipėda 4-2 LFLS Kaunas: final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)

### 1930

- LFLS Kaunas 9-1 Sveikata Kybartai: semifinal (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- KSS Klaipėda 9-0 Makabi Šiauliai: semifinal (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- KSS Klaipėda 1-1 LFLS Kaunas: final; 1º jogo (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- KSS Klaipėda 3-1 LFLS Kaunas: final; 2º jogo (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- a final em dois jogos (1:1 e 3:1, RSSSF e Wikipédia, sem datas nem mando)

### 1931

- Freya Klaipėda não está na temporada seguinte, mas não caiu: 3º de 7, fora da zona (o 7º, o Tauras, jogou a barragem e caiu: RSSSF, litohist.html, "Promotion: Makabi Kaunas - Tauras Kaunas +:-"): jogou a liga de 1932 como Freya VfR Klaipėda (RSSSF, litohist.html, tabela de 1932), que tem cadastro próprio

### 1932

- a Wikipédia, que cita a RSSSF, dá ao Sveikata Kybartai 12-3 gols; a RSSSF dá 12-9, e os totais da tabela da RSSSF fecham (113 marcados e 113 sofridos): ficam os números da RSSSF
- tabela (liga) da Wikipédia x RSSSF: Sveikata Kybartai: Wikipédia [7, 4, 0, 3, 12, 3, 8], RSSSF [7, 4, 0, 3, 12, 9, 8]
- LFLS Kaunas 6-1 KSS Klaipėda: jogo extra pelo título, com os dois empatados em pontos no 1º lugar (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)

### 1933

- sem ocorrências

### 1934

- MSK Kaunas 2-2 LFLS Kaunas: jogo extra pelo título, com os dois empatados em pontos no 1º lugar; 1º jogo (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- MSK Kaunas 5-1 LFLS Kaunas: jogo extra pelo título, com os dois empatados em pontos no 1º lugar; 2º jogo (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- o desempate pelo título em dois jogos (2:2 e 5:1, RSSSF e Wikipédia), com o MSK e o LFLS empatados em pontos

### 1935

- Orija Kalvarija 2-1 Sveikata Kybartai: jogo do grupo de Sūduva (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Šaulys Ukmergė 4-0 Sparta Ukmergė: jogo do grupo de Ukmergė (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Džiugas Telšiai 3-1 Šaulys Seda: jogo do grupo de Žemaitija (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Kovas Kaunas 3-0 MSK Kaunas: final do grupo de Kaunas; W.O.: vitória dada ao Kovas Kaunas ("+:-" na RSSSF; o 3-0 é o placar do pacote para o W.O.; em campo, 2:1) (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Sakalas Šiauliai 3-1 Džiugas Telšiai: oitavas de final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Šaulys Ukmergė 5-0 Orija Kalvarija: quartas de final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Sakalas Šiauliai 3-0 Šaulys Panevėžys: quartas de final; W.O.: vitória dada ao Sakalas Šiauliai ("+:-" na RSSSF; o 3-0 é o placar do pacote para o W.O.) (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Kovas Kaunas 6-2 Šaulys Ukmergė: semifinal (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- KSS Klaipėda 7-0 Sakalas Šiauliai: semifinal (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- Kovas Kaunas 3-2 KSS Klaipėda: final (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)
- o grupo de Kaunas acabou com o Kovas e o MSK empatados em pontos, e o Kovas ganhou a final do grupo (2:1 em campo e a vitória dada a ele, "(2:1) +:-" na RSSSF); a vitória do Sakalas sobre o Šaulys Panevėžys nas quartas foi por W.O. ("+:-")

### 1936

- sem ocorrências

### 1937

- sem ocorrências

### 1937/38

- KSS Klaipėda 3-1 LGSF Kaunas: jogo extra pelo título, com os dois empatados em pontos no 1º lugar (RSSSF, litohist.html; sem data, sem o local e sem o mando: a ordem é a da RSSSF)

### 1938/39

- Švyturys Klaipėda não está na temporada seguinte, mas não caiu: saiu no meio da temporada, com a anexação de Klaipėda pela Alemanha em março de 1939 (RSSSF, litohist.html: "Germany Invasion in Klaipeda"; 7 jogos): não caiu em campo
- o Švyturys Klaipėda jogou só 7 jogos: a Alemanha anexou Klaipėda em março de 1939 (RSSSF: "Germany Invasion in Klaipeda"); o KSS mudou-se para Telšiai (KSS Klaipėda/Telšiai)

### 1990

- 1ª fase: a tabela da Aukščiausioji lyga (Wikipédia en, conferida com a RSSSF: jogos, gols e pontos), sem os jogos (nenhuma fonte achada tem a matriz); a Liga Báltica, com os outros 4 clubes do mata-mata, fica só citada (17 clubes, lituanos, letões, estonianos e um russo; RSSSF lito90.html)
- a RSSSF diz que o mata-mata foi jogado em 1991 ("Playoff (took place in 1991)"); as fichas da Wikipédia em lituano dão as datas de 15/10 a 04/11/1990 (com a fonte: o jornal "Sportas"): ficam as da Wikipédia lt
- Sirijietis Klaipėda não está na temporada seguinte, mas não caiu: 3º da Aukščiausioji lyga, classificado para a liga de 1991 (Wikipédia en: "Qualification to ... the 1991 LFF Lyga"), que ele não jogou; as fontes não dizem por quê: não caiu em campo
- rebaixados: os 9 clubes da Aukščiausioji lyga que não estão na liga de 1991 (que juntou os melhores clubes lituanos das duas ligas de 1990; a Wikipédia en marca os 6 primeiros como classificados)

### 1991

- mata-mata pelo título (RSSSF, lito91.html, com as datas): semifinal Ekranas 1-0 Žalgiris; semifinal Neris Vilnius 2-1 FBK Kaunas; semifinal Žalgiris 4-1 Ekranas; semifinal FBK Kaunas 1-2 Neris Vilnius; disputa do 3º lugar FBK Kaunas 3-1 Ekranas; final Žalgiris 3-1 Neris Vilnius
- Atlantas x Kareda Kaunas (rodada 10): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- D-228: 97 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 105 de 105 jogos da matriz com a rodada (8 com a data)
- Vilija Kaunas não está na temporada seguinte, mas não caiu: fundiu-se com o Banga Kaunas (o FBK Kaunas) no verão de 1991 (Wikipédia, artigo do FBK Kaunas: "Banga Kaunas was merged with FK Vilija Kaunas in the summer of 1991")
- rebaixados (Sūduva) diferentes da marca da Wikipédia (Sūduva, Vilija Kaunas)

### 1991/92

- D-228: 100 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 169 de 169 jogos da matriz com a rodada (69 com a data)
- Mažeikiai não está na temporada seguinte, mas não caiu: jogou 1992/93 com o nome de ROMAR Mažeikiai (RSSSF, lito92.html: "Atmosfera -> Yovaras -> FK -> Romar Mazeikiai"); o ROMAR tem artigo próprio na Wikipédia e fica separado (identidade 1), mas não houve queda
- artilheiro por dois clubes na temporada (Granitas,Sakalas): fica o primeiro

### 1992/93

- no grupo de rebaixamento, a matriz da Wikipédia dá Neris 1-1 Kareda; as duas tabelas (a da Wikipédia e a da RSSSF, que concordam) fecham com uma vitória de 2-1 do Neris; sem 3ª fonte jogo a jogo (a RSSSF de 1992/93 só tem as tabelas), ficam os jogos da matriz, e os pontos da classificação são os oficiais (o ajuste fica em ajuste_pontos)
- a RSSSF dá ao FBK Kaunas (Banga) no grupo do título 12-5-10; a Wikipédia dá 11-5-11, que fecha com os jogos da matriz: ficam a matriz e a tabela da Wikipédia
- tabela da RSSSF x jogos — FBK Kaunas tabela [27, 12, 5, 10, 36, 29, 29] jogos [27, 11, 5, 11, 36, 29, 27] (a tabela da Wikipédia fecha com os jogos)
- tabela da Wikipédia x jogos — Kareda Kaunas tabela [23, 9, 3, 11, 23, 30, 21] jogos [23, 9, 4, 10, 23, 29, 22]
- tabela da Wikipédia x jogos — Neris Vilnius tabela [23, 7, 5, 11, 27, 31, 19] jogos [23, 6, 6, 11, 26, 31, 18]
- tabela da RSSSF x jogos — Kareda Kaunas tabela [23, 9, 3, 11, 23, 30, 21] jogos [23, 9, 4, 10, 23, 29, 22]
- tabela da RSSSF x jogos — Neris Vilnius tabela [23, 7, 5, 11, 27, 31, 19] jogos [23, 6, 6, 11, 26, 31, 18]

### 1993/94

- tabela da RSSSF x jogos — Atlantas tabela [22, 7, 8, 7, 31, 27, 22] jogos [22, 6, 9, 7, 31, 27, 21] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Inkaras Kaunas tabela [22, 4, 8, 10, 22, 34, 15] jogos [22, 4, 8, 10, 22, 34, 16] (a tabela da Wikipédia fecha com os jogos)

### 1994/95

- o Inkaras-Grifas e o Žalgiris acabaram empatados em 36 pontos, e o título saiu do jogo extra (2-0 para o Inkaras); a ordem oficial põe o Inkaras em 1º, à frente pelo jogo extra, não pelo saldo
- Inkaras Kaunas 2-0 Žalgiris: jogo extra pelo título (jogo extra pelo título, com o Inkaras-Grifas e o Žalgiris empatados em 36 pontos no 1º lugar, em Panevėžys (campo neutro; RSSSF, lito95.html: "Playoff for the Championship: Panevezys, June 19 / Inkaras Kaunas 2-0 Zhalgiris Vilnius / Maciulevicius 31', 55'"; a Wikipédia dá o mesmo placar e a mesma data, com o Žalgiris como o 1º time da ficha))
- tabela da RSSSF x jogos — ROMAR Mažeikiai tabela [22, 15, 4, 3, 49, 12, 34] jogos [22, 15, 4, 3, 51, 14, 34] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Inkaras Kaunas', 'Žalgiris'])
- rebaixados (Interas Visaginas) diferentes da marca da Wikipédia (Interas Visaginas, ROMAR Mažeikiai)
- artilheiro por dois clubes na temporada (Zalgiris,Inkaras): fica o primeiro

### 1995/96

- a reorganização de 1996/97 juntou na 1ª divisão os 8 clubes do grupo A (os do grupo do título de 1995/96, com o Žalgiris-2 depois da barragem com o Banga) e mandou os do grupo B, que a RSSSF trata como o 2º nível, para o "I Lyga Group B" (decisão do Guilherme, 23/12/2026): os clubes do grupo de rebaixamento de 1995/96 ficam como rebaixados (a Wikipédia só marca o Alsa e o JR Klaipėda/Sirijus, que caíram para a 3ª)
- placar diferente na RSSSF — Žalgiris-2 Vilnius x FBK Kaunas (rodada 22): matriz 1-2, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — FBK Kaunas x Žalgiris-2 Vilnius (rodada 29): matriz 2-0, RSSSF 2-1 (fica a matriz, que fecha melhor com as tabelas)
- D-228: 12 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 161 de 203 jogos da matriz com a rodada (44 com a data); 5 jogos da RSSSF sem par na matriz (ex.: Klaipeda 1-3 ROMAR, rodada 1)
- 4 jogos do ROMAR Mažeikiai anulados (n/p, sem placar; o de campo na observação; a matriz da Wikipédia não os tem, a RSSSF sim): o ROMAR, campeão de 1993/94, recusou-se a seguir no campeonato depois de 4 rodadas, por falta de jogadores e com problemas financeiros, e a federação o tirou da liga, com os jogos anulados (RSSSF, lito96.html: "ROMAR refused to take part ... The Lithuanian FA threw ROMAR out of the league and replaced them by LJR Alsa Vilnius"; os anulados entre parênteses); fica fora da tabela, como na Wikipédia
- Žalgiris-2 Vilnius não está na temporada seguinte, mas não caiu: ganhou a barragem pela vaga no grupo A de 1996/97 (RSSSF, lito96.html: "To Group A: Zalgiris 2 Vilnius - Banga Gargzdai 1-1 2-1") e o jogou como Žalgiris-Volmeta (a RSSSF de 1996/97 chama o clube de "Zalgiris 2 Vilnius" nas primeiras rodadas); na Wikipédia, os dois nomes são links vermelhos diferentes (identidade 1)
- rebaixados (Alsa Vilnius, Banga Gargždai, FK Ukmergė, Lokomotyvas Vilnius, Mastis Telšiai, Sirijus Klaipėda, Tauras Tauragė) diferentes da marca da Wikipédia (Alsa Vilnius, Sirijus Klaipėda)

### 1996/97

- matriz da Wikipédia com outros clubes, fora do pacote: ['Banga Gargždai', 'FK Ukmergė', 'Interas Visaginas', 'Lokomotyvas Vilnius', 'Mastis Telšiai', 'Ranga-Politechnika Kaunas', 'Tauras Tauragė']
- matriz da Wikipédia com outros clubes, fora do pacote: ['Banga Gargždai', 'Interas Visaginas', 'Lokomotyvas Vilnius', 'Mastis Telšiai', 'Ranga-Politechnika Kaunas', 'Tauras Tauragė']
- placar diferente na RSSSF — FBK Kaunas x Inkaras Kaunas (rodada 20): matriz 0-1, RSSSF 1-0 (fica a matriz, que fecha melhor com as tabelas)
- Inkaras Kaunas x Kareda Kaunas (rodada 19): fica 2-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- Inkaras Kaunas x Žalgiris (rodada 28): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- D-228: 24 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (79 com a data)
- tabela da RSSSF x jogos — Panerys Vilnius tabela [28, 6, 8, 14, 20, 40, 25] jogos [28, 6, 8, 14, 20, 40, 26] (a tabela da Wikipédia fecha com os jogos)
- Žalgiris-Volmeta Vilnius não está na temporada seguinte, mas não caiu: jogou 1997/98 com o nome de Geležinis Vilkas (RSSSF, lito97.html: "Zalgiris-Volmeta Vilnius renamed Gelezinis Vilkas Vilnius"), que a Wikipédia liga ao artigo FK Geležinis Vilkas (identidade 1): não caiu

### 1997/98

- RSSSF rodada a rodada: 239 de 240 jogos da matriz com a rodada (232 com a data)
- Ranga-Politechnika Kaunas não está na temporada seguinte, mas não caiu: 8º; abandonou a 1ª divisão antes de 1998/99 (RSSSF, lito99.html: "Before season: ... Ranga-Politechnika Kaunas retired"); a saída não é queda em campo (D-18)
- Geležinis Vilkas não está na temporada seguinte, mas não caiu: jogou 1998/99 e passou a se chamar Žalgiris-2 na pausa de inverno (RSSSF, lito99.html: "Gelezinis Vilkas Vilnius -> Zalgiris-2 Vilnius"); a Wikipédia de 1998/99 só tem o Žalgiris-2 (identidade 1): não caiu
- rebaixados (Interas Visaginas, Tauras Tauragė, Vienybė Ukmergė) diferentes da marca da Wikipédia (Interas Visaginas, Panerys Vilnius, Ranga-Politechnika Kaunas, Tauras Tauragė, Vienybė Ukmergė)

### 1998/99

- RSSSF rodada a rodada: 144 de 144 jogos da matriz com a rodada (138 com a data); 6 jogos da RSSSF sem par na matriz (ex.: Lokomotyvas 1-1 Panerys, rodada 1)
- 6 jogos do Panerys Vilnius anulados (n/p, sem placar; o de campo na observação; a matriz da Wikipédia não os tem, a RSSSF sim): o Panerys desistiu depois de 6 rodadas, e todos os jogos dele foram anulados (RSSSF, lito99.html: "After 6 rounds, Panerys Vilnius withdrew; all its matches were annulled"); fica fora da tabela, como na Wikipédia
- Žalgiris-2 Vilnius não está na temporada seguinte, mas não caiu: rebaixado porque os times-satélite (farm clubs) não podiam mais jogar a 1ª divisão (RSSSF, lito99.html: "Zalgiris-2 Vilnius and Kauno Jegeriai Kaunas are relegated because next season farm clubs are not allowed to play in the 1st division"); a regra não é queda em campo (D-18)
- Kauno Jėgeriai não está na temporada seguinte, mas não caiu: rebaixado porque os times-satélite (farm clubs) não podiam mais jogar a 1ª divisão (RSSSF, lito99.html: "Zalgiris-2 Vilnius and Kauno Jegeriai Kaunas are relegated because next season farm clubs are not allowed to play in the 1st division"); a regra não é queda em campo (D-18)
- Lokomotyvas Vilnius não está na temporada seguinte, mas não caiu: ganhou a barragem com o Lietava Jonava (RSSSF, lito99.html: 3-0 e 5-1) e jogou 1999 com o nome de Ardena Vilnius (lito99b.html: "After 3rd Round Lokomotyvas Vilnius change name to Ardena Vilnius"), que a Wikipédia liga ao KS Polonia Wilno (identidade 1); a nota da Wikipédia ("later were withdrew from the league and dissolved") contradiz a RSSSF: não caiu em campo
- Mastis Telšiai não está na temporada seguinte, mas não caiu: desistiu depois de 13 rodadas, e só os jogos do 1º turno contam (RSSSF, lito99.html: "After 13 rounds, Mastis Telsiai withdrew; its first round matches count"); a desistência não é queda em campo (D-18)
- rebaixados (—) diferentes da marca da Wikipédia (Kauno Jėgeriai, Lokomotyvas Vilnius, Mastis Telšiai, Žalgiris-2 Vilnius)

### 1999

- placar diferente na RSSSF — Banga Gargždai x Polonia Wilno (rodada 13): matriz 3-0, RSSSF 0-0 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (89 com a data)
- rebaixados (—) diferentes da marca da Wikipédia (Dainava Alytus)

### 2000

- a Wikipédia marca o Kareda e o Polonija como rebaixados: os dois foram excluídos por serem times-satélite do FBK Kaunas e do Žalgiris (RSSSF, lito01.html), o que não é queda em campo (D-18); o "Sakalas Šiauliai" de 2001 a 2003 fica com chave própria, separado do FK Kareda (PE-29, decisão do Guilherme, 24/12/2026): o link redireciona para o FC Šiauliai, a nota do topo desse artigo o manda para o FK Kareda e a RSSSF diz que é o Klevas Šiauliai renomeado ("Klevas (renamed Sakalas) Siauliai")
- RSSSF rodada a rodada: 179 de 180 jogos da matriz com a rodada (179 com a data)
- Kareda Kaunas não está na temporada seguinte, mas não caiu: foi excluído por ser time-satélite do FBK Kaunas (RSSSF, lito01.html: "Kareda Kaunas and Polonija Vilnius were not anymore eligible to play as being farm clubs of FBK Kaunas and Zalgiris Vilnius"); a exclusão não é queda em campo (D-18)
- Polonia Wilno não está na temporada seguinte, mas não caiu: ganhou a barragem para ficar na 1ª divisão (RSSSF, lito00.html: "Inkaras and Polonija remain at 1st level"), mas foi excluído por ser time-satélite do Žalgiris (lito01.html: "Kareda Kaunas and Polonija Vilnius were not anymore eligible to play as being farm clubs of FBK Kaunas and Zalgiris Vilnius"); não caiu em campo (D-18)
- rebaixados (Banga Gargždai) diferentes da marca da Wikipédia (Banga Gargždai, Kareda Kaunas, Polonia Wilno)

### 2001

- RSSSF rodada a rodada: 179 de 180 jogos da matriz com a rodada (179 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Sakalas 1-1 Nevezis, rodada 19)
- tabela da RSSSF x jogos — Ekranas tabela [36, 15, 10, 10, 58, 38, 55] jogos [36, 15, 10, 11, 58, 38, 55] (a tabela da Wikipédia fecha com os jogos)

### 2002

- RSSSF rodada a rodada: 144 de 144 jogos da matriz com a rodada (144 com a data)
- Inkaras Kaunas não está na temporada seguinte, mas não caiu: 5º; desistiu antes de 2003 (RSSSF, lito03.html: "Inkaras Kaunas apparently withdrew"); a saída não é queda em campo (D-18)
- rebaixados (Geležinis Vilkas, Nevėžis) diferentes da marca da Wikipédia (Geležinis Vilkas, Inkaras Kaunas, Nevėžis)

### 2003

- FBK Kaunas x Ekranas (rodada 13): fica 2-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- RSSSF rodada a rodada: 111 de 112 jogos da matriz com a rodada (111 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Atlantas 0-0 Sakalas, rodada 9)
- artilheiro por dois clubes na temporada (FBK Kaunas,Atlantas): fica o primeiro

### 2004

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- autores dos gols pela RSSSF (rodadas da página da temporada): 104 jogos, 287 gols
- autores da RSSSF fora: Šilutė 1-1 Atlantas (rodada 28): os autores da RSSSF não fecham com o placar ("[Marius Kižys 65]"); sem autores

### 2005

- 180 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora; a data do ogol, que pode estar um dia antes, vai pela RSSSF quando ela confirma (abaixo)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Sūduva x Vėtra: ogol 2-0, 2-2; Wikipédia 1-1, 2-0
- placar diferente na matriz da Wikipédia — Vėtra x Sūduva: ogol 1-0, 1-1; Wikipédia 1-0, 2-2
- RSSSF — Atlantas x FBK Kaunas: ogol 0-2, 0-5, RSSSF 1-3
- RSSSF — Vėtra x Nevėžis: ogol 1-0, 6-0, RSSSF 2-1
- RSSSF — FBK Kaunas x Atlantas: ogol 2-1, 3-1, RSSSF 2-0
- RSSSF — Sūduva x Vėtra: ogol 2-2, 2-0, RSSSF 1-1
- data dos 180 jogos do ogol com a hora desconhecida, pela RSSSF: 171 ficam com o dia seguinte, o da RSSSF (ex.: Žalgiris x Šilutė (ogol 2005-04-11, RSSSF 2005-04-12); FBK Kaunas x FC Šiauliai (ogol 2005-04-11, RSSSF 2005-04-12); Ekranas x FC Vilnius (ogol 2005-04-11, RSSSF 2005-04-12)); 5 com a mesma data nas duas; 4 sem o jogo com a data exata na RSSSF (fica a do ogol, que pode estar 1 dia antes)

### 2006

- a Wikipédia marca o Šilutė como rebaixado (perdeu a barragem com o Interas nos pênaltis), mas ele ficou na 1ª divisão porque o Alytis Alytus, que tinha subido, desistiu (RSSSF, lito06.html: "Šilutė remained at the top level")
- 180 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora; a data do ogol, que pode estar um dia antes, vai pela RSSSF quando ela confirma (abaixo)
- rebaixados (Nevėžis) diferentes da marca da Wikipédia (Nevėžis, Šilutė)
- autores dos gols pela RSSSF (rodadas da página da temporada): 163 jogos, 491 gols
- data dos 180 jogos do ogol com a hora desconhecida, pela RSSSF: 180 ficam com o dia seguinte, o da RSSSF (ex.: Žalgiris x FBK Kaunas (ogol 2006-04-14, RSSSF 2006-04-15); Ekranas x FC Šiauliai (ogol 2006-04-14, RSSSF 2006-04-15); Vėtra x Šilutė (ogol 2006-04-14, RSSSF 2006-04-15)); 0 com a mesma data nas duas

### 2007

- rodada do ogol errada (vai de 1 a 12): fica a da RSSSF em 179 de 179 jogos (o mesmo par e o mesmo placar)
- 76 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora; a data do ogol, que pode estar um dia antes, vai pela RSSSF quando ela confirma (abaixo)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- Vėtra x Interas Visaginas: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, com a data e a rodada da RSSSF (2007-11-04)
- 1 jogos que entraram pela matriz da Wikipédia (ou anulados) com a data e a rodada da RSSSF (o mesmo par e o mesmo placar)
- placar diferente na matriz da Wikipédia — FBK Kaunas x Interas Visaginas: ogol 3-0, 6-1, 8-0; Wikipédia 8-0, 3-0
- placar diferente na matriz da Wikipédia — Interas Visaginas x FBK Kaunas: ogol 2-3; Wikipédia 2-3, 1-6
- FC Vilnius não está na temporada seguinte, mas não caiu: 7º; excluído ou desistente pouco antes de 2008 (RSSSF, lito08.html: "FK Vilnius excluded or withdrawn shortly before start season"); a saída não é queda em campo (D-18)
- rebaixados (Interas Visaginas) diferentes da marca da Wikipédia (FC Vilnius, Interas Visaginas)
- autores dos gols pela RSSSF (rodadas da página da temporada): 55 jogos, 169 gols
- data dos 76 jogos do ogol com a hora desconhecida, pela RSSSF: 36 ficam com o dia seguinte, o da RSSSF (ex.: Žalgiris x Sūduva (ogol 2007-04-09, RSSSF 2007-04-10); Interas Visaginas x Sūduva (ogol 2007-04-24, RSSSF 2007-04-25); FC Šiauliai x Atlantas (ogol 2007-04-24, RSSSF 2007-04-25)); 0 com a mesma data nas duas; 4 com outra diferença (fica a do ogol); 36 sem o jogo com a data exata na RSSSF (fica a do ogol, que pode estar 1 dia antes)

### 2008

- Ekranas x FBK Kaunas: placar corrigido para 2-0 (o ogol tem o Ekranas 2-1 FBK Kaunas duas vezes (10/09/2008, 17ª rodada, e 05/11/2008, 26ª) e não tem o FBK Kaunas 2-0 Ekranas; a RSSSF (lito08.html) dá a 17ª rodada em 05/11 (Ekranas 2-1 Kaunas) e a 26ª em 02/11 (Kaunas 2-0 Ekranas), como a matriz da Wikipédia, e as tabelas fecham assim: o jogo de 10/09 é o FBK 2-0 Ekranas de 02/11)
- FBK Kaunas não está na temporada seguinte, mas não caiu: 2º; saiu da liga em 20/03/2009 e foi rebaixado à 3ª divisão por "conduta antiética" (RSSSF, lito09.html: "FBK Kaunas and Atlantas (Klaipėda) withdrew from the league on Mar 20, 2009"); a saída não é queda em campo (D-18)
- Žalgiris não está na temporada seguinte, mas não caiu: 5º; teve a licença negada e foi rebaixado à 2ª divisão em 06/03/2009 (RSSSF, lito09.html: "Žalgiris (Vilnius) were denied a license and demoted to the second level on Mar 6, 2009"); a saída não é queda em campo (D-18)
- Atlantas não está na temporada seguinte, mas não caiu: 6º; saiu da liga em 20/03/2009 e foi rebaixado à 3ª divisão por "conduta antiética" (RSSSF, lito09.html: "FBK Kaunas and Atlantas (Klaipėda) withdrew from the league on Mar 20, 2009"); a saída não é queda em campo (D-18)

### 2009

- Ekranas x Banga Gargždai (2009-08-09): fica Banga Gargždai 0-3 Ekranas (mando da matriz da Wikipédia); o ogol dá Ekranas 3-0 Banga Gargždai
- Banga Gargždai x Ekranas (2009-09-27): fica Ekranas 5-1 Banga Gargždai (mando da matriz da Wikipédia); o ogol dá Banga Gargždai 1-5 Ekranas
- Kruoja Pakruojis x Banga Gargždai (2009-08-23): fica Banga Gargždai 4-2 Kruoja Pakruojis (mando da matriz da Wikipédia); o ogol dá Kruoja Pakruojis 2-4 Banga Gargždai
- Banga Gargždai x Kruoja Pakruojis (2009-10-18): fica Kruoja Pakruojis 1-2 Banga Gargždai (mando da matriz da Wikipédia); o ogol dá Banga Gargždai 2-1 Kruoja Pakruojis
- Tauras Tauragė x Banga Gargždai (2009-08-29): fica Banga Gargždai 0-2 Tauras Tauragė (mando da matriz da Wikipédia); o ogol dá Tauras Tauragė 2-0 Banga Gargždai
- Kruoja Pakruojis x Vėtra (2009-10-25): fica 2-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-4, que fecha pior com as tabelas

### 2010

- Sūduva x FC Klaipėda: data corrigida para 2010-08-18 (o ogol dá ao Sūduva 4-0 FC Klaipėda da 22ª rodada a data do 7-0 da 23ª (22/08/2010, os dois clubes no mesmo dia); a RSSSF (lito2010.html) dá 18/08)
- Vėtra: o Vėtra desistiu depois da 17ª rodada (16 jogos) e teve todos os resultados anulados (RSSSF, lito2010.html: "withdrew after round 17; all results annulled"; a Wikipédia tira o clube da tabela e deixa os jogos na matriz); o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 16 jogos que entraram pela matriz da Wikipédia (ou anulados) com a data e a rodada da RSSSF (o mesmo par e o mesmo placar)
- 16 jogos do Vėtra anulados (n/p, sem placar; o de campo na observação; o ogol não os tem): o Vėtra desistiu depois da 17ª rodada (16 jogos) e teve todos os resultados anulados (RSSSF, lito2010.html: "withdrew after round 17; all results annulled"; a Wikipédia tira o clube da tabela e deixa os jogos na matriz)

### 2011

- Atlantas x Banga Gargždai (2011-06-10): fica Banga Gargždai 3-0 Atlantas (mando da matriz da Wikipédia); o ogol dá Atlantas 0-3 Banga Gargždai
- Banga Gargždai x Tauras Tauragė (2011-09-14): fica Tauras Tauragė 1-0 Banga Gargždai (mando da matriz da Wikipédia); o ogol dá Banga Gargždai 0-1 Tauras Tauragė
- Kruoja Pakruojis x Žalgiris (2011-04-10): fica Žalgiris 1-0 Kruoja Pakruojis (mando da matriz da Wikipédia); o ogol dá Kruoja Pakruojis 0-1 Žalgiris
- Žalgiris x Kruoja Pakruojis (2011-05-02): fica 2-0 pela matriz da Wikipédia; o ogol dá 3-1, que fecha pior com as tabelas
- Mažeikiai não está na temporada seguinte, mas não caiu: não pediu a licença para 2012 (RSSSF, lito2011.html: "FK Mažeikiai and FC Klaipėda did not apply for a license for the 2012 season"); a saída não é queda em campo (D-18)
- FBK Kaunas não está na temporada seguinte, mas não caiu: só teve a licença para a 2ª divisão, e o clube foi refundado como Kauno FBK, na 4ª (RSSSF, lito2011.html: "FBK Kaunas were only granted a license for the second level"); a saída não é queda em campo (D-18)
- FC Klaipėda não está na temporada seguinte, mas não caiu: não pediu a licença para 2012 (RSSSF, lito2011.html: "FK Mažeikiai and FC Klaipėda did not apply for a license for the 2012 season"); a saída não é queda em campo (D-18)
- rebaixados (—) diferentes da marca da Wikipédia (FBK Kaunas, FC Klaipėda, Mažeikiai)

### 2012

- Kruoja Pakruojis x REO Vilnius (sem data no ogol): DA no ogol; fica 3-0 pela matriz da Wikipédia
- REO Vilnius x Žalgiris (sem data no ogol): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Sūduva x REO Vilnius (sem data no ogol): DA no ogol; fica 3-0 pela matriz da Wikipédia
- REO Vilnius x Dainava Alytus (sem data no ogol): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Ekranas x REO Vilnius (sem data no ogol): DA no ogol; fica 3-0 pela matriz da Wikipédia
- REO Vilnius x Banga Gargždai (sem data no ogol): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Tauras Tauragė x REO Vilnius (sem data no ogol): DA no ogol; fica 3-0 pela matriz da Wikipédia
- REO Vilnius x Atlantas (sem data no ogol): DA no ogol; fica 0-3 pela matriz da Wikipédia
- FC Šiauliai x REO Vilnius (sem data no ogol): DA no ogol; fica 3-0 pela matriz da Wikipédia
- REO Vilnius x Kruoja Pakruojis (sem data no ogol): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Žalgiris x REO Vilnius (sem data no ogol): DA no ogol; fica 3-0 pela matriz da Wikipédia
- REO Vilnius x Sūduva (sem data no ogol): DA no ogol; fica 0-3 pela matriz da Wikipédia
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Banga Gargždai x Kruoja Pakruojis: ogol 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — Ekranas x REO Vilnius: ogol 3-0, 6-1; Wikipédia 3-0, 3-0
- placar diferente na matriz da Wikipédia — Kruoja Pakruojis x Banga Gargždai: ogol 0-1, 1-0, 2-1; Wikipédia 1-0, 2-1
- REO Vilnius não está na temporada seguinte, mas não caiu: desistiu em agosto, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, lito2012.html: "REO Vilnius withdrew in August 2012 and had all remaining matches awarded 0-3 losses against them"); a saída não é queda em campo (D-18)
- rebaixados (—) diferentes da marca da Wikipédia (REO Vilnius)

### 2013

- Atlantas x Sūduva: data corrigida para 2013-05-04 (o ogol troca as datas dos dois Atlantas x Sūduva do 1º turno; a RSSSF (lito2013.html) dá o 2-2 da 10ª rodada em 04/05/2013 e o Sūduva 0-1 Atlantas da 1ª em 09/03)
- FC Šiauliai x Žalgiris: data corrigida para 2013-05-12 (o ogol troca as datas dos dois Šiauliai x Žalgiris do 1º turno; a RSSSF (lito2013.html) dá o 1-1 da 12ª rodada em 12/05/2013 e o Žalgiris 1-0 Šiauliai da 3ª em 16/03)
- Sūduva x Atlantas: data corrigida para 2013-03-09 (o ogol troca as datas dos dois Atlantas x Sūduva do 1º turno; a RSSSF (lito2013.html) dá o Sūduva 0-1 Atlantas da 1ª rodada em 09/03/2013 e o 2-2 da 10ª em 04/05)
- Žalgiris x FC Šiauliai: data corrigida para 2013-03-16 (o ogol troca as datas dos dois Šiauliai x Žalgiris do 1º turno; a RSSSF (lito2013.html) dá o Žalgiris 1-0 Šiauliai da 3ª rodada em 16/03/2013 e o 1-1 da 12ª em 12/05)

### 2014

- Žalgiris x Banga Gargždai (2014-11-29): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Ekranas não está na temporada seguinte, mas não caiu: 6º; rebaixado à força ("Demoted"), sem a licença para 2015 (RSSSF, lito2014.html: "Demoted"); a saída não é queda em campo (D-18)
- rebaixados (Banga Gargždai, Dainava Alytus) diferentes da marca da Wikipédia (Banga Gargždai, Dainava Alytus, Ekranas)

### 2015

- Žalgiris x Kruoja Pakruojis (2015-08-31): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Atlantas x Kruoja Pakruojis (2015-09-12): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kruoja Pakruojis x Stumbras (2015-09-16): fica 0-3 (W.O. ("walkover" na matriz da Wikipédia; RSSSF, lito2015.html: "Kruoja 0-3 Stumbras", 27ª rodada); o ogol dá o jogo com o mando invertido e sem placar ("DA"))
- Sūduva x Kruoja Pakruojis (2015-09-19): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kruoja Pakruojis x Riteriai (2015-09-27): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Utenis Utena x Kruoja Pakruojis (2015-10-03): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kruoja Pakruojis x Klaipėdos Granitas (2015-10-17): DA no ogol; fica 0-3 pela matriz da Wikipédia
- FC Šiauliai x Kruoja Pakruojis (2015-10-24): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kruoja Pakruojis x Kauno Žalgiris (2015-10-30): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Žalgiris x Kruoja Pakruojis (2015-11-09): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Kruoja Pakruojis x Atlantas (2015-11-21): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Klaipėdos Granitas x Stumbras (2015-11-22): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Stumbras x Kruoja Pakruojis (2015-11-28): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- FC Šiauliai x Klaipėdos Granitas (2015-11-28): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — FC Šiauliai x Stumbras: ogol 1-1, 1-2; Wikipédia 1-1, 11-2
- Klaipėdos Granitas não está na temporada seguinte, mas não caiu: desclassificado depois da 34ª rodada, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, lito2015.html: "Klaipėdos Granitas disqualified after round 34"); a saída não é queda em campo (D-18)
- Kruoja Pakruojis não está na temporada seguinte, mas não caiu: desistiu depois da 24ª rodada, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, lito2015.html: "Kruoja (Pakruojis) withdrew after round 24"); a saída não é queda em campo (D-18)

### 2016

- a Wikipédia não marca rebaixado: o Kauno Žalgiris (8º) ficou porque o Šilas, que subiria, desistiu (RSSSF, lito2016.html)
- Atlantas x Riteriai: placar corrigido para 0-1 (o ogol dá Atlantas 0-0 Riteriai na 28ª rodada, em 21/10/2016, a data e o placar do jogo do grupo do título (que ele não tem); a RSSSF (lito2016.html) dá a 28ª em 16/10 (Atlantas 0-1 Trakai) e o 0-0 em 21/10, na 1ª rodada do grupo do título, como a matriz da Wikipédia)
- Atlantas x Riteriai (grupo do título): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, com a data e a rodada da RSSSF (2016-10-21)
- Jonava x Žalgiris (grupo do título): o ogol não tem o jogo; entra 1-4 pela matriz da Wikipédia, com a data e a rodada da RSSSF (2016-10-22)
- Sūduva x Stumbras (grupo do título): o ogol não tem o jogo; entra 6-1 pela matriz da Wikipédia, com a data e a rodada da RSSSF (2016-10-22)
- 3 jogos que entraram pela matriz da Wikipédia (ou anulados) com a data e a rodada da RSSSF (o mesmo par e o mesmo placar)

### 2017

- Utenis Utena não está na temporada seguinte, mas não caiu: desistiu antes de 2018 (RSSSF, lito2017.html: "Kauno Žalgiris were reprieved from relegation after Utenis withdrew for the 2018 season"); a saída não é queda em campo (D-18)

### 2018

- Kauno Žalgiris x Sūduva: placar corrigido para 0-3 (o ogol dá Kauno Žalgiris 1-0 Sūduva (14ª rodada); a RSSSF (lito2018.html) e a matriz da Wikipédia dão 0-3, e as duas tabelas fecham com ele)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Kauno Žalgiris x Žalgiris: ogol 0-0; Wikipédia 0-0, 0-1
- RSSSF — Kauno Žalgiris x Žalgiris: ogol 0-0, RSSSF 0-1

### 2019

- Palanga x Stumbras (2019-08-11): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Stumbras x Žalgiris (2019-08-18): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Stumbras x Kauno Žalgiris (2019-08-24): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Panevėžys x Stumbras (2019-09-01): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Stumbras x Riteriai (2019-09-14): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Atlantas x Stumbras (2019-09-21): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Stumbras x Sūduva (2019-09-25): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Stumbras x Palanga (2019-10-05): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Žalgiris x Stumbras (2019-10-19): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Kauno Žalgiris x Stumbras (2019-10-26): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Kauno Žalgiris x Palanga (2019-06-29): fica 4-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Sūduva x Palanga: ogol 3-0, 5-0; Wikipédia 3-0, 6-0
- Atlantas não está na temporada seguinte, mas não caiu: excluído da liga e rebaixado à II Lyga por manipulação de resultados (Wikipédia, temporada de 2019: "FK Atlantas Klaipėda and FK Palanga have been excluded from the A Lyga due to manipulation of the match results"); a exclusão não é queda em campo (D-18)
- Palanga não está na temporada seguinte, mas não caiu: excluído da liga e rebaixado à II Lyga por manipulação de resultados (Wikipédia, temporada de 2019: "FK Atlantas Klaipėda and FK Palanga have been excluded from the A Lyga due to manipulation of the match results"); a exclusão não é queda em campo (D-18)
- Stumbras não está na temporada seguinte, mas não caiu: teve a licença cassada em 28/06/2019, com os jogos que faltavam dados por W.O. de 0-3 (RSSSF, lito2019.html: "on Jun 28, Stumbras' license to play in the A Lyga was cancelled"); a saída não é queda em campo (D-18)

### 2020

- sem ocorrências

### 2021

- sem ocorrências

### 2022

- autores dos gols pela RSSSF (rodadas da página da temporada): 165 jogos, 471 gols

### 2023

- FA Šiauliai x Džiugas Telšiai (2023-08-11): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas

### 2024

- Dainava x Sūduva (2024-09-20): DA no ogol; fica 0-3 pela matriz da Wikipédia

### 2025

- Kauno Žalgiris x Sūduva (2025-08-10): fica 1-1 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas

### 2026

- 17 jogos do Riteriai anulados (n/p, sem placar; o de campo na observação): a federação cassou a licença do Riteriai depois da 17ª rodada e o expulsou; como ele jogou menos da metade dos jogos, os resultados saíram da tabela (RSSSF, lito2026.html: "After Round 17, the LFF revoked the Riteriai's Toplyga license and expelled them from the league. Because they played less than half their games, their results were removed from the table"; Wikipédia: "DR")
- 19 jogos "ANU" no ogol, sem o jogo na matriz da Wikipédia, nas tabelas e na RSSSF (não jogados nem contados), fora do pacote: rodadas 18 a 36; ex.: TransINVEST x Riteriai (2026-06-16); Riteriai x Hegelmann (2026-06-22); Riteriai x Kauno Žalgiris (2026-06-28)
- autores dos gols pela RSSSF (rodadas da página da temporada): 128 jogos, 381 gols
- autores da RSSSF fora: 14 jogos da RSSSF com autores que estão sem placar no pacote (resultado anulado; ex.: Riteriai x Zalgiris Kn, rodada 1); sem autores

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_ltu.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (o Žalgiris de 1947 e o refundado em 2009 num só; o Banga Kaunas, o FK Kaunas e o Žalgiris Kaunas de 1999 com o FBK Kaunas; o Granitas e o Aras com o Atlantas; o Sakalas de 1991 a 1994/95, o Kareda-Sakalas e o Kareda com o FK Kareda; o Elektronas e o Tauras-Karšuva com o Tauras Tauragė; o Jovaras com o FK Mažeikiai, separado do ROMAR Mažeikiai; o Snaigė com o Dainava Alytus; o Spyris com o Kauno Žalgiris; o FK Trakai com o Riteriai; o Ardena e o Polonija com o Polonia Wilno). O "Tauras Šiauliai" (1990 a 1991/92) fica à parte.
- O "Sakalas Šiauliai" de antes da guerra (1935 e 1937/38) e o de 2001 a 2003 (o link "Sakalas Šiauliai") têm chave própria (PE-29, decisão do Guilherme, 24/12/2026: separar), porque as fontes discordam: o link redireciona para o FC Šiauliai, cujo artigo é o do clube de 2004 a 2016; a nota do topo desse artigo manda o clube de 1935 a 2003 para o FK Kareda; a RSSSF (lito01.html) diz que o de 2001 é o Klevas Šiauliai renomeado. Até 23/12/2026 ficava com o FK Kareda. Com a troca, o Kareda não está em 2001: a exclusão de 2000 (time-satélite) não é queda (D-18).
- Times B e satélites que jogaram a mesma liga que o principal ficam à parte (LFLS Kaunas II, Spielvereinigung Klaipėda II, Žalgiris-2, Žalgiris-Volmeta).
- Renomeações que a RSSSF dá como o mesmo clube e a Wikipédia separa (identidade 1; os clubes não caem na troca): o FK Mažeikiai (Jovaras) e o ROMAR Mažeikiai (1992/93); o Žalgiris-2, o Žalgiris-Volmeta (1996/97) e o Geležinis Vilkas (1997/98), que voltou a ser Žalgiris-2 em 1998/99; o Lokomotyvas Vilnius e o Ardena (Polonia Wilno, desde a 4ª rodada de 1999).
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro; os nomes curtos da RSSSF entre os clubes da temporada (`nome_rs_curto`, RSSSF_NOMES por temporada).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Jogos de 1922 a 1938/39:** só as tabelas finais (a RSSSF e a Wikipédia) e os placares das finais e dos desempates, sem datas; fonte para depois: os jornais da época ("Lietuvos sportas") e o lfe.lt.
- **1990:** a Aukščiausioji lyga só tem a tabela (sem matriz em nenhuma fonte achada); os jogos dos clubes lituanos na Liga Báltica ficam fora (só citados).
- **Datas de 1991 a 2004:** a RSSSF dá a data de cada rodada, muitas vezes como intervalo de dias ("16-17 Aug"): esses jogos (1991, 1991/92, 1995/96 e 1996/97) ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação (D-228); de 1992/93 a 1994/95 a RSSSF só tem as tabelas, e os jogos da matriz ficam sem data e sem rodada.
- **Data dos jogos do ogol sem hora (2005 a 2007):** o ogol dá o dia anterior (a meia-noite da Europa vista de Brasília); fica a data da RSSSF quando ela tem o jogo com o dia seguinte; sem ela, a do ogol, que pode estar 1 dia antes.
- **Autores dos gols:** só onde a RSSSF os traz, em 2004, 2006, no começo de 2007, em 2022 e em 2026 (lidos nos ajustes de 25/12/2026), além do mata-mata de 1990 e do jogo extra de 1994/95; nas outras temporadas nenhuma fonte em lote os tem.
