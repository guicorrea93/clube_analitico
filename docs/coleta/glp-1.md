# Campeonato Guadalupense (Division d'Honneur / Régional 1, 1ª divisão de Guadalupe) — coleta de dados

Gerado por `python coleta/glp-1/importar.py`. Pacote em `data/coleta/glp-1/pacote/`.

**Edições:** 88, uma por título da lista de campeões da RSSSF (`guadchamp.html`: 86 títulos de 1937 a 2025/26) e 1945/46 e 1958/59, com o campeão desconhecido. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira, com as quatro eras (1937 a 1943, antes e logo depois da fusão das ligas de Grande-Terre e de Basse-Terre; 1944/45 e 1945/46, dois grupos e uma final; a liga única de 1946/47 em diante; e os casos especiais: 1996/97, a liga conjunta das Antilhas com a Martinica, com o Etoile, 3º, como campeão de Guadalupe; 2019/20 e 2020/21, abandonados com o título dado ao AS Gosier). Ficam de fora 1938 (não disputado), os campeões alternativos da Coupe D.O.M. (nota [*1] da lista), a Ligue des Antilles, a Coupe de Guadeloupe, a Coupe de France (fase regional), as divisões de baixo (Promotion d'Honneur, Régional 2) e a 2ª divisão da liga conjunta de 1996/97.

**Edições sem jogos (62) e com parte dos jogos (6):** 54 anos só com o campeão (e o vice, quando a lista dá), 21 deles com algumas posições que as páginas dão sem tabela (`guadetoile.html` de 1966/67 a 1980/81, as páginas dos anos 1940 e 1950 e as notas da lista); 1945/46 e 1958/59 com o campeão desconhecido; 6 só com a tabela final (1987/88 e 1988/89, só com jogos e pontos; 2019/20 e 2020/21, as tabelas da parada; 2024/25 e 2025/26); 1944/45 (só a final), 1953/54 (só os jogos do Arsenal), 1996/97, 2000/01, 2002/03 e 2021/22 (só as tabelas dos grupos e o playoff) com parte dos jogos. Das 20 edições com todos os jogos, 18 fecham com as tabelas da página; 2003/04 e 2006/07 têm diferenças de gols da própria tabela, explicadas abaixo.

**Fonte:** RSSSF (`data/coleta/glp-1/rsssf/`: `guadchamp.html`, `guadAA.html`, `guadetoile.html`, `martinguad97.html` e a seção de Guadalupe de `frantAAAA.html`, 2009/10 a 2025/26). A ESPN não cobre a liga; o ogol fica só para os escudos.

**Clubes:** nomes e identidades no começo de `coleta/glp-1/clubes_glp.py` (CS Moulien = CSM = CS Moule; Juventus de Sainte-Anne = ASG Juventus; Solidarité Scolaire e Red Star, de Pointe-à-Pitre a Baie-Mahault; SC Baie-Mahault = Sporting Club B/M; CA Marquisat = Club Amical Marquisat, outro clube que o Amical Club; os 6 da Martinica em 1996/97 com o país MTQ...).

**Pontos:** 4 por vitória, 2 por empate e 1 por derrota nas páginas de 1987/88 em diante ("[4-2-1 point system]"; conferido nas tabelas); 3-2-1 em 1953/54 e 2-1-0 em 1946/47 (pela linha do campeão); nos outros anos só com o campeão a pontuação não é conhecida (vazia em edicoes.csv).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1937 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | AS Redoutable | lista de campeões da RSSSF (guadchamp.html) |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cygne Noir | lista de campeões da RSSSF (guadchamp.html) |
| 1942 | 0 | 0 (0) | 0 | 0 | 0 / 0 | AS Redoutable | lista de campeões da RSSSF (guadchamp.html) |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1944/45 | 2 | 1 (1) | 9 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1945/46 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | RSSSF (guadchamp: só a posição, sem a tabela) |
| 1946/47 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | RSSSF (guad47: só a linha do clube, sem a tabela) |
| 1947/48 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1948/49 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1949/50 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1950/51 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1951/52 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Red Star (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1952/53 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1953/54 | 8 | 17 (17) | 73 | 0 | 0 / 0 | Arsenal (Guadalupe) | RSSSF (guad54) |
| 1954/55 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1955/56 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1956/57 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Capesterrien | lista de campeões da RSSSF (guadchamp.html) |
| 1957/58 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1958/59 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1959/60 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Gauloise de Basse-Terre | lista de campeões da RSSSF (guadchamp.html) |
| 1960/61 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1961/62 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Capesterrien | lista de campeões da RSSSF (guadchamp.html) |
| 1962/63 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cygne Noir | lista de campeões da RSSSF (guadchamp.html) |
| 1963/64 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Capesterrien | lista de campeões da RSSSF (guadchamp.html) |
| 1964/65 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1965/66 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Red Star (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1966/67 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1967/68 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1968/69 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1969/70 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Red Star (Guadalupe) | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1970/71 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Gauloise de Basse-Terre | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1971/72 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cygne Noir | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1972/73 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1973/74 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1974/75 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1975/76 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1976/77 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Gauloise de Basse-Terre | lista de campeões da RSSSF (guadchamp.html) |
| 1977/78 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Gauloise de Basse-Terre | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1978/79 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Guadalupe) | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1979/80 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Etoile de Morne-à-l'Eau | RSSSF (guadetoile: só a linha do clube, sem a tabela) |
| 1980/81 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Etoile de Morne-à-l'Eau | lista de campeões da RSSSF (guadchamp.html) |
| 1981/82 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Etoile de Morne-à-l'Eau | lista de campeões da RSSSF (guadchamp.html) |
| 1982/83 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cygne Noir | lista de campeões da RSSSF (guadchamp.html) |
| 1983/84 | 0 | 0 (0) | 0 | 0 | 0 / 0 | JS Capesterre | lista de campeões da RSSSF (guadchamp.html) |
| 1984/85 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1985/86 | 0 | 0 (0) | 0 | 0 | 0 / 0 | US Ansoise | lista de campeões da RSSSF (guadchamp.html) |
| 1986/87 | 0 | 0 (0) | 0 | 0 | 0 / 0 | US Ansoise | lista de campeões da RSSSF (guadchamp.html) |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Solidarité Scolaire | RSSSF (guad88, tabela parcial) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Zénith (Guadalupe) | RSSSF (guad89, tabela parcial) |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Solidarité Scolaire | lista de campeões da RSSSF (guadchamp.html) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Solidarité Scolaire | lista de campeões da RSSSF (guadchamp.html) |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Solidarité Scolaire | lista de campeões da RSSSF (guadchamp.html) |
| 1992/93 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Solidarité Scolaire | lista de campeões da RSSSF (guadchamp.html) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | lista de campeões da RSSSF (guadchamp.html) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Arsenal (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1995/96 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Etoile de Morne-à-l'Eau | lista de campeões da RSSSF (guadchamp.html) |
| 1996/97 | 12 | 83 (83) | 184 | 0 | 0 / 0 | Etoile de Morne-à-l'Eau | RSSSF (martinguad97, tabela parcial) |
| 1997/98 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Etoile de Morne-à-l'Eau | lista de campeões da RSSSF (guadchamp.html) |
| 1998/99 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (Guadalupe) | lista de campeões da RSSSF (guadchamp.html) |
| 1999/00 | 12 | 130 (130) | 274 | 0 | 1 / 0 | Juventus (Guadalupe) | RSSSF (guad00) |
| 2000/01 | 12 | 103 (103) | 220 | 0 | 0 / 0 | Etoile de Morne-à-l'Eau | RSSSF (guad01) |
| 2001/02 | 12 | 132 (132) | 297 | 0 | 1 / 0 | Etoile de Morne-à-l'Eau | RSSSF (guad02) |
| 2002/03 | 14 | 162 (162) | 344 | 0 | 0 / 0 | Phare du Canal | RSSSF (guad03) |
| 2003/04 | 14 | 182 (182) | 459 | 0 | 0 / 1 | Racing Club (Guadalupe) | RSSSF (guad04) |
| 2004/05 | 14 | 183 (182) | 403 | 0 | 1 / 0 | AS Gosier | RSSSF (guad05) |
| 2005/06 | 14 | 182 (182) | 350 | 0 | 1 / 0 | JS Vieux-Habitants | RSSSF (guad06) |
| 2006/07 | 14 | 182 (182) | 408 | 0 | 0 / 1 | Etoile de Morne-à-l'Eau | RSSSF (guad07) |
| 2007/08 | 14 | 183 (182) | 367 | 0 | 1 / 0 | Evolucas | RSSSF (guad08) |
| 2008/09 | 14 | 182 (182) | 391 | 0 | 1 / 0 | CS Moulien | RSSSF (guad09) |
| 2009/10 | 14 | 182 (182) | 402 | 0 | 1 / 0 | JS Vieux-Habitants | RSSSF (frant2010) |
| 2010/11 | 14 | 182 (182) | 393 | 0 | 1 / 0 | CS Moulien | RSSSF (frant2011) |
| 2011/12 | 14 | 183 (182) | 345 | 0 | 1 / 0 | AJSS | RSSSF (frant2012) |
| 2012/13 | 14 | 182 (182) | 423 | 0 | 1 / 0 | CS Moulien | RSSSF (frant2013) |
| 2013/14 | 14 | 182 (182) | 502 | 0 | 1 / 0 | CS Moulien | RSSSF (frant2014) |
| 2014/15 | 14 | 182 (182) | 401 | 0 | 1 / 0 | CS Moulien | RSSSF (frant2015) |
| 2015/16 | 14 | 182 (182) | 383 | 0 | 1 / 0 | USR | RSSSF (frant2016) |
| 2016/17 | 14 | 182 (182) | 399 | 0 | 1 / 0 | USR | RSSSF (frant2017) |
| 2017/18 | 14 | 182 (182) | 371 | 0 | 1 / 0 | CS Moulien | RSSSF (frant2018) |
| 2018/19 | 14 | 182 (182) | 423 | 0 | 1 / 0 | Amical Club | RSSSF (frant2019) |
| 2019/20 | 14 | 0 (0) | 0 | 0 | 0 / 0 | AS Gosier | RSSSF (frant2020) |
| 2020/21 | 18 | 0 (0) | 0 | 0 | 0 / 0 | AS Gosier | RSSSF (frant2021) |
| 2021/22 | 20 | 11 (11) | 30 | 0 | 0 / 0 | Solidarité Scolaire | RSSSF (frant2022) |
| 2022/23 | 18 | 227 (227) | 672 | 0 | 4 / 0 | CS Moulien | RSSSF (frant2023) |
| 2023/24 | 15 | 210 (210) | 642 | 0 | 1 / 0 | CS Moulien | RSSSF (frant2024) |
| 2024/25 | 13 | 0 (0) | 0 | 0 | 0 / 0 | CS Moulien | RSSSF (frant2025) |
| 2025/26 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Siroco | RSSSF (frant2026) |

## Conferência e correções, edição a edição

### 1937

- os campeonatos de 1937 a 1943 são de antes e de logo depois da fusão das ligas de Grande-Terre (1931) e de Basse-Terre (1933) na Fédération Sportive de Guadeloupe (1939); a RSSSF tem só o campeão; 1938 não foi disputado ("not played") e fica fora
- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1939

- uma final: Racing Club bt AS Redoutable (a lista, sem o placar)
- só o campeão e o vice (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1940

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1941

- a nota [*4] da lista: vice o AS Redoutable; 9 participantes, entre eles o CS Moulien; organizado pelo Comité d'Education Physique e o primeiro campeonato da ilha inteira
- só o campeão e o vice (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1942

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1943

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1944/45

- 12 clubes em dois grupos de 6; a página tem só a final entre os vencedores dos grupos (CS Moulien 6-3 Racing Club): a classificação são os dois finalistas

### 1945/46

- campeão desconhecido (lista: "unknown"); a lista diz que o CS Moulien foi o 4º, que fica na classificação com essa posição

### 1946/47

- a 1ª temporada em grupo único (antes, as ligas de Grande-Terre e de Basse-Terre) e a 1ª do Juventus na 1ª divisão; a página tem só o 1º (CS Moulien: 14 jogos, 11 vitórias, 3 empates, 25 pontos, o que dá 2 pontos por vitória) e o 5º (Juventus), que ficam na classificação com essas posições
- só o campeão: a página (guad47) tem só o 1º (CS Moulien, 14 jogos, 11 vitórias e 3 empates, 25 pontos) e o 5º (Juventus)

### 1947/48

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1948/49

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1949/50

- só o campeão: a página (guad50) diz só o campeão

### 1950/51

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1951/52

- a página tem só os 9 participantes (Arsenal, C.S.C, CSM, Cygne Noir, Gauloise, Juventus, Racing, Redoubtable e Red-Star) e o campeão; os outros ficam fora da classificação, que não tem a ordem deles
- só o campeão: a página (guad52) tem só os participantes e o campeão

### 1952/53

- a tabela final da página tem só o 1º, o 2º, o 7º e o 8º, sem números; o Juventus (7º) perdeu a repescagem com o Arsenal (6-3, da Promotion d'Honneur, fora) e caiu, com o Jeunesse de Trois-Rivières (8º)
- só o campeão: a página (guad53) tem só o 1º, o 2º, o 7º e o 8º da tabela final, sem números

### 1953/54

- a página tem só os 14 jogos do campeão, o Arsenal (e dois de outros clubes: CSM 2-1 Racing Club e CSC 2-1 CSM), e o topo da tabela; 3 pontos por vitória, 2 por empate e 1 por derrota (a linha do Arsenal: 14 jogos, 9-2-3, 34 pontos)
- dois jogos do Arsenal foram abandonados por invasão de campo: Gauloise x Arsenal (2-1), jogado de novo (Gauloise 2-1), e Red Star x Arsenal (0-1), em que o placar valeu (a página supõe que não foi jogado de novo); o CS Moulien foi o 8º e último, depois de vários W.O., e não caiu (a 1ª divisão passou a 10 clubes)
- corrigido — Red Star (Guadalupe) x Arsenal (Guadalupe) (None): abandonado com 0-1 (invasão de campo), e o placar valeu ("result apparently stood"; a página conta assim a campanha do Arsenal)
- abandonado/suspenso, sem valer — La Gauloise de Basse-Terre Arsenal (Guadalupe) (s/d): abandoned at 2-1 due to pitch invasion

### 1954/55

- a página diz só o campeão e que o Juventus, que subiu em 1954, foi o 3º
- só o campeão: a página (guad55) diz só o campeão e que o Juventus foi o 3º

### 1955/56

- só o campeão: a página (guad56) tem só os dois primeiros, sem números

### 1956/57

- só o campeão: a página (guad57) tem só os dois primeiros, sem números

### 1957/58

- o 1º título do Juventus ("first ever title")
- só o campeão: a página (guad58) diz só o campeão

### 1958/59

- campeão desconhecido (lista: "unknown"); a página de 1959/60 diz que o Juventus, campeão de 1957/58, foi o último em 1958/59 e caiu (sem a posição em número: a edição fica sem classificação)
- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1959/60

- só o campeão: a página (guad60) diz só o campeão

### 1960/61

- só o campeão: a página (guad61) diz só o campeão

### 1961/62

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1962/63

- o Cygne Noir foi campeão invicto (lista: "unbeaten")
- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1963/64

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1964/65

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1965/66

- a nota [*5] da lista: o US Baie-Mahaultienne (o US Baie-Mahault) foi o 4º
- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1966/67

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1967/68

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; a página dá o 3º (Etoile), sem o 2º
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1968/69

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1969/70

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; o Juventus caiu como campeão (sem a posição: fica fora da classificação)
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1970/71

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; o Juventus foi campeão da Promotion d'Honneur e subiu
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1971/72

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1972/73

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1973/74

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1974/75

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1975/76

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1976/77

- só o campeão: a página do Etoile (guadetoile) não tem 1976/77
- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1977/78

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1978/79

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1979/80

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; a página dá só um jogo, o da última rodada (Etoile 4-0 AS Gosier), que fica fora
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1980/81

- só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá, com os pontos quando ela diz ("Champions: Juventus 53 pts"; "(4 points behind)" dá os do outro clube); a pontuação do ano não é conhecida; o Juventus caiu (sem a posição: fica fora da classificação)
- só o campeão: a página do Etoile de Morne-à-l'Eau (guadetoile, "1966-81 (various data)") dá o campeão e algumas posições, sem os jogos

### 1981/82

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1982/83

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1983/84

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1984/85

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1985/86

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1986/87

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1987/88

- só a tabela final, com os jogos e os pontos ("[4-2-1 point system]"); os empatados vêm na página sem o número da posição e levam o de quem está empatado com eles; AZ 83, Indomptable e o Sporting (o mesmo nome do SC Baie-Mahault, sem fonte que os ligue) só aparecem aqui
- só a tabela: a página da RSSSF não tem os jogos

### 1988/89

- só a tabela final, com os jogos e os pontos ("[4-2-1 point system]"); os empatados vêm na página sem o número da posição e levam o de quem está empatado com eles
- só a tabela: a página da RSSSF não tem os jogos

### 1989/90

- a nota [*1] da lista diz que, pela Coupe D.O.M., o campeão teria sido outro (o Etoile), mas que não se sabe se o torneio teve sempre os campeões: fica o campeão da lista
- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1990/91

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1991/92

- a página tem só o topo de uma tabela com uma rodada a jogar (o Solidarité Scolaire seis pontos à frente do Olympic Morne-à-l'Eau, "only one game left"): fica só o campeão
- a nota [*1] da lista diz que, pela Coupe D.O.M., o campeão teria sido outro (o Etoile), mas que não se sabe se o torneio teve sempre os campeões: fica o campeão da lista
- só o campeão: a página (guad92) tem só o topo de uma tabela antes da última rodada

### 1992/93

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1993/94

- a nota [*3] da lista dá o vice, o Arsenal
- só o campeão e o vice (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1994/95

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1995/96

- a nota [*1] da lista diz que, pela Coupe D.O.M., o campeão teria sido outro (o Red Star), mas que não se sabe se o torneio teve sempre os campeões: fica o campeão da lista
- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1996/97

- a liga conjunta das Antilhas ("combined first level of Guadeloupe and Martinique"; tablesm/martinguad97): 6 clubes de Guadalupe e 6 da Martinica; o campeão foi o Club Franciscain (Martinica), e a lista dá como campeão de Guadalupe o Etoile, o clube de Guadalupe mais bem colocado (3º; nota [*2])
- a classificação são os 6 clubes de Guadalupe na ordem da tabela conjunta (a posição nela vai na observação); os 6 da Martinica (Club Franciscain, Aiglon du Lamentin, Rapid Club Lorrain, RC Rivière-Pilote, US Robert e CS Vauclinois) ficam só nos jogos, como adversários (país MTQ); o vice é o Red Star, 2º clube de Guadalupe (4º na tabela conjunta; D-218 b A)
- jogos: só os 83 com pelo menos um clube de Guadalupe (60 contra clubes da Martinica e 23 entre dois de Guadalupe); os 24 entre dois clubes da Martinica ficam só no campeonato da Martinica (mtq-1), que tem a liga inteira (D-218 a B)
- a página não tem as rodadas 1, 7 e 13, e seis jogos adiados ficam sem placar; a tabela só dá os pontos (o Club Franciscain com 72 em 22 jogos, o que só fecha com 4 por vitória); a 2ª divisão de Guadalupe (o grupo 1 da 2ª divisão das Antilhas, campeão o Phare) fica de fora
- liga conjunta: 24 jogos entre dois clubes de fora de Guadalupe ficam só na mtq-1 (D-218)

### 1997/98

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1998/99

- só o campeão (lista da RSSSF, guadchamp.html): a RSSSF não tem os jogos desta temporada

### 1999/00

- o Racing Club e o Juventus terminaram empatados com 69 pontos, o Racing com saldo melhor; o campeão é o Juventus ("Champions: ASG Juventus", e a lista), e a página não diz o desempate
- dois jogos da rodada 6 não têm placar ("-") e a tabela também não os conta (21 jogos para o Phare, o CS Moulien, o Solidarité Scolaire e o US Baie-Mahault); a nota da página: a France Football dá uma tabela com um empate a menos para cada clube

### 2000/01

- a página não tem parte das rodadas ("missing") e vários jogos adiados ("ppd") ou sem placar ("-"): a classificação é a tabela final da página (22 jogos por clube), que não dá para conferir; a nota dela: "1 more loss than win; odd number of draws"
- "US Rosienne" é o USR (Union Sportive Rosienne) e "US Gosier" é o AS Gosier (presumido: o mesmo clube das outras temporadas)

### 2001/02

- os pontos da tabela têm descontos: Arsenal "presumably 1 point deducted", Racing Club, Frégate (a página marca [-1], mas os números dão 2 a menos) e Juventus [-1], Phare "6 points deducted?"; o AS Dragon entrou no lugar do US Rosienne ("replacing US Rosienne?")
- decidido fora de campo — AS Gosier Frégate (2001-09-09): awarded 3-0; originally reported 0-0: possibly Frégate dns
- decidido fora de campo — Racing Club (Guadalupe) Siroco (2002-01-13): awarded 0-3, Racing dns
- decidido fora de campo — Juventus (Guadalupe) Red Star (Guadalupe) (s/d): awarded 0-3, originally 2-2, Juventus fielded ineligble player
- decidido fora de campo — Arsenal (Guadalupe) Etoile de Morne-à-l'Eau (2002-05-05): awarded 0-3, originally 2-2; Arsenal knowingly played a suspended player

### 2002/03

- a greve dos funcionários municipais cancelou parte da rodada 16 e de outras; a tabela final tem 24 jogos por clube (23 para o Red Star e o Evolucas) e só o saldo de gols (o saldo vai na observação); a classificação é essa tabela, sem conferência
- a nota da página: "total goal difference +2; apparently various matches were awarded, in particular involving Evolucas, and the 3 points deduction for Jeunesse Evolution was revoked"
- corrigido — Phare du Canal x Arsenal (Guadalupe) (None): linha repetida da rodada 18 ("Phare 2-1 Arsenal" duas vezes; a rodada tem os 14 clubes sem ela)
- decidido fora de campo — Jeunesse Evolution Etoile de Morne-à-l'Eau (s/d): awarded 0-1 to Etoile - originally 1-0; data entre 30/08/2002 e 31/08/2002 (a página dá só o intervalo)
- vitória do visitante sem placar conhecido — Etoile de Morne-à-l'Eau Evolucas (s/d)
- abandonado/suspenso, sem valer — Evolucas Jeunesse Evolution (2002-10-09)
- empate sem placar conhecido — Racing Club (Guadalupe) Evolucas (s/d)
- W.O./pontos para o mandante — Red Star (Guadalupe) Siroco (s/d): bt (1-0 or 2-0)
- não jogado — Evolucas Siroco (2003-05-18)
- empate sem placar conhecido — Etoile de Morne-à-l'Eau Racing Club (Guadalupe) (s/d)
- empate sem placar conhecido — Cygne Noir Frégate (s/d)
- vitória do visitante sem placar conhecido — Arsenal (Guadalupe) Red Star (Guadalupe) (s/d)
- vitória do mandante sem placar conhecido — AS Dragon (Guadalupe) US Ansoise (s/d)

### 2003/04

- a tabela dá ao Etoile um gol a mais (38 a 23; os jogos dão 37 a 23): os gols pró da tabela somam 460 e os contra 459, o erro é da tabela
- seis jogos dados fora de campo (o JS Capesterre e o Phare, com jogadores irregulares), vários deles deduzidos pela RSSSF da tabela ("inferred")
- tabela publicada x jogos — guad04:18: Etoile de Morne-à-l'Eau tabela [26, 12, 11, 3, 38, 23] jogos [26, 12, 11, 3, 37, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — JS Capesterre Phare du Canal (2003-10-11): awarded 0-3, originally 1-1; inferred
- decidido fora de campo — JS Capesterre AS Dragon (Guadalupe) (2003-10-19): awarded 0-3, originally 1-0; inferred
- decidido fora de campo — JS Capesterre Red Star (Guadalupe) (s/d): awarded 0-3; inferred
- decidido fora de campo — CS Capesterrien JS Capesterre (2003-11-29): awarded 3-0, originally 0-1; inferred
- decidido fora de campo — Red Star (Guadalupe) Phare du Canal (2003-11-29): awarded 3-0, originally 2-3; inferred
- decidido fora de campo — Phare du Canal Siroco (2003-12-06): awarded 0-3, originally 2-0; inferred
- decidido fora de campo — Fumerolles CS Moulien (s/d): awarded 0-3, originally 2-1; data entre 28/02/2004 e 29/02/2004 (a página dá só o intervalo)

### 2004/05

- abandonado/suspenso, sem valer — Jeunesse Evolution Evolucas (2005-02-12): abandoned due to light failure

### 2005/06

- Phare x CSM: o 0-3 da página é o placar deduzido da tabela ("inferred; awarded?"), e o jornal deu 1-0 para o Phare ("reported 1-0"): fica o 0-3, que a tabela conta
- corrigido — Phare du Canal x CS Moulien (2006-03-25): o 0-3 da página é o placar deduzido da tabela ("inferred; awarded?"); o jornal deu 1-0 para o Phare ("reported 1-0"): fica o 0-3, que a tabela conta

### 2006/07

- a tabela dá ao CS Moulien dois gols pró a mais e ao Phare dois gols contra a mais (CSM 43-14 e Phare 18-35; os jogos dão 41-14 e 18-33), com as mesmas vitórias, empates e derrotas: a diferença está num jogo entre os dois (provavelmente o CSM 3-0 Phare de 7 de março; o outro, Phare 3-0 CSM, é deduzido pela RSSSF, "inferred"); a página não diz qual
- AJSS x Gauloise foi abandonado com 3-0 e o placar valeu ("result apparently stood")
- tabela publicada x jogos — guad07:16: CS Moulien tabela [26, 14, 8, 4, 43, 14] jogos [26, 14, 8, 4, 41, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — guad07:16: Phare du Canal tabela [26, 4, 8, 14, 18, 35] jogos [26, 4, 8, 14, 18, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2007/08

- Gauloise 2-0 Red Star foi anulado e jogado de novo em 13 de abril (Gauloise 1-0)
- anulado — La Gauloise de Basse-Terre 2-0 Red Star (Guadalupe) (2007-10-05): annulled
- decidido fora de campo — Camaz 89 AS Gosier (2008-03-13): apparently awarded 3-0; originally 2-1

### 2008/09

- decidido fora de campo — Racing Club (Guadalupe) Amical Club (2009-04-18): awarded 0-3; match was abandoned

### 2009/10

- sem ocorrências

### 2010/11

- a página dá 18 de março a dois jogos do CS Moulien e do AS Dragon (CSM 0-1 AS Dragon, da rodada 18, e Juventus 0-1 CSM e AS Dragon 1-0 Gauloise, da 19): fica como na página
- decidido fora de campo — JS Vieux-Habitants Evolucas (2011-04-30): awarded 3-0; abandoned after Evolucas players attacked referee

### 2011/12

- Stade Lamentinois 0-1 Etoile foi anulado e jogado de novo em 14 de março (0-2, deduzido pela RSSSF, "inferred")
- anulado — Stade Lamentinois 0-1 Etoile de Morne-à-l'Eau (2012-01-07): annulled

### 2012/13

- decidido fora de campo — USR Stade Lamentinois (2012-12-01): awarded 3-0; match was abandoned
- decidido fora de campo — CA Marquisat Etoile de Morne-à-l'Eau (2012-12-05): awarded 3-0; originally 0-3

### 2013/14

- decidido fora de campo — USR Etoile de Morne-à-l'Eau (2013-09-14): awarded 0-3, originally 1-1

### 2014/15

- decidido fora de campo — USR Etoile de Morne-à-l'Eau (2015-02-14): awarded 3-0, originally 1-0
- decidido fora de campo — Siroco Red Star (Guadalupe) (2015-03-18): awarded 3-0, originally 2-2

### 2015/16

- decidido fora de campo — Red Star (Guadalupe) Solidarité Scolaire (2016-05-07): awarded 3-0; originally 0-4

### 2016/17

- decidido fora de campo — Siroco AS Gosier (2016-11-19): awarded 0-3; originally 2-1
- decidido fora de campo — Red Star (Guadalupe) AO Gourbeyrienne (2016-11-26): awarded 3-0; originally 2-2
- decidido fora de campo — Red Star (Guadalupe) USC Bananier (2017-03-11): awarded 0-3; originally 1-2
- decidido fora de campo — La Gauloise de Basse-Terre 0-3 US Baie-Mahault (2017-03-25): awarded 0-3; originally 0-0

### 2017/18

- sem ocorrências

### 2018/19

- sem ocorrências

### 2019/20

- campeonato abandonado (pandemia de covid-19), com o título dado ao AS Gosier (a lista): a classificação é a tabela da parada ("Table at abandonment"); a página não tem os jogos
- só a tabela: a página da RSSSF não tem os jogos

### 2020/21

- dois grupos de 9 e, depois, o playoff do título (os 4 primeiros de cada grupo) e o do rebaixamento (os outros 10), abandonados; o título foi dado ao AS Gosier (a lista): a classificação é a tabela do playoff do título na parada e, depois, a do rebaixamento (a página numera de 1 a 18); a página não tem os jogos; o CERFA foi admitido ("[N]")
- só a tabela: a página da RSSSF não tem os jogos

### 2021/22

- dois grupos de 10; os dois primeiros de cada grupo jogaram o playoff do título (semifinais, disputa do 3º lugar e final: Solidarité Scolaire 1-1 La Gauloise, 5-4 nos pênaltis) e o 8º e o 9º, o do rebaixamento (o USR e o CA Marquisat caíram nas semifinais e o Amical Club na final; o Arsenal e o Racing Club, 10ºs, caíram direto); a página não tem os jogos dos grupos
- a classificação vai pela fase alcançada (campeão, vice, o vencedor da disputa do 3º lugar), depois pela ordem das tabelas dos grupos; a disputa do 3º lugar e a final foram no mesmo dia (29 de junho)

### 2022/23

- dois grupos de 9; os 4 primeiros de cada grupo jogaram o playoff do título e os outros o "Playdown", contra os do outro grupo, com os pontos da 1ª fase; o CERFA é isento de rebaixamento
- Solidarité Scolaire x USBM foi abandonado com 1-1 e jogado de novo (4-0); Red Star x Siroco e Siroco x CSC não foram jogados ("n/p")
- abandonado/suspenso, sem valer — Solidarité Scolaire US Baie-Mahault (2022-12-21): abandoned at 1-1
- não jogado — Red Star (Guadalupe) Siroco (2023-05-14)
- não jogado — Siroco CS Capesterrien (2023-05-20)

### 2023/24

- a tabela final numera os clubes fora da ordem das linhas (o 5º, Etoile, com 78 pontos, vem antes do 4º, SC Baie-Mahault, com 75 e 1 ponto a menos; o 8º, Phare, com 68 e 4 a menos, vem antes do 6º e do 7º): vale o número da página; o CERFA é isento de rebaixamento
- decidido fora de campo — Phare du Canal Jeunesse Evolution (2023-09-13): awarded 3-0
- decidido fora de campo — Solidarité Scolaire Juventus (Guadalupe) (2024-03-19): awarded 0-3, originally 3-0
- decidido fora de campo — Phare du Canal SC Baie-Mahault (2024-02-09): awarded 3-0, originally 1-1
- decidido fora de campo — Phare du Canal US Cambrefort (2024-03-02): awarded 0-3, originally 7-2
- decidido fora de campo — AS Gosier Phare du Canal (2024-03-17): awarded 3-0, originally 0-1
- decidido fora de campo — CERFA Phare du Canal (2024-04-20): awarded 3-0, originally 2-3
- decidido fora de campo — Phare du Canal Amical Club (2024-04-27): awarded 0-4, originally 1-4

### 2024/25

- só a tabela final; o US Cambrefort foi excluído ("excluded", sem números) e fica fora da classificação; o CERFA é isento de rebaixamento
- só a tabela: a página da RSSSF não tem os jogos; o US Cambrefort foi excluído ("excluded"; a página não dá os números) e fica fora da classificação

### 2025/26

- só a tabela final; o CERFA é isento de rebaixamento
- só a tabela: a página da RSSSF não tem os jogos

