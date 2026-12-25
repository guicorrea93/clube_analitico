# Campeonato Martinicano (1ª divisão de Martinica) — coleta de dados

Gerado por `python coleta/mtq-1/importar.py`. Pacote em `data/coleta/mtq-1/pacote/`.

**Edições:** 108, uma por linha da lista de campeões da RSSSF (`martinchamp.html`, de 1919 a 2025/26: 105 títulos, 1934 anulado e 1983 e 1986/87 com o campeão desconhecido). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira, com as finais entre o campeão de Fort-de-France e o do resto da ilha (1923 a 1945), os grupos com playoff dos anos 1940, a Division d'Honneur (1951/52 em diante; Régional 1 desde 2017/18) e 1996/97, a liga das Antilhas, com 6 clubes de Guadalupe como adversários. Ficam de fora a Ligue des Antilles (2004-2024), as copas (Coupe de la Martinique, Coupe de France, Coupe La Protectrice, Trophée du Conseil Général), as divisões de baixo e as repescagens com elas.

**Edições sem jogos (42) e com parte dos jogos (46):** 22 só com o campeão (1919 a 1922, 1936 a 1938, 1980/81 a 1986/87, 1989/90, 1990/91, 1993/94 a 1995/96, 1997/98 e 1998/99; 1934 anulado; 1983 e 1986/87 com o campeão desconhecido); 20 só com a tabela final (1961/62 a 1975/76, menos 1970/71, quase todas só com os jogos e os pontos; 1987/88, 1988/89, 1992/93, 2019/20, 2024/25 e 2025/26); 15 só com a final (ou o triangular de 1927) entre o campeão de Fort-de-France e o do resto da ilha; 31 com parte dos jogos (os resultados conhecidos de 1935 a 1960/61, os playoffs e as finais de 1970/71 e 1976/77 a 1979/80, 1991/92, 1996/97, 1999/00, 2000/01, 2020/21 e 2021/22). Das 20 edições com todos os jogos (2001/02 a 2018/19, 2022/23 e 2023/24), 18 fecham com as tabelas da página; 2005/06 e 2006/07 têm divergências da própria página (explicadas abaixo).

**Fonte:** RSSSF (`data/coleta/mtq-1/rsssf/`): `martinpre61.html` (1919 a 1977/78), `martinAA.html` (1978/79 a 2008/09), `martinguad97.html` (1996/97) e a seção de Martinica de `frantAAAA.html` (2009/10 em diante). A ESPN não cobre a liga; o ogol fica só para os escudos.

**Clubes:** nomes e identidades no começo de `coleta/mtq-1/clubes_mtq.py` (Aiglon du Lamentin = Aiglon = L'Aiglon; RC Rivière-Pilote = Racing Club (Rivière-Pilote) = RCR Pilote; Rapid Club Lorrain = RC Lorrain; Golden Lion e RC Saint-Joseph separados; JA Trénelle e CO Trénelle separados; o Essor de Le Robert dos anos 1920 e 1930 separado do Essor-Préchotain; os 6 clubes de Guadalupe de 1996/97 com os nomes da glp-1).

**Pontos:** 3-2-1 (vitória, empate, derrota) até 1995/96 e de 2002/03 a 2008/09 (1941: "3 points for win, 2 for draw, 1 for defeat"; 2002/03: "reverted to 3-2-1 points system"); 4-2-1 de 1999/00 a 2001/02 e de 2009/10 em diante ("the point system in Martinique is 4/win, 2/draw, 1/loss"); 1996/97, 1997/98 e 1998/99 presumidos 4-2-1; a tabela do playoff de 1970/71 conta 2-1-0.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1919 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Intrépide | lista de campeões da RSSSF (martinchamp.html) |
| 1920 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1921 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1922 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1923 | 2 | 1 (1) | 5 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1924 | 2 | 1 (1) | 4 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1925 | 2 | 1 (1) | 6 | 0 | 0 / 0 | Intrépide | lista de campeões da RSSSF (martinchamp.html) |
| 1926 | 2 | 1 (1) | 3 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1927 | 3 | 3 (3) | 14 | 0 | 0 / 0 | Golden Star (Martinica) | lista de campeões da RSSSF (martinchamp.html) |
| 1928 | 2 | 1 (1) | 4 | 0 | 0 / 0 | Golden Star (Martinica) | lista de campeões da RSSSF (martinchamp.html) |
| 1929 | 2 | 1 (1) | 3 | 0 | 0 / 0 | Golden Star (Martinica) | lista de campeões da RSSSF (martinchamp.html) |
| 1930 | 2 | 1 (1) | 5 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1931 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1932 | 2 | 1 (1) | 3 | 0 | 0 / 0 | Stade Spiritain | lista de campeões da RSSSF (martinchamp.html) |
| 1933 | 2 | 1 (1) | 4 | 0 | 0 / 0 | Intrépide | lista de campeões da RSSSF (martinchamp.html) |
| 1934 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1935 | 3 | 3 (3) | 8 | 0 | 0 / 0 | Club Colonial | RSSSF (martinpre61, tabela parcial) |
| 1936 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Golden Star (Martinica) | lista de campeões da RSSSF (martinchamp.html) |
| 1937 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Golden Star (Martinica) | lista de campeões da RSSSF (martinchamp.html) |
| 1938 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1939 | 2 | 2 (2) | 2 | 0 | 0 / 0 | Golden Star (Martinica) | lista de campeões da RSSSF (martinchamp.html) |
| 1940 | 2 | 1 (1) | 7 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1941 | 7 | 7 (7) | 31 | 0 | 0 / 0 | Club Colonial | RSSSF (martinpre61) |
| 1942 | 9 | 8 (8) | 30 | 0 | 0 / 0 | Club Colonial | RSSSF (martinpre61) |
| 1943 | 8 | 9 (9) | 37 | 0 | 0 / 0 | Club Colonial | RSSSF (martinpre61) |
| 1944 | 2 | 1 (1) | 3 | 0 | 0 / 0 | La Gauloise de Trinité | lista de campeões da RSSSF (martinchamp.html) |
| 1945 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Good Luck | lista de campeões da RSSSF (martinchamp.html) |
| 1946 | 12 | 15 (15) | 74 | 0 | 0 / 0 | Aigle Sportif | RSSSF (martinpre61, tabela parcial) |
| 1947 | 14 | 25 (25) | 97 | 0 | 0 / 0 | Aigle Sportif | RSSSF (martinpre61, tabela parcial) |
| 1948 | 20 | 42 (42) | 161 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1949 | 20 | 26 (26) | 62 | 0 | 0 / 0 | Club Colonial | lista de campeões da RSSSF (martinchamp.html) |
| 1949/50 | 12 | 12 (12) | 77 | 0 | 0 / 0 | La Gauloise de Trinité | lista de campeões da RSSSF (martinchamp.html) |
| 1950/51 | 3 | 3 (3) | 8 | 0 | 0 / 0 | La Gauloise de Trinité | lista de campeões da RSSSF (martinchamp.html) |
| 1951/52 | 8 | 8 (8) | 25 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1952/53 | 8 | 14 (14) | 51 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1953/54 | 8 | 18 (18) | 76 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1954/55 | 9 | 17 (17) | 87 | 0 | 0 / 0 | La Gauloise de Trinité | RSSSF (martinpre61, tabela parcial) |
| 1955/56 | 11 | 23 (23) | 95 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1956/57 | 5 | 3 (3) | 9 | 0 | 0 / 0 | Good Luck | RSSSF (martinpre61, tabela parcial) |
| 1957/58 | 10 | 15 (15) | 49 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1958/59 | 10 | 22 (22) | 49 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1959/60 | 10 | 17 (17) | 32 | 0 | 0 / 0 | Stade Spiritain | RSSSF (martinpre61, tabela parcial) |
| 1960/61 | 10 | 36 (36) | 84 | 0 | 0 / 0 | Stade Spiritain | RSSSF (martinpre61, tabela parcial) |
| 1961/62 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1962/63 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Assaut | RSSSF (martinpre61, tabela parcial) |
| 1963/64 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Colonial | RSSSF (martinpre61, tabela parcial) |
| 1964/65 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Colonial | RSSSF (martinpre61, tabela parcial) |
| 1965/66 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Assaut | RSSSF (martinpre61, tabela parcial) |
| 1966/67 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Assaut | RSSSF (martinpre61, tabela parcial) |
| 1967/68 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Assaut | RSSSF (martinpre61, tabela parcial) |
| 1968/69 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Eclair (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1969/70 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Franciscain | RSSSF (martinpre61, tabela parcial) |
| 1970/71 | 4 | 6 (6) | 17 | 0 | 0 / 0 | CS Vauclinois | RSSSF (martinpre61, tabela parcial) |
| 1971/72 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Colonial | RSSSF (martinpre61, tabela parcial) |
| 1972/73 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Assaut | RSSSF (martinpre61, tabela parcial) |
| 1973/74 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Vauclinois | RSSSF (martinpre61, tabela parcial) |
| 1974/75 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Samaritaine | RSSSF (martinpre61, tabela parcial) |
| 1975/76 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Golden Star (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1976/77 | 2 | 2 (2) | 2 | 0 | 0 / 0 | Renaissance (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1977/78 | 2 | 2 (2) | 1 | 0 | 0 / 0 | Renaissance (Martinica) | RSSSF (martinpre61, tabela parcial) |
| 1978/79 | 2 | 3 (3) | 6 | 0 | 0 / 0 | Renaissance (Martinica) | RSSSF (martin79, tabela parcial) |
| 1979/80 | 2 | 2 (2) | 4 | 0 | 0 / 0 | La Gauloise de Trinité | RSSSF (martin80, tabela parcial) |
| 1980/81 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Samaritaine | lista de campeões da RSSSF (martinchamp.html) |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | RC Rivière-Pilote | lista de campeões da RSSSF (martinchamp.html) |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1983/84 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aiglon du Lamentin | lista de campeões da RSSSF (martinchamp.html) |
| 1984/85 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Olympique (Martinica) | lista de campeões da RSSSF (martinchamp.html) |
| 1985/86 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Golden Star (Martinica) | lista de campeões da RSSSF (martinchamp.html) |
| 1986/87 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Excelsior (Martinica) | RSSSF (martin88, tabela parcial) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Excelsior (Martinica) | RSSSF (martin89, tabela parcial) |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | US Marinoise | lista de campeões da RSSSF (martinchamp.html) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aiglon du Lamentin | lista de campeões da RSSSF (martinchamp.html) |
| 1991/92 | 14 | 2 (2) | 2 | 0 | 0 / 0 | Aiglon du Lamentin | RSSSF (martin92) |
| 1992/93 | 14 | 0 (0) | 0 | 0 | 0 / 0 | US Robert | RSSSF (martin93) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Franciscain | lista de campeões da RSSSF (martinchamp.html) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | US Marinoise | lista de campeões da RSSSF (martinchamp.html) |
| 1995/96 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Franciscain | lista de campeões da RSSSF (martinchamp.html) |
| 1996/97 | 12 | 107 (107) | 245 | 0 | 0 / 0 | Club Franciscain | RSSSF (martinguad97, tabela parcial) |
| 1997/98 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aiglon du Lamentin | lista de campeões da RSSSF (martinchamp.html) |
| 1998/99 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Franciscain | lista de campeões da RSSSF (martinchamp.html) |
| 1999/00 | 14 | 166 (166) | 486 | 0 | 0 / 0 | Club Franciscain | RSSSF (martin00) |
| 2000/01 | 14 | 159 (159) | 450 | 0 | 0 / 0 | Club Franciscain | RSSSF (martin01) |
| 2001/02 | 14 | 183 (182) | 511 | 0 | 1 / 0 | Club Franciscain | RSSSF (martin02) |
| 2002/03 | 14 | 183 (182) | 423 | 0 | 1 / 0 | Club Franciscain | RSSSF (martin03) |
| 2003/04 | 14 | 184 (182) | 490 | 0 | 1 / 0 | Club Franciscain | RSSSF (martin04) |
| 2004/05 | 14 | 182 (182) | 436 | 0 | 1 / 0 | Club Franciscain | RSSSF (martin05) |
| 2005/06 | 14 | 183 (182) | 486 | 0 | 0 / 1 | Club Franciscain | RSSSF (martin06) |
| 2006/07 | 14 | 184 (182) | 442 | 0 | 0 / 1 | Club Franciscain | RSSSF (martin07) |
| 2007/08 | 14 | 182 (182) | 474 | 0 | 1 / 0 | RC Rivière-Pilote | RSSSF (martin08) |
| 2008/09 | 14 | 182 (182) | 441 | 0 | 1 / 0 | Club Franciscain | RSSSF (martin09) |
| 2009/10 | 14 | 182 (182) | 420 | 0 | 1 / 0 | RC Rivière-Pilote | RSSSF (frant2010) |
| 2010/11 | 14 | 182 (182) | 484 | 0 | 1 / 0 | Club Colonial | RSSSF (frant2011) |
| 2011/12 | 14 | 182 (182) | 487 | 0 | 1 / 0 | RC Rivière-Pilote | RSSSF (frant2012) |
| 2012/13 | 14 | 182 (182) | 483 | 0 | 1 / 0 | Club Franciscain | RSSSF (frant2013) |
| 2013/14 | 14 | 182 (182) | 455 | 0 | 1 / 0 | Club Franciscain | RSSSF (frant2014) |
| 2014/15 | 14 | 182 (182) | 596 | 0 | 1 / 0 | Golden Lion | RSSSF (frant2015) |
| 2015/16 | 14 | 182 (182) | 480 | 0 | 1 / 0 | Golden Lion | RSSSF (frant2016) |
| 2016/17 | 14 | 182 (182) | 582 | 0 | 1 / 0 | Club Franciscain | RSSSF (frant2017) |
| 2017/18 | 14 | 182 (182) | 489 | 0 | 1 / 0 | Club Franciscain | RSSSF (frant2018) |
| 2018/19 | 14 | 182 (182) | 497 | 0 | 1 / 0 | Club Franciscain | RSSSF (frant2019) |
| 2019/20 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Samaritaine | RSSSF (frant2020) |
| 2020/21 | 16 | 9 (9) | 29 | 0 | 0 / 0 | Golden Lion | RSSSF (frant2021) |
| 2021/22 | 20 | 5 (5) | 9 | 0 | 0 / 0 | Golden Lion | RSSSF (frant2022) |
| 2022/23 | 16 | 192 (192) | 578 | 0 | 6 / 0 | Golden Lion | RSSSF (frant2023:1316 e frant2023:1435: a ordem das tabelas da Poule Haute e da Poule Basse; os números são de todos os jogos) |
| 2023/24 | 14 | 182 (182) | 585 | 0 | 1 / 0 | Club Franciscain | RSSSF (frant2024) |
| 2024/25 | 14 | 0 (0) | 0 | 0 | 0 / 0 | RC Saint-Joseph | RSSSF (frant2025) |
| 2025/26 | 14 | 0 (0) | 0 | 0 | 0 / 0 | RC Saint-Joseph | RSSSF (frant2026) |

## Conferência e correções, edição a edição

### 1919

- só os clubes de Fort-de-France ("3 clubs"); a página tem só "Final: Intrépide beat Club Colonial", sem o placar: o Club Colonial é o vice
- só o campeão (lista da RSSSF): a página tem só "3 clubs" e "Final: Intrépide beat Club Colonial", sem o placar

### 1920

- só o campeão (lista da RSSSF): a página tem só um jogo do Championnat de la Commune ("inofficial?"), que fica de fora

### 1921

- só o campeão (lista da RSSSF): a página tem só um jogo do Championnat de la Commune ("inofficial?"), que fica de fora

### 1922

- só o campeão (lista da RSSSF): a página tem só a final da Coupe de la Martinique dos clubes "secundários"

### 1923

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1924

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1925

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1926

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1927

- o campeonato de Fort-de-France foi anulado (Club Colonial x Golden Star abandonado depois que o Club Colonial foi todo expulso; o Good Luck não jogou com o Intrépide) e o Club Colonial e o Golden Star, empatados, foram os dois à final, que virou um triangular com a Gauloise ("Final Triangular"): a classificação é a do triangular

### 1928

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1929

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1930

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1931

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1932

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- o Stade Spiritain foi o primeiro campeão de fora de Fort-de-France

### 1933

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1934

- campeonato anulado com o Intrépide na frente do campeonato de Fort-de-France: sem campeão, sem jogos e sem classificação
- sem jogos: a página diz só que o campeonato foi anulado com o Intrépide na frente do campeonato de Fort-de-France ("needing only a draw against Club Colonial to win")

### 1935

- campeonato da ilha inteira, com 1ª e 2ª divisão: a 1ª teve 4 clubes; a página tem a tabela do meio do campeonato (6 jogos, só os pontos), 3 jogos depois dela e o topo da tabela final (Club Colonial e Golden Star): a classificação é a tabela do meio do campeonato, que já tem os dois primeiros da tabela final em 1º e 2º

### 1936

- só o campeão (lista da RSSSF): a página tem só a 2ª divisão e a repescagem com ela, que ficam de fora

### 1937

- só o campeão (lista da RSSSF): a página tem só a 2ª divisão e a repescagem com ela, que ficam de fora

### 1938

- só o campeão (lista da RSSSF): a página tem só a 2ª divisão e a repescagem com ela, que ficam de fora

### 1939

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- a final teve dois jogos (0-0 e Golden Star 2-0 no desempate, "replay after 0-0 draw")

### 1940

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora
- a página diz que outras fontes dão o Club Franciscain como campeão da Commune (é o finalista)

### 1941

- liga única de 7 clubes em turno único; a página tem 7 dos 21 jogos e a tabela final completa ("3 points for win, 2 for draw, 1 for defeat"; "NB: total goal difference +6"): a classificação é a tabela

### 1942

- dois grupos da 1ª divisão (West e East) e a final entre os campeões (1-1 e Club Colonial 2-0 no desempate); a página tem 6 jogos do grupo West, as tabelas dos dois grupos (a do West sem os gols; a do East com os gols só dos dois primeiros) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos

### 1943

- grupos A (6 clubes) e B (3; o grupo C foi cancelado, "cancelled due to transportation problems"); a página tem parte dos jogos e só a linha do 1º de cada grupo; a final foi W.O. para o Club Colonial ("Gauloise unable to raise a team"): a classificação são os dois finalistas, e os outros clubes dos jogos conhecidos ficam fora

### 1944

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1945

- o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha (Championnat de la Commune): a edição tem só a final ("Martinique Final"); os resultados soltos dos dois campeonatos regionais ficam de fora

### 1946

- três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação

### 1947

- três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- o vice não é conhecido: o play-off do título ("Championship play-off: Aigle Sportif champions; Other participants: Assaut, Club Franciscain") não tem os jogos; o Assaut e o Club Franciscain (campeões dos grupos Nord e Sud) ficam logo abaixo do campeão, sem ordem e sem ser vice, e depois o Groupe Centre ("Final Ranking"), com o Good Luck, que não jogou o play-off (revisão de 24/12, MTQ1-003; D-02 e D-31)
- vice não definido: o play-off do título teve Aigle Sportif, Assaut e Club Franciscain, sem os resultados ("Other participants: Assaut, Club Franciscain")

### 1948

- três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação

### 1949

- três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- vitória do mandante sem placar conhecido — CS Case-Pilote Renouveau (s/d)
- vitória do mandante sem placar conhecido — CS Case-Pilote Rapid Club Lorrain (s/d)
- vitória do mandante sem placar conhecido — CS Case-Pilote Samaritaine (s/d)
- vitória do mandante sem placar conhecido — CS Case-Pilote US Robert (s/d)
- vitória do mandante sem placar conhecido — CS Case-Pilote Essor-Préchotain (s/d)
- vitória do mandante sem placar conhecido — Club Franciscain Stade Franciscain (s/d)

### 1949/50

- três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação

### 1950/51

- três grupos (Nord, Sud e Centre) e o "Championship play-off" entre os campeões dos grupos; a página tem só os resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da classificação
- a tabela do Groupe Centre tem os números só do 1º, os gols dos três primeiros e os pontos de todos, com um erro que a própria página aponta ("point totals apparently contain error")

### 1951/52

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora

### 1952/53

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- vitória do mandante sem placar conhecido — La Gauloise de Trinité Club Colonial (s/d)
- vitória do mandante sem placar conhecido — Golden Star (Martinica) Racing Club (Martinica) (s/d)
- vitória do mandante sem placar conhecido — Golden Star (Martinica) Club Colonial (s/d)

### 1953/54

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- a tabela final tem só a ordem, com o 3º ao 5º empatados (".Club Colonial, Gauloise, Stade Spiritain"), na ordem da página

### 1954/55

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- o SC Lamentin está num resultado conhecido (Gauloise 5-1 SC Lamentin), mas não na tabela final: fica fora da classificação

### 1955/56

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora

### 1956/57

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora

### 1957/58

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- a tabela final tem só o 1º, o 5º, o 9º e o 10º ("Final placings"): a classificação são esses quatro, com a posição da página

### 1958/59

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora

### 1959/60

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- empate sem placar conhecido — New Club (Martinica) Aiglon du Lamentin (s/d)

### 1960/61

- Division d'Honneur em liga única; a página tem só os resultados conhecidos ("Known results") e a tabela final, só com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de fora
- empate sem placar conhecido — Stade Spiritain Renouveau (s/d)
- empate sem placar conhecido — Good Luck La Gauloise de Trinité (s/d)
- empate sem placar conhecido — Good Luck Stade Spiritain (s/d)
- empate sem placar conhecido — Aiglon du Lamentin Excelsior (Martinica) (s/d)
- empate sem placar conhecido — Aiglon du Lamentin Club Colonial (s/d)

### 1961/62

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1962/63

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1963/64

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1964/65

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1965/66

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1966/67

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1967/68

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1968/69

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1969/70

- o CS Vauclinois, o Stade Spiritain, o Eclair e o Olympique foram desclassificados no meio do campeonato; a tabela final tem só os 6 que ficaram, só com os pontos: a classificação é ela; a tabela depois de 15 rodadas ("Table after 15 rounds", com os 10) não entra
- só a tabela: a página da RSSSF não tem os jogos

### 1970/71

- 4 grupos de 11 clubes e o playoff dos campeões dos grupos; a página tem só os 4 ou 5 primeiros de cada grupo (só os pontos; os outros clubes só pelo nome, "other entrants") e os 6 jogos do playoff, com a tabela: a classificação é a tabela do playoff e depois os outros dos grupos, pelos pontos; a tabela do playoff conta 2 pontos por vitória e 1 por empate

### 1971/72

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1972/73

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1973/74

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1974/75

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1975/76

- só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1976/77

- dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos

### 1977/78

- dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos

### 1978/79

- dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos
- os dois jogos da final terminaram 1-1, e o jogo extra ("Playoff") também, decidido nos pênaltis (Renaissance 4-3)

### 1979/80

- dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos

### 1980/81

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1982

- a lista dá o RC Rivière-Pilote em "1982", sem saber se é 1981/82 ou 1982/83 ("[1981/82 or 1982/83?]"); a página tem só os participantes
- só o campeão (lista da RSSSF; a página martin82 tem só a lista dos participantes e diz "unclear whether season is 1981/82 or 1982/83"; a lista: "[1981/82 or 1982/83?]")

### 1983

- campeão desconhecido ("not known"): é a outra das duas temporadas de 1981/82 e 1982/83 (a de "1982" é do RC Rivière-Pilote); sem jogos e sem classificação; a Wikipédia fr e o ogol dão o RC Rivière-Pilote, que fica na observação (D-217 A)

### 1983/84

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1984/85

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1985/86

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1986/87

- campeão desconhecido ("not known"): sem jogos e sem classificação; a Wikipédia fr e o ogol dão o Excelsior, que fica na observação (D-217 A)

### 1987/88

- só a tabela depois de 25 das 26 rodadas, só com os jogos e os pontos, com posições empatadas sem número; a página: "NB: Excelsior won championship"
- só a tabela: a página da RSSSF não tem os jogos

### 1988/89

- só a tabela final, só com os jogos e os pontos
- só a tabela: a página da RSSSF não tem os jogos

### 1989/90

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1990/91

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1991/92

- a página tem só a 26ª rodada e a tabela final completa ("3 points for win, 2 for draw, 1 for loss")
- a linha do RC Arlésien ("7.RC Arlesian 26 10 4 10 25-34 50") soma 24 jogos em 26: é a linha da página que não fecha, e não um bônus de pontos; fica sem ajuste, com a nota (MTQ1-010)

### 1992/93

- só a tabela final completa (3-2-1); a linha do Espoir ("6.Espoirs 25 11 4 11") soma 26 jogos em 25, que fica na nota (MTQ1-010)
- só a tabela: a página da RSSSF não tem os jogos

### 1993/94

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1994/95

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1995/96

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1996/97

- o título da lista (Club Franciscain) é o da liga das Antilhas ("combined first level of Guadeloupe and Martinique"), com 6 clubes de Martinica e 6 de Guadalupe (Arsenal, Etoile, Racing, Red Star, Siroco e CS Bouillante); a liga local de Martinica foi a 2ª divisão ("Antilles Second Division Group 2") e fica de fora, como a 2ª divisão de Guadalupe
- a página não tem as rodadas 1, 7 e 13, tem só 2 jogos da 3ª e não tem o placar de 10 jogos adiados; a tabela final só tem os pontos: a classificação é ela; a pontuação 4-2-1 é presumida (a de Guadalupe e a da Martinica de 1999/00 a 2001/02)

### 1997/98

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1998/99

- só o campeão (lista da RSSSF, martinchamp.html): a RSSSF não tem os jogos desta temporada

### 1999/00

- a página não tem os placares das rodadas 13 e 14 ("[home win?]", "[draw?]") nem os de 2 jogos adiados; a tabela da página fecha com os jogos conhecidos e vem na ordem dos totais da France Football (entre colchetes, "[87]"): a classificação é a ordem da tabela

### 2000/01

- a página não tem a 22ª rodada ("missing") nem os placares de parte dos jogos (adiados, "ppd", ou sem resultado): são 158 dos 182 jogos; a tabela final é a do campeonato inteiro (26 jogos): a classificação é ela
- empate sem placar conhecido — RC Rivière-Pilote Assaut (s/d)
- vitória do visitante sem placar conhecido — RC Saint-Joseph Golden Star (Martinica) (s/d)

### 2001/02

- Rapid Club Lorrain x US Robert (2-0) foi anulado e jogado de novo (1-1); Stade Spiritain x US Ducos e Emulation x US Robert foram dados sem gols ("awarded 0-0 win"), como a tabela conta
- W.O./pontos para o mandante — Stade Spiritain 0-0 US Ducos (s/d): awarded 0-0 win to Stade, originally 0-0; data entre 19/10/2001 e 21/10/2001 (a página dá só o intervalo)
- não jogado — Rapid Club Lorrain US Robert (2001-10-28): annulled, originally 2-0
- W.O./pontos para o visitante — Emulation 0-0 US Robert (s/d): awarded 0-0 win to Robert, originally 1-0

### 2002/03

- New Club x Club Franciscain (1-2) foi anulado por jogadores irregulares e jogado de novo (0-1, 14 de maio)
- não jogado — New Club (Martinica) Club Franciscain (2002-09-08): originally 1-2, temporarily awarded 1-0 due to 2 ineligible players; to be replayed

### 2003/04

- Golden Star x Club Franciscain (1-3) e Santana x Club Colonial (0-0) foram anulados e jogados de novo; três jogos foram dados fora de campo ("awarded"), com o placar oficial na tabela
- a página dá o mesmo dia (25 de abril) ao jogo de novo de Golden Star x Club Franciscain e a US Robert x Club Franciscain: fica como a página
- não jogado — Golden Star (Martinica) Club Franciscain (2003-08-30): annulled; originally 1-3; to be replayed
- decidido fora de campo — US Robert Santana (Martinica) (2003-08-30): awarded 0-1; originally 1-1
- decidido fora de campo — Golden Star (Martinica) Club Péléen (2003-10-25): awarded 0-1; originally 0-0
- não jogado — Santana (Martinica) Club Colonial (2003-12-06): originally 0-0 but annulled due to ineligible player Colonial due to error LFM
- decidido fora de campo — US Robert Club Franciscain (2004-04-25): awarded 1-0; originally 2-4

### 2004/05

- sem ocorrências

### 2005/06

- a tabela da página tem os gols de 7 clubes diferentes da soma dos jogos, e ela mesma dá a soma entre colchetes ("goal records between square brackets based on reported results": RC Rivière-Pilote [61-21?], Aiglon [45-33?], RC Saint-Joseph [29-30?], Golden Star [27-29?], Eclair [21-41?], Silver Star [17-49?] e CS Vauclinois [18-67?]): os jogos fecham com os números entre colchetes
- tabela publicada x jogos — martin06:19: RC Rivière-Pilote tabela [26, 19, 4, 3, 62, 21] jogos [26, 19, 4, 3, 61, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — martin06:19: Aiglon du Lamentin tabela [26, 13, 6, 7, 45, 34] jogos [26, 13, 6, 7, 45, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — martin06:19: RC Saint-Joseph tabela [26, 10, 7, 9, 32, 30] jogos [26, 10, 7, 9, 29, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — martin06:19: Golden Star (Martinica) tabela [26, 9, 7, 10, 27, 30] jogos [26, 9, 7, 10, 27, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — martin06:19: Eclair (Martinica) tabela [26, 2, 13, 11, 23, 42] jogos [26, 2, 13, 11, 21, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — martin06:19: Silver Star tabela [26, 2, 7, 17, 17, 52] jogos [26, 2, 7, 17, 17, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — martin06:19: CS Vauclinois tabela [26, 1, 7, 18, 19, 68] jogos [26, 1, 7, 18, 18, 67] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- não jogado — Aiglon du Lamentin RC Rivière-Pilote (2006-03-19): annulled; originally 2-2, Aiglon fielded ineligible player

### 2006/07

- o Réveil Sportif tem 33-21 na tabela e 35-23 nos jogos; a página dá outros gols entre parênteses para 8 clubes ("differently reported goal records"), mas não para ele, e Assaut 2-2 Réveil Sportif é "[inferred; reported 2-1]": a diferença é da página
- tabela publicada x jogos — martin07:18: Réveil Sportif tabela [26, 12, 8, 6, 33, 21] jogos [26, 12, 8, 6, 35, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- abandonado/suspenso, sem valer — RC Saint-Joseph Réveil Sportif (s/d)
- abandonado/suspenso, sem valer — Club Péléen Good Luck (s/d): abandoned at 2-1

### 2007/08

- sem ocorrências

### 2008/09

- decidido fora de campo — Essor-Préchotain Réveil Sportif (2008-11-08): awarded 0-1; originally 4-1, Essor fielded ineligible player
- decidido fora de campo — Anses d'Arlet FC Réveil Sportif (2009-01-16): awarded 0-3; was abandoned at 0-3

### 2009/10

- Club Franciscain x Club Colonial (12/03/2010) foi abandonado com 2-4 e dado ao Club Colonial sem gols ("awarded 0-0 win"), como a tabela conta; a tabela não tira os 2 pontos do Club Franciscain pelo jogador irregular contra o mesmo Club Colonial (30/10/2009): fica a ordem da tabela
- corrigido — Club Franciscain x Club Colonial (2010-03-12): vitória dada ao Club Colonial ("awarded 0-0 win to Club Colonial"; abandonado com 2-4 aos 75'), como a tabela conta
- W.O./pontos para o visitante — Club Franciscain Club Colonial (2010-03-12): awarded 0-0 win to Club Colonial; abandoned at 2-4 in 75' after stone throw from crowd

### 2010/11

- sem ocorrências

### 2011/12

- mando pelo ogol (jogo 2025066) — Golden Lion x RC Rivière-Pilote (2011-10-22): a RSSSF dá o inverso

### 2012/13

- mando pelo ogol (jogo 2513148) — Good Luck x RC Rivière-Pilote (2012-11-04): a RSSSF dá o inverso
- mando pelo ogol (jogo 2513278) — Aiglon du Lamentin x Golden Star (Martinica) (2013-01-05): a RSSSF dá o inverso
- mando pelo ogol (jogo 2513237) — RC Rivière-Pilote x Good Luck (2013-03-21): a RSSSF dá o inverso
- decidido fora de campo — Essor-Préchotain Club Colonial (2013-02-23): awarded 0-3; abandoned after racial abuse towards referee

### 2013/14

- mando pelo ogol (jogo 3287557) — Golden Lion x US Marinoise (2013-09-28): a RSSSF dá o inverso
- mando pelo ogol (jogo 3287608) — US Robert x RC Rivière-Pilote (2013-12-04): a RSSSF dá o inverso
- mando pelo ogol (jogo 3287649) — US Marinoise x Golden Lion (2014-03-01): a RSSSF dá o inverso

### 2014/15

- decidido fora de campo — Golden Lion Club Colonial (2014-09-27): awarded 3-0; abandoned at 2-1 in 46’

### 2015/16

- decidido fora de campo — Good Luck Excelsior (Martinica) (2016-01-29): awarded 3-0; match was abandoned
- decidido fora de campo — Emulation US Marinoise (2016-02-27): awarded 3-0, originally 2-1

### 2016/17

- decidido fora de campo — New Star (Martinica) New Club (Martinica) (2016-12-10): awarded 3-0

### 2017/18

- sem ocorrências

### 2018/19

- decidido fora de campo — Samaritaine Club Franciscain (2018-11-30): awarded 0-3; abandoned at 0-1
- decidido fora de campo — RC Saint-Joseph Essor-Préchotain (2019-02-22): awarded 0-3; abandoned at 3-3

### 2019/20

- campeonato abandonado (pandemia de covid-19) depois de 15 rodadas, com o título dado à Samaritaine, como a lista: só a tabela da parada ("Table at abandonment")
- só a tabela: a página da RSSSF não tem os jogos

### 2020/21

- dois grupos de 8 e a fase final ("Compétition 6 MAJO") com os três primeiros de cada grupo, em turno único contra os do outro grupo; a página tem só as tabelas dos grupos e os 9 jogos da fase final: a classificação é a tabela da fase final e depois os dois grupos juntos, pelos pontos

### 2021/22

- dois grupos de 10 e o mata-mata do título ("Championship Playoff", com os três primeiros de cada grupo); a página tem só as tabelas dos grupos e os 5 jogos do mata-mata: a classificação vai pela fase alcançada e, dentro dela, pelos pontos dos grupos; a repescagem com a 2ª divisão fica de fora

### 2022/23

- dois grupos de 8 e depois a Poule Haute (os três primeiros de cada grupo, que levam os pontos da 1ª fase) e a Poule Basse (os outros 10, que levam os resultados entre eles da 1ª fase): a classificação é a ordem das tabelas da Poule Haute e da Poule Basse, com os números de todos os jogos
- decidido fora de campo — Assaut Good Luck (2023-04-29): awarded 3-0, Good Luck forfeited

### 2023/24

- Aiglon x RC Saint-Joseph (18/05/2024) foi abandonado com 0-1 aos 85'; a tabela da página conta o 0-1 ("under assumption result of abandoned match May 18 stood")
- corrigido — Aiglon du Lamentin x RC Saint-Joseph (2024-05-18): abandonado com 0-1 aos 85' ("result presumably to stand"); a tabela da página conta o 0-1 ("under assumption result of abandoned match May 18 stood")
- decidido fora de campo — Club Péléen RC Saint-Joseph (2023-09-23): awarded 3-0
- decidido fora de campo — RC Saint-Joseph Golden Star (Martinica) (2023-11-04): awarded 0-3
- decidido fora de campo — Samaritaine Golden Lion (2024-02-24): awarded 3-0

### 2024/25

- só a tabela: a página da RSSSF não tem os jogos

### 2025/26

- só a tabela: a página da RSSSF não tem os jogos

