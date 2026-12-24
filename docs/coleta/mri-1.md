# Campeonato Mauriciano (1ª divisão) — coleta de dados

Gerado por `python coleta/mri-1/importar.py`. Pacote em `data/coleta/mri-1/pacote/`.

**Edições:** 82, de 1935 a 2025/26, como a lista de campeões da RSSSF (`maurichamp.html`, "Number of Titles (81 of which 1 shared)") e as Wikipédias en, fr e pt, que dão os mesmos campeões: 80 com campeão (81 títulos: 1957 dividido entre o FC Dodo e os Faucons) e 2019/20 e 2020/21 sem campeão (abandonadas pela Covid-19 e anuladas). Temporadas: ano civil de 1935 a 1976; duas metades de 1976/77 a 1998/99; 2001 (nov/2000 a set/2001), 2002 e 2003; duas metades de 2003/04 a 2008/09; 2010 e 2011; duas metades de 2011/12 a 2022/23; 2024; 2024/25 e 2025/26. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12.

**Decisões do Guilherme (24/12, opção A em todas):** a era colonial entra (desde 1935, a mesma liga); 1957 com os dois campeões; 1970 ("no competition (other source: FC Dodo)") fica de fora; os rótulos da lista ("2001", "2024"); 2019/20 e 2020/21 sem campeão, com os jogos e a tabela da interrupção; 2000 e 2021/22 fora; a identidade dos clubes na reorganização de 2000 pela RSSSF (o Olympique de Moka separado do Sunrise Flacq United, o Curepipe Starlight do Curepipe SC); as seleções de base (Maurice Espoir, CTNFB) como clubes; 2007/08 sem os jogos do Olympique de Moka (resultados anulados); a RSSSF como base dos jogos e o ogol para conferir.

**Fora do pacote:** os anos sem competição (1940, 1941, 1943, 1952, 1956, 1960, 1969 e 1970), 2000, 2021/22 e a 2026/27 (em andamento); os play-offs de acesso entre clubes da 1ª e da 2ª divisão (1997/98, 2004/05, 2005/06 e 2014/15, como na moz-1); as copas, a 2ª divisão, o campeonato de Rodrigues e as ligas regionais.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1982/83 a 1996/97 só a tabela final ou o campeão, a 1ª fase de 1997/98 pela metade, a temporada inteira de 1998/99 em diante, menos 2011 e 2011/12, só com a tabela); ogol (Campeonato das Maurícias: os jogos de 2016/17 a 2025/26, sem a 2019/20, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, a de artilheiros do mesmo artigo e as tabelas dos artigos de temporada en e fr, 3ª fonte).

**Clubes:** o nome da lista de campeões da RSSSF ou o mais usado pelas páginas recentes; os que mudaram de nome são um só pela lista (Cadets Club = Hindu Cadets, Scouts Club = Muslim Scouts Club); os clubes refeitos na reorganização de 2000 ficam separados dos de antes. Regras em `coleta/mri-1/clubes_mri.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993/94). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1935 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Curepipe SC | sem jogos (só o campeão) |
| 1936 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Garrison (Maurício) | sem jogos (só o campeão) |
| 1937 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Garrison (Maurício) | sem jogos (só o campeão) |
| 1938 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1939 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1942 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1944 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1945 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1946 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1947 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Collège St. Esprit | sem jogos (só o campeão) |
| 1948 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1949 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Faucons | sem jogos (só o campeão) |
| 1950 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1951 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1953 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1954 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Faucons | sem jogos (só o campeão) |
| 1955 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Faucons | sem jogos (só o campeão) |
| 1957 | 2 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1958 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Faucons | sem jogos (só o campeão) |
| 1959 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1961 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1962 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Police Club de Port-Louis | sem jogos (só o campeão) |
| 1963 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club de Quatre Bornes | sem jogos (só o campeão) |
| 1964 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Police Club de Port-Louis | sem jogos (só o campeão) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Police Club de Port-Louis | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Dodo | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Police Club de Port-Louis | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Police Club de Port-Louis | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Cadets Club | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Scouts Club | sem jogos (só o campeão) |
| 1976/77 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Cadets Club | sem jogos (só o campeão) |
| 1977/78 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club de Quatre Bornes | sem jogos (só o campeão) |
| 1978/79 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Cadets Club | sem jogos (só o campeão) |
| 1979/80 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1980/81 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Police Club de Port-Louis | sem jogos (só o campeão) |
| 1981/82 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Police Club de Port-Louis | sem jogos (só o campeão) |
| 1982/83 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só a classificação incompleta) |
| 1983/84 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1984/85 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1985/86 | 2 | 1 (1) | 4 | 0 | 0 / 0 | Cadets Club | jogos incompletos (só o jogo da última rodada) |
| 1986/87 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sunrise Flacq United | sem jogos (só o campeão) |
| 1987/88 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só o campeão) |
| 1988/89 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Sunrise Flacq United | sem jogos (só a tabela final) |
| 1989/90 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sunrise Flacq United | sem jogos (só o campeão) |
| 1990/91 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Sunrise Flacq United | sem jogos (só a tabela final) |
| 1991/92 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sunrise Flacq United | sem jogos (só o campeão) |
| 1992/93 | 11 | 0 (0) | 0 | 0 | 0 / 0 | Fire Brigade SC | sem jogos (só a tabela final) |
| 1993/94 | 1 | 1 (1) | 4 | 4 | 0 / 0 | Fire Brigade SC | jogos incompletos (só o jogo decisivo) |
| 1994/95 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Sunrise Flacq United | sem jogos (só a tabela final) |
| 1995/96 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Sunrise Flacq United | sem jogos (só a tabela final) |
| 1996/97 | 11 | 0 (0) | 0 | 0 | 0 / 0 | Sunrise Flacq United | sem jogos (só a tabela final) |
| 1997/98 | 8 | 34 (34) | 94 | 0 | 0 / 0 | Scouts Club | jogos incompletos (a 1ª fase só com as rodadas 1 a 7 de 14) |
| 1998/99 | 9 | 72 (72) | 256 | 0 | 1 / 0 | Fire Brigade SC | pontos corridos |
| 2001 | 11 | 111 (111) | 393 | 0 | 1 / 1 | Olympique de Moka | pontos corridos |
| 2002 | 12 | 133 (133) | 402 | 0 | 0 / 1 | AS Port-Louis 2000 | pontos corridos |
| 2003 | 12 | 66 (66) | 196 | 0 | 0 / 1 | AS Port-Louis 2000 | pontos corridos |
| 2003/04 | 12 | 133 (133) | 401 | 0 | 1 / 0 | AS Port-Louis 2000 | pontos corridos |
| 2004/05 | 12 | 122 (122) | 372 | 0 | 2 / 0 | AS Port-Louis 2000 | pontos corridos + fase final |
| 2005/06 | 12 | 121 (121) | 307 | 0 | 1 / 1 | Pamplemousses SC | pontos corridos + fase final |
| 2006/07 | 12 | 132 (132) | 369 | 350 | 0 / 1 | Curepipe Starlight SC | pontos corridos |
| 2007/08 | 12 | 132 (132) | 291 | 289 | 1 / 0 | Curepipe Starlight SC | pontos corridos |
| 2008/09 | 11 | 110 (110) | 302 | 280 | 1 / 0 | Curepipe Starlight SC | pontos corridos |
| 2010 | 13 | 156 (156) | 475 | 437 | 1 / 0 | Pamplemousses SC | pontos corridos |
| 2011 | 12 | 0 (0) | 0 | 0 | 0 / 0 | AS Port-Louis 2000 | sem jogos (só a tabela final) |
| 2011/12 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Pamplemousses SC | sem jogos (só a tabela final) |
| 2012/13 | 10 | 91 (91) | 278 | 0 | 1 / 0 | Curepipe Starlight SC | pontos corridos |
| 2013/14 | 10 | 90 (90) | 299 | 0 | 1 / 0 | Cercle de Joachim | pontos corridos |
| 2014/15 | 10 | 182 (182) | 508 | 0 | 1 / 0 | Cercle de Joachim | pontos corridos |
| 2015/16 | 10 | 181 (181) | 504 | 0 | 1 / 0 | AS Port-Louis 2000 | pontos corridos |
| 2016/17 | 10 | 181 (181) | 526 | 0 | 1 / 0 | Pamplemousses SC | pontos corridos |
| 2017/18 | 10 | 135 (135) | 417 | 0 | 1 / 0 | Pamplemousses SC | pontos corridos |
| 2018/19 | 10 | 90 (90) | 250 | 0 | 1 / 0 | Pamplemousses SC | pontos corridos |
| 2019/20 | 10 | 64 (64) | 202 | 0 | 1 / 0 | — | temporada não terminada |
| 2020/21 | 10 | 64 (64) | 179 | 0 | 1 / 0 | — | temporada não terminada |
| 2022/23 | 10 | 90 (90) | 224 | 0 | 1 / 0 | Grande Rivière Sud Est Wanderers | pontos corridos |
| 2024 | 10 | 91 (91) | 278 | 0 | 1 / 0 | Cercle de Joachim | pontos corridos |
| 2024/25 | 10 | 93 (93) | 250 | 0 | 1 / 0 | Cercle de Joachim | pontos corridos |
| 2025/26 | 10 | 91 (91) | 277 | 0 | 1 / 0 | La Cure Waves | pontos corridos |

## Conferência e correções, edição a edição

### 1935

- sem ocorrências

### 1936

- sem ocorrências

### 1937

- sem ocorrências

### 1938

- sem ocorrências

### 1939

- sem ocorrências

### 1942

- sem ocorrências

### 1944

- sem ocorrências

### 1945

- sem ocorrências

### 1946

- sem ocorrências

### 1947

- sem ocorrências

### 1948

- sem ocorrências

### 1949

- sem ocorrências

### 1950

- sem ocorrências

### 1951

- sem ocorrências

### 1953

- sem ocorrências

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1957

- Título dividido entre o FC Dodo e os Faucons ("FC Dodo (Curepipe) and Faucons [shared]"; as Wikipédias en, fr e pt também dão os dois): o FC Dodo na coluna campeao e os Faucons na co_campeao, sem vice (D-07).

### 1958

- sem ocorrências

### 1959

- sem ocorrências

### 1961

- sem ocorrências

### 1962

- sem ocorrências

### 1963

- sem ocorrências

### 1964

- sem ocorrências

### 1965

- sem ocorrências

### 1966

- sem ocorrências

### 1967

- sem ocorrências

### 1968

- sem ocorrências

### 1971

- sem ocorrências

### 1972

- sem ocorrências

### 1973

- sem ocorrências

### 1974

- sem ocorrências

### 1975

- sem ocorrências

### 1976

- sem ocorrências

### 1976/77

- sem ocorrências

### 1977/78

- sem ocorrências

### 1978/79

- sem ocorrências

### 1979/80

- sem ocorrências

### 1980/81

- sem ocorrências

### 1981/82

- sem ocorrências

### 1982/83

- a RSSSF só traz a ordem e os pontos da tabela final ("assuming all clubs played 14 matches, 3 points are 'missing' from the above ranking")

### 1983/84

- sem ocorrências

### 1984/85

- sem ocorrências

### 1985/86

- jogos incompletos (só o jogo da última rodada)
- turno único; a página só traz o campeão ("Cadets Club (by 1 point ahead of Fire Brigade)") e o jogo da última rodada

### 1986/87

- sem ocorrências

### 1987/88

- sem ocorrências

### 1988/89

- sem ocorrências

### 1989/90

- sem ocorrências

### 1990/91

- sem ocorrências

### 1991/92

- sem ocorrências

### 1992/93

- sem ocorrências

### 1993/94

- jogos incompletos (só o jogo decisivo)
- a página só traz o campeão e o jogo decisivo (Fire Brigade 3-1 Maurice Espoir, 8 de maio)

### 1994/95

- a página só traz a tabela final da "WORLD Super League"; os pontos não fecham com as vitórias e os empates em nenhum sistema (o campeão tem 54 pontos com 12 vitórias e 2 empates): a classificação fica com os pontos da página

### 1995/96

- sem ocorrências

### 1996/97

- sem ocorrências

### 1997/98

- jogos incompletos (a 1ª fase só com as rodadas 1 a 7 de 14)
- a 1ª fase ("Miko" Super League) só traz as rodadas 1 a 7 de 14 e a tabela com os jogos e os pontos; os 4 primeiros jogaram a Super League (a classificação de cima); o play-off do rebaixamento (Faucon x Young Eagles, da 2ª divisão) fica de fora, como o acesso: o Faucon ficou na 1ª divisão

### 1998/99

- sem ocorrências

### 2001

- A RSSSF dá duas tabelas: a dos resultados conhecidos (linha 331), que fecha com os jogos, e a divulgada ("Reported Table", linha 345), que é a classificação e difere em 7 linhas. A página marca com "?" a alternativa de alguns placares, e quatro delas explicam quase tudo: Grand Port 3-0 US BBRH "[0-3?]" (a linha do US Beau-Bassin/Rose Hill fecha), Rivière du Rempart 3-1 Maurice Espoir "[1-3?]" (as linhas do AS Rivière du Rempart e do Maurice Espoir fecham), Quatre-Bornes 3-1 Black River "[3-0?]" (as linhas do AS Quatre-Bornes e do Black River FC fecham) e ASPL 2000 1-0 Maurice Espoir "[4-0?]" (a do AS Port-Louis 2000 fecha). Sem terceira fonte (a tabela da Wikipédia fr é a divulgada), os placares ficam os da página.
- a temporada de 2000 (marcada para março) foi adiada e jogada de novembro de 2000 a setembro de 2001; a RSSSF dá duas tabelas, a dos resultados conhecidos e a divulgada ("Reported Table"), que é a classificação; o Maurice Espoir (seleção sub-21) não foi rebaixado
- tabela publicada x jogos — mauri01:345: AS Port-Louis 2000 tabela [20, 14, 2, 4, 56, 20] jogos [20, 14, 2, 4, 53, 20] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mauri01:345: US Beau-Bassin/Rose Hill tabela [20, 14, 2, 4, 37, 21] jogos [20, 13, 2, 5, 34, 24] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mauri01:345: AS Quatre-Bornes tabela [20, 5, 6, 9, 29, 40] jogos [20, 5, 6, 9, 29, 41] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mauri01:345: Grand Port United tabela [20, 6, 3, 11, 21, 45] jogos [20, 7, 3, 10, 25, 43] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mauri01:345: AS Rivière du Rempart tabela [20, 4, 4, 12, 17, 68] jogos [20, 5, 4, 11, 19, 66] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mauri01:345: Black River FC tabela [20, 4, 3, 13, 24, 54] jogos [20, 4, 3, 13, 25, 54] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mauri01:345: Maurice Espoir tabela [20, 3, 4, 13, 13, 34] jogos [20, 2, 4, 14, 11, 33] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: AS Quatre-Bornes 3-1 Black River FC (2001-06-10, mauri01:281); com 3-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- abandonado/suspenso, sem valer — Olympique de Moka AS Rivière du Rempart (2001-01-21): abd at 1-0 in 53'

### 2002

- Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Faucon Flacq SC tem na tabela uma vitória e 2 gols a mais e um empate a menos que nos jogos, e o AS Rivière du Rempart uma vitória e 2 gols a menos e um empate a mais; nenhum placar trocado faz as duas linhas fecharem (os dois jogos entre eles são 0-1 e 0-0).
- tabela publicada x jogos — mauri02:16: Faucon Flacq SC tabela [22, 11, 7, 4, 39, 17] jogos [22, 10, 8, 4, 37, 17] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mauri02:16: AS Rivière du Rempart tabela [22, 10, 6, 6, 32, 22] jogos [22, 11, 5, 6, 34, 22] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- não jogado — Curepipe Starlight SC Olympique de Moka (2002-04-21): match finished 0-1

### 2003

- Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Grand Port United tem na tabela 1 gol pró e 3 gols contra a mais, e o AS Quatre-Bornes 1 gol pró e 3 contra a menos; a página também diz que o AS Port-Louis 2000 "are reported to have scored 28 goals" (26 na tabela e nos jogos). O Grand Port United x Savanne SC da 1ª rodada (4-3) foi anulado (o Grand Port escalou um suspenso) e não foi refeito: os dois têm 10 jogos na tabela.
- tabela publicada x jogos — mauri03:16: Grand Port United tabela [10, 3, 0, 7, 11, 20] jogos [10, 3, 0, 7, 10, 17] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mauri03:16: AS Quatre-Bornes tabela [11, 1, 2, 8, 10, 35] jogos [11, 1, 2, 8, 11, 38] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- abandonado/suspenso, sem valer — Grand Port United Savanne SC (2003-01-25): originally 4-3, annulled as Grand Port fielded a suspended player (Nicolas Cassy)
- decidido fora de campo — Grand Port United Olympique de Moka (2003-02-09): awarded 2-0; originally 6-0 but Moka fielded an ineligible player

### 2003/04

- abandonado/suspenso, sem valer — US Beau-Bassin/Rose Hill Faucon Flacq SC (2003-12-14): abandoned at 0-0(?) in 29' after referee was attacked by a Flacq official
- decidido fora de campo — AS Rivière du Rempart Faucon Flacq SC (2004-01-31): awarded 2-0(?) to Rivière du Rempart; originally 0-1

### 2004/05

- os 4 últimos da fase preliminar jogaram um play-off com 4 clubes da 2ª divisão (fora, como o acesso): o Arsenal Wanderers e o Grand Port United ficaram, o Sodnac Quatre-Bornes United e o AS Rivière du Rempart caíram
- decidido fora de campo — AS Rivière du Rempart Pamplemousses SC (2004-11-14): awarded 2-0; originally 1-6, Pamplemousses fielded ineligible (junior) player

### 2005/06

- Super League: a tabela marca com "[*14]" os clubes cujos gols não contam a 14ª rodada ("w/o goals rd 14"), e dois jogos dessa rodada só têm o vencedor ("lt"); o Pointe-aux-Sables Mates x US Beau-Bassin/Rose Hill da 14ª rodada não tem placar ("[draw?]") e fica de fora, como na tabela (13 jogos de cada um). Divergência que fica: o US Beau-Bassin/Rose Hill tem na tabela 1 gol pró e 1 contra a mais que nos jogos (sem terceira fonte: a Wikipédia fr só tem a fase preliminar).
- o Arsenal Wanderers, 12º da fase preliminar, caiu; os 9º, 10º e 11º jogaram um play-off com 3 clubes da 2ª divisão e o 8º da Super League (Faucon Flacq) um mata-mata com o 4º desse play-off (fora, como o acesso): todos ficaram na 1ª divisão
- tabela publicada x jogos — mauri06:165: US Beau-Bassin/Rose Hill tabela [13, 4, 2, 7, 16, 17] jogos [13, 4, 2, 7, 15, 16] — a Wikipédia traz [11, 5, 2, 4, 9, 12]
- W.O./pontos para o visitante — Savanne SC AS Port-Louis 2000 (2006-05-28): lt
- W.O./pontos para o visitante — Faucon Flacq SC AS Vacoas-Phoenix (2006-05-28): lt

### 2006/07

- Divergência que fica (sem terceira fonte; a tabela da Wikipédia fr é a da RSSSF): o Curepipe Starlight SC tem na tabela 1 gol pró e 1 contra a menos que nos jogos (48-16; os jogos dão 49-17).
- tabela publicada x jogos — mauri07:16: Curepipe Starlight SC tabela [22, 17, 3, 2, 48, 16] jogos [22, 17, 3, 2, 49, 17] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos

### 2007/08

- jogos do Olympique de Moka anulados: desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — AS Vacoas-Phoenix 4-1 Olympique de Moka (2007-10-05): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Pointe-aux-Sables Mates 3-0 Olympique de Moka (2007-10-12): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka 0-3 Savanne SC (2007-10-21): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Curepipe Starlight SC 3-0 Olympique de Moka (2007-10-28): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka 0-4 US Beau-Bassin/Rose Hill (2007-11-03): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Roche-Bois Bolton City 4-0 Olympique de Moka (2007-11-10): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka Petite Rivière Noire FC (2007-11-17): annulled; awarded 0-2, OM showed with 6 players; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka 0-2 Étoile de l'Ouest de Bambous (2007-11-23): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Pamplemousses SC 4-0 Olympique de Moka (2007-12-01): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka 1-2 AS Rivière du Rempart (2007-12-07): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka 0-6 AS Port-Louis 2000 (2007-12-15): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka 0-15 Pamplemousses SC (2008-01-26): annulled; desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Étoile de l'Ouest de Bambous Olympique de Moka (2008-02-03): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka Curepipe Starlight SC (2008-02-07): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — AS Rivière du Rempart Olympique de Moka (2008-02-10): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka Pointe-aux-Sables Mates (2008-02-21): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka Roche-Bois Bolton City (2008-04-02): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Olympique de Moka AS Vacoas-Phoenix (2008-04-09): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — US Beau-Bassin/Rose Hill Olympique de Moka (2008-04-27): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Savanne SC Olympique de Moka (2008-04-26): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — Petite Rivière Noire FC Olympique de Moka (2008-04-20): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)
- anulado — AS Port-Louis 2000 Olympique de Moka (2008-04-20): desistiu em 31/01/2008 e teve os resultados anulados ("withdrew Jan 31, 2008; results annulled"; campanha até ali: 12 jogos, 12 derrotas, 2-52)

### 2008/09

- decidido fora de campo — Curepipe Starlight SC Pointe-aux-Sables Mates (2009-01-25): awarded 0-2; originally 1-1,

### 2010

- ano civil; o CTNFB sub-19 ("CTNFB -19 ans", a seleção de base do Centre technique national François-Blaquart) jogou a liga
- decidido fora de campo — US Beau-Bassin/Rose Hill AS Rivière du Rempart (2010-09-17): awarded 0-2; abandoned at

### 2011

- sem ocorrências

### 2011/12

- sem ocorrências

### 2012/13

- abandonado/suspenso, sem valer — Pamplemousses SC Petite Rivière Noire FC (2013-02-22): abandoned at 0-0 at half-time due to unplayable pitch

### 2013/14

- sem ocorrências

### 2014/15

- o play-off de acesso e rebaixamento fica de fora ("all clubs remain at former level")
- abandonado/suspenso, sem valer — Cercle de Joachim AS Port-Louis 2000 (2014-12-21): abandoned in 24' due to bad weather
- decidido fora de campo — AS Port-Louis 2000 AS Rivière du Rempart (2015-01-04): awarded 3-0; originally 2-0
- decidido fora de campo — Pamplemousses SC La Cure Sylvester SC (2015-01-04): awarded 3-0; originally 1-3, La Cure Sylvester fielded ineligible players
- decidido fora de campo — AS Port-Louis 2000 Chamarel SC (2015-02-08): awarded 3-0, originally 2-2
- abandonado/suspenso, sem valer — Cercle de Joachim AS Rivière du Rempart (2015-05-31): abandoned at 0-0 in 5' due to bad weather

### 2015/16

- corrigido — Pamplemousses SC x Petite Rivière Noire FC (2015-11-22): abandonado com 5-0 aos 67' (o Petite Rivière Noire ficou com 6 jogadores), mas o resultado valeu ("result apparently stood"; a tabela conta o jogo nas linhas dos dois clubes)
- abandonado/suspenso, sem valer — Cercle de Joachim Pamplemousses SC (2015-12-17): abandoned at 0-0 in 79' due to bad weather conditions
- decidido fora de campo — Chamarel SC Grande Rivière Sud Est Wanderers (2016-04-30): awarded 0-3; originally 2-0, Chamarel fielded ineligible player
- decidido fora de campo — Grande Rivière Sud Est Wanderers AS Quatre-Bornes (2016-06-29): awarded 3-0, originally 1-2

### 2016/17

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Roche-Bois Bolton City x Petite Rivière Noire FC e AS Rivière du Rempart x Grande Rivière Sud Est Wanderers); fica o mando da RSSSF.
- Petite Rivière Noire FC x AS Rivière du Rempart (25/01/2017): RSSSF 1-1, ogol 3-0; fica o da RSSSF, que fecha com a tabela.
- ogol: 178 jogos casados (edição 102482 do ogol, 180 jogos)
- placar diferente no ogol — Petite Rivière Noire FC x AS Rivière du Rempart (2017-01-25): RSSSF 1-1, ogol 3-0; fica o da RSSSF
- abandonado/suspenso, sem valer — Pamplemousses SC Roche-Bois Bolton City (2017-05-31): abandoned at half-time due to incidents
- decidido fora de campo — Cercle de Joachim Grande Rivière Sud Est Wanderers (2017-05-11): awarded 3-0, originally 2-1

### 2017/18

- O ogol dá a data marcada dos jogos adiados (a RSSSF: "round 10 played after round 15", "round 12 played after round 15", "round 14 played after round 18") e o ano anterior em 5 jogos de 14/01/2018 ("2017-01-14"): casados pelo par de clubes e pelo placar (3º passo do outras_fontes); fica a data da RSSSF.
- ogol: 135 jogos casados (edição 125218 do ogol, 135 jogos)
- data diferente no ogol — Cercle de Joachim x Pamplemousses SC: RSSSF 2018-02-25, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Chebel Citizens SC x Roche-Bois Bolton City: RSSSF 2018-02-25, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Entente Boulet Rouge-Riche Mare Rovers x AS Quatre-Bornes: RSSSF 2018-02-25, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — La Cure Sylvester SC x AS Port-Louis 2000: RSSSF 2018-02-25, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Petite Rivière Noire FC x Savanne SC: RSSSF 2018-02-25, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Pamplemousses SC x Petite Rivière Noire FC: RSSSF 2018-01-14, ogol 2017-01-14; fica a da RSSSF
- data diferente no ogol — AS Quatre-Bornes x Savanne SC: RSSSF 2018-01-14, ogol 2017-01-14; fica a da RSSSF
- data diferente no ogol — La Cure Sylvester SC x Roche-Bois Bolton City: RSSSF 2018-01-14, ogol 2017-01-14; fica a da RSSSF
- data diferente no ogol — Chebel Citizens SC x Cercle de Joachim: RSSSF 2018-01-14, ogol 2017-01-14; fica a da RSSSF
- data diferente no ogol — AS Port-Louis 2000 x Entente Boulet Rouge-Riche Mare Rovers: RSSSF 2018-01-15, ogol 2017-01-14; fica a da RSSSF
- data diferente no ogol — Pamplemousses SC x Cercle de Joachim: RSSSF 2018-04-07, ogol 2017-12-10; fica a da RSSSF
- data diferente no ogol — Savanne SC x Petite Rivière Noire FC: RSSSF 2018-04-07, ogol 2017-12-10; fica a da RSSSF
- data diferente no ogol — Petite Rivière Noire FC x Cercle de Joachim: RSSSF 2018-01-10, ogol 2017-12-14; fica a da RSSSF
- data diferente no ogol — AS Port-Louis 2000 x AS Quatre-Bornes: RSSSF 2018-03-01, ogol 2018-01-24; fica a da RSSSF
- data diferente no ogol — Chebel Citizens SC x La Cure Sylvester SC: RSSSF 2018-04-06, ogol 2018-01-24; fica a da RSSSF
- data diferente no ogol — Cercle de Joachim x Savanne SC: RSSSF 2018-04-09, ogol 2018-01-24; fica a da RSSSF
- data diferente no ogol — Roche-Bois Bolton City x AS Port-Louis 2000: RSSSF 2018-04-14, ogol 2018-01-28; fica a da RSSSF
- data diferente no ogol — Entente Boulet Rouge-Riche Mare Rovers x Pamplemousses SC: RSSSF 2018-04-15, ogol 2018-01-28; fica a da RSSSF
- data diferente no ogol — AS Quatre-Bornes x Petite Rivière Noire FC: RSSSF 2018-04-15, ogol 2018-01-28; fica a da RSSSF
- data diferente no ogol — Chebel Citizens SC x Savanne SC: RSSSF 2018-04-15, ogol 2018-01-28; fica a da RSSSF
- data diferente no ogol — La Cure Sylvester SC x Cercle de Joachim: RSSSF 2018-04-15, ogol 2018-01-28; fica a da RSSSF
- data diferente no ogol — Petite Rivière Noire FC x La Cure Sylvester SC: RSSSF 2018-04-13, ogol 2018-02-04; fica a da RSSSF
- data diferente no ogol — AS Port-Louis 2000 x Cercle de Joachim: RSSSF 2018-04-11, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — AS Quatre-Bornes x Pamplemousses SC: RSSSF 2018-04-12, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Entente Boulet Rouge-Riche Mare Rovers x AS Port-Louis 2000: RSSSF 2018-03-29, ogol 2018-03-04; fica a da RSSSF
- decidido fora de campo — Roche-Bois Bolton City AS Quatre-Bornes (2018-05-06): awarded 3-0, originally 1-1; ASQB fielded suspended player

### 2018/19

- O ogol dá a data marcada dos jogos adiados (9 jogos, de 2 a 7 semanas antes da data da RSSSF): casados pelo par de clubes e pelo placar; fica a data da RSSSF.
- ogol: 90 jogos casados (edição 133459 do ogol, 90 jogos)
- data diferente no ogol — La Cure Sylvester SC x AS Port-Louis 2000: RSSSF 2019-02-07, ogol 2019-02-14; fica a da RSSSF
- data diferente no ogol — Cercle de Joachim x Petite Rivière Noire FC: RSSSF 2019-01-16, ogol 2018-12-07; fica a da RSSSF
- data diferente no ogol — AS Vacoas-Phoenix x Cercle de Joachim: RSSSF 2019-03-11, ogol 2019-02-14; fica a da RSSSF
- data diferente no ogol — Savanne SC x AS Rivière du Rempart: RSSSF 2019-03-11, ogol 2019-02-14; fica a da RSSSF
- data diferente no ogol — AS Quatre-Bornes x AS Vacoas-Phoenix: RSSSF 2019-03-24, ogol 2019-02-15; fica a da RSSSF
- data diferente no ogol — AS Port-Louis 2000 x Pamplemousses SC: RSSSF 2019-04-03, ogol 2019-02-15; fica a da RSSSF
- data diferente no ogol — Roche-Bois Bolton City x Petite Rivière Noire FC: RSSSF 2019-04-12, ogol 2019-02-15; fica a da RSSSF
- data diferente no ogol — AS Port-Louis 2000 x La Cure Sylvester SC: RSSSF 2019-04-14, ogol 2019-03-08; fica a da RSSSF
- data diferente no ogol — Pamplemousses SC x Petite Rivière Noire FC: RSSSF 2019-04-15, ogol 2019-03-08; fica a da RSSSF

### 2019/20

- temporada suspensa em 19/03/2020 pela pandemia de Covid-19, abandonada em 06/04 e anulada; a classificação é a tabela da interrupção

### 2020/21

- O ogol lista os 90 jogos da temporada: os 64 jogados (casados com a RSSSF) e 26 marcados "ANU" (anulados: não foram jogados, a temporada parou em 08/03/2021).
- temporada suspensa em 08/03/2021 pela pandemia de Covid-19, abandonada e declarada nula em 15/07 (sem campeão, sem acesso e sem rebaixamento); a classificação é a tabela da interrupção
- ogol: 64 jogos casados (edição 187174 do ogol, 90 jogos)
- decidido fora de campo — AS Port-Louis 2000 Pamplemousses SC (2020-11-28): awarded 3-0, originally 1-2; Pamplemousses fielded suspended player

### 2022/23

- ogol: 90 jogos casados (edição 186351 do ogol, 90 jogos)
- decidido fora de campo — Petite Rivière Noire FC Grande Rivière Sud Est Wanderers (2023-03-22): awarded 0-3; originally 1-3, Petite Rivière Noire fielded two suspended players
- decidido fora de campo — Entente Boulet Rouge-Riche Mare Rovers Grande Rivière Sud Est Wanderers (2023-03-05): awarded 0-3; originally 0-2

### 2024

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Savanne SC x AS Vacoas-Phoenix e AS Vacoas-Phoenix x Chebel Citizens SC); fica o mando da RSSSF.
- O ogol só tem 59 dos 91 jogos (de 10/02 a 15/06/2024).
- ogol: 57 jogos casados (edição 187173 do ogol, 59 jogos)
- abandonado/suspenso, sem valer — Pamplemousses SC Savanne SC (2024-05-12): abandoned in 10' due to unplayable pitch

### 2024/25

- O ogol dá 0-0 em 11 jogos de janeiro a março de 2025 que a RSSSF tem com outro placar (placar não preenchido no ogol) e o placar ao contrário, com o mesmo mando, em 5 jogos (abril e maio de 2025); fica o da RSSSF, que fecha com a tabela.
- ogol: 90 jogos casados (edição 192957 do ogol, 90 jogos)
- placar diferente no ogol — La Cure Waves x Pointe-aux-Sables Mates (2025-01-10): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Vacoas-Phoenix x Cercle de Joachim (2025-01-11): RSSSF 0-4, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Entente Boulet Rouge-Riche Mare Rovers x Grande Rivière Sud Est Wanderers (2025-01-12): RSSSF 3-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Port-Louis 2000 x Chebel Citizens SC (2025-01-12): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Petite Rivière Noire FC x Pamplemousses SC (2025-01-12): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Chebel Citizens SC x Pamplemousses SC (2025-01-19): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Grande Rivière Sud Est Wanderers x AS Port-Louis 2000 (2025-01-19): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Pointe-aux-Sables Mates x Entente Boulet Rouge-Riche Mare Rovers (2025-01-19): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — La Cure Waves x AS Vacoas-Phoenix (2025-01-19): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Grande Rivière Sud Est Wanderers x Chebel Citizens SC (2025-01-26): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Port-Louis 2000 x Petite Rivière Noire FC (2025-03-19): RSSSF 3-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Port-Louis 2000 x Cercle de Joachim (2025-04-09): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — AS Port-Louis 2000 x AS Vacoas-Phoenix (2025-05-12): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- data diferente no ogol — La Cure Waves x Grande Rivière Sud Est Wanderers: RSSSF 2025-05-24, ogol 2025-05-18; fica a da RSSSF
- data diferente no ogol — Petite Rivière Noire FC x AS Port-Louis 2000: RSSSF 2025-05-24, ogol 2025-05-18; fica a da RSSSF
- placar diferente no ogol — Entente Boulet Rouge-Riche Mare Rovers x Chebel Citizens SC (2025-05-25): RSSSF 1-3, ogol 3-1; fica o da RSSSF
- data diferente no ogol — Entente Boulet Rouge-Riche Mare Rovers x Chebel Citizens SC: RSSSF 2025-05-25, ogol 2025-05-18; fica a da RSSSF
- placar diferente no ogol — Pamplemousses SC x Cercle de Joachim (2025-05-24): RSSSF 1-2, ogol 2-1; fica o da RSSSF
- data diferente no ogol — Pamplemousses SC x Cercle de Joachim: RSSSF 2025-05-24, ogol 2025-05-18; fica a da RSSSF
- placar diferente no ogol — AS Vacoas-Phoenix x Pointe-aux-Sables Mates (2025-05-25): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- data diferente no ogol — AS Vacoas-Phoenix x Pointe-aux-Sables Mates: RSSSF 2025-05-25, ogol 2025-05-18; fica a da RSSSF
- abandonado/suspenso, sem valer — AS Port-Louis 2000 Petite Rivière Noire FC (2025-02-16): abandoned in 37' due to unplayable pitch
- abandonado/suspenso, sem valer — Cercle de Joachim Petite Rivière Noire FC (2025-05-06): abandoned due to weather conditions
- abandonado/suspenso, sem valer — Entente Boulet Rouge-Riche Mare Rovers Pointe-aux-Sables Mates (2025-05-07): abandoned due to weather conditions

### 2025/26

- ogol: 90 jogos casados (edição 212794 do ogol, 90 jogos)
- abandonado/suspenso, sem valer — Pamplemousses SC AS Vacoas-Phoenix (2025-11-07): abandoned at 4-0 in 38' due to rain

