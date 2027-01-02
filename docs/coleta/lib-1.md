# Campeonato Libanês (1ª divisão) — coleta de dados

Gerado por `python coleta/lib-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/lib-1/pacote/`.

**Edições:** 66. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1933/34 a 2025/26, as 64 edições com
campeão da lista da RSSSF, "Number of Wins (64)", a mesma contagem da Wikipédia, e 2000/01 e 2019/20 sem campeão). A
temporada é a da Wikipédia e do ogol, com dois anos (a RSSSF usa o ano final: 1934 é a 1933/34). Campeão: a lista da
RSSSF (`lebchamp.html`). Títulos: Al-Ansar de Beirute 16, Nejmeh 9, Al-Ahed 9, Homenetmen de Beirute 7, Al-Nahda de Beirute 5, Homenmen de Beirute 4, AUB 3, DPHB 3, Racing Beirut 3, Safa 3, Shabiba Mazraa 1, Tripoli SC 1. Os 3 títulos da AUB (1934/35, 1936/37, 1937/38) e 2 do Nejmeh (1972/73,
1974/75) que a RSSSF marca como "apparently unofficial" ficam oficiais (decisão do Guilherme), com a observação.

O que há em cada período:
- 1933/34: só a final (a Edmond Rubeiz Cup, em mata-mata: Nahda 7-1 DPHB, sem a data);
- 1934/35 a 1972/73: só o campeão (26 edições), menos 1962/63, com a tabela só com os jogos e os pontos (turno único);
- 1974/75: só a tabela "reported", com números que não fecham (a própria RSSSF avisa);
- 1987/88 a 2025/26: tabela e jogos. Com autores de gol em 1987/88 e de 1998/99 a 2007/08. Em fases: 1991/92 (dois
  grupos, final, 3º lugar e repescagem do rebaixamento), 2002/03, 2020/21 e 2021/22 (segunda fase com os pontos
  inteiros da primeira), 2022/23 a 2025/26 (com a metade dos pontos da primeira, arredondada para cima). 2010/11 e
  2011/12 com os jogos da matriz da Wikipédia, sem a data (a RSSSF só tem a tabela). 2025/26 com os jogos da fase
  regular do ogol (116 de 121) e a segunda fase só com as tabelas;
- sem campeão: 2000/01 (anulada pelo escândalo de manipulação de resultados: os 132 jogos e a tabela "revogada") e
  2019/20 (parada pelos protestos depois de 3 rodadas e cancelada pela covid-19: os 15 jogos e a tabela do abandono).

**Fora do pacote:** os anos sem campeonato (1939/40, 1949/50, 1951/52, 1952/53, 1957/58 a 1959/60, 1961/62, 1963/64,
1965/66, 1967/68, 1970/71, 1971/72, 1973/74, 1975/76 a 1986/87 pela guerra civil e 1988/89, cancelada); as copas (FA
Cup, Federation Cup, Viceroy Cup, Prime Cup, Elite Cup, Challenge Cup, Super Cup, Beirut Cup); a 2ª e a 3ª divisão; o
National Solidarity Tournament de 2026; 2026/27, em andamento.

**Fontes:** RSSSF (`data/coleta/lib-1/rsssf/`, pasta `tablesl/`: as 40 páginas de temporada que a lista de campeões
liga, com a tabela e as rodadas com as datas); ogol (competição "liga-libano", id 826; jogos em 2009/10, 2015/16, 2017/18, 2018/19, 2019/20, 2020/21, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26, das 66 edições do escopo; `data/coleta/lib-1/ogol/`
e `data/cache/ogol-lib-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões; os artigos das temporadas
de 1974/75 e de 1987/88 em diante, com a tabela e, em 2009/10, 2010/11, 2011/12 e 2020/21, a matriz de resultados; os
artigos dos clubes, em `data/coleta/lib-1/wikipedia/clubes/`).

**Clubes:** 42, todos do Líbano. Nome na grafia da Wikipédia em inglês, sem "SC"/"FC"/"Club", com a cidade quando o
nome já é de um clube de outro país ou é um nome árabe comum (Al-Ansar de Beirute, Al-Nahda de Beirute, Al-Tadamon de
Tiro, de Beirute e de Trípoli (Líbano), Al-Ahli de Saida, de Sarba e de Nabatieh, Al-Rayyan de Sarafand, Al-Salam de
Tiro, Al-Shaala de Tiro, Al-Shabab Al-Arabi de Beirute, Homenetmen de Beirute, Homenmen de Beirute). Identidade pela
regra D-29 a (motivos no `coleta/lib-1/clubes_lib.py`): Tripoli SC = Olympic Beirut = Al-Majd (troca de nome em 2001;
levado de Beirute para Trípoli em 2005, um clube só com o nome e a cidade de época na observação, D-318); Sagesse =
Al-Hikma = Cercle de la Sagesse; Shabab Al-Bourj = Al-Irshad (troca de nome em 2017; a confirmar); Shabab Baalbek =
Al-Nabi Sheet = Bekaa SC; Jwaya = Bint Jbeil; Shabiba Mazraa = a "Jeunesse sportive" de 1962/63 (a confirmar);
separados: Salam Zgharta ≠ Salam Achrafieh
(a vaga comprada em 1971), Homenetmen ≠ Homenmen, os três Al-Tadamon, os quatro Al-Ahli, Al-Bourj ≠ Shabab Al-Bourj.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (1987/88, os de quem desistiu; 1989/90, os do Riyada Wal Adab; 2021/22, os do Shabab Al-Bourj na fase do
título) ficam de fora; os 6 jogos manipulados de 2000/01 ficam com a derrota por 0-2 dada aos dois clubes (no placar,
0-2 ao mandante; o placar de campo e os autores na observação). Jogos: a RSSSF; a matriz da Wikipédia em 2010/11 e
2011/12; o ogol em 2025/26 (com três correções que fecham a tabela da RSSSF). O mando: o da lista da RSSSF (ela às vezes
põe o mesmo clube na frente nos dois jogos do par; onde a matriz da Wikipédia tem os dois jogos, o mando sai dela).
Correções com prova em `coleta/lib-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas
temporadas em fases, o grupo do título, os do meio e o grupo do rebaixamento. Pontos por vitória tirados da tabela (2
até 1993/94, 3 de 1994/95 em diante). Rebaixado: o marcado na tabela (e o perdedor da repescagem em 1991/92 e
1992/93), conferido contra a temporada seguinte (quem caiu e voltou depois fica com a marca e a nota, D-319). Artilheiro
só com duas fontes (D-75): o que a página da RSSSF publica (15 temporadas, `explicacoes.ARTILHEIRO_RSSSF`); sem ele, a
soma dos gols com autor quando ao menos 95% dos gols têm autor (2004/05); as duas conferidas com a Wikipédia en. Grafias
do mesmo autor no mesmo clube e temporada juntas (acento, caixa, apóstrofo, hífen; "Eerol" = Erol McPharlane).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e contra a matriz da Wikipédia.

**Edições sem jogos:** 27 (1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1940/41, 1941/42, 1942/43, 1943/44, 1944/45, 1945/46, 1946/47, 1947/48, 1948/49, 1950/51, 1953/54, 1954/55, 1955/56, 1956/57, 1960/61, 1962/63, 1964/65, 1966/67, 1968/69, 1969/70, 1972/73, 1974/75).

**Resumo:** 5119 jogos, 3008 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1933/34 | 2 | 1 | 8 | 0 | RSSSF | Al-Nahda de Beirute | DPHB |
| 1934/35 |  | 0 | 0 | 0 | nenhuma | AUB | — |
| 1935/36 |  | 0 | 0 | 0 | nenhuma | DPHB | — |
| 1936/37 |  | 0 | 0 | 0 | nenhuma | AUB | — |
| 1937/38 |  | 0 | 0 | 0 | nenhuma | AUB | — |
| 1938/39 |  | 0 | 0 | 0 | nenhuma | DPHB | — |
| 1940/41 |  | 0 | 0 | 0 | nenhuma | DPHB | — |
| 1941/42 |  | 0 | 0 | 0 | nenhuma | Al-Nahda de Beirute | — |
| 1942/43 |  | 0 | 0 | 0 | nenhuma | Al-Nahda de Beirute | — |
| 1943/44 |  | 0 | 0 | 0 | nenhuma | Homenetmen de Beirute | — |
| 1944/45 |  | 0 | 0 | 0 | nenhuma | Homenmen de Beirute | — |
| 1945/46 |  | 0 | 0 | 0 | nenhuma | Homenetmen de Beirute | — |
| 1946/47 |  | 0 | 0 | 0 | nenhuma | Al-Nahda de Beirute | — |
| 1947/48 |  | 0 | 0 | 0 | nenhuma | Homenetmen de Beirute | — |
| 1948/49 |  | 0 | 0 | 0 | nenhuma | Al-Nahda de Beirute | — |
| 1950/51 |  | 0 | 0 | 0 | nenhuma | Homenetmen de Beirute | — |
| 1953/54 |  | 0 | 0 | 0 | nenhuma | Homenmen de Beirute | — |
| 1954/55 |  | 0 | 0 | 0 | nenhuma | Homenetmen de Beirute | — |
| 1955/56 |  | 0 | 0 | 0 | nenhuma | Racing Beirut | — |
| 1956/57 |  | 0 | 0 | 0 | nenhuma | Homenmen de Beirute | — |
| 1960/61 |  | 0 | 0 | 0 | nenhuma | Homenmen de Beirute | — |
| 1962/63 | 8 | 0 | 0 | 0 | nenhuma | Homenetmen de Beirute | Racing Beirut |
| 1964/65 |  | 0 | 0 | 0 | nenhuma | Racing Beirut | — |
| 1966/67 |  | 0 | 0 | 0 | nenhuma | Shabiba Mazraa | — |
| 1968/69 |  | 0 | 0 | 0 | nenhuma | Homenetmen de Beirute | — |
| 1969/70 |  | 0 | 0 | 0 | nenhuma | Racing Beirut | — |
| 1972/73 |  | 0 | 0 | 0 | nenhuma | Nejmeh | — |
| 1974/75 | 12 | 0 | 0 | 0 | nenhuma | Nejmeh | Al-Ansar de Beirute |
| 1987/88 | 6 | 21 | 53 | 32 | RSSSF | Al-Ansar de Beirute | Riyada Wal Adab |
| 1989/90 | 7 | 42 | 101 | 0 | RSSSF | Al-Ansar de Beirute | Nejmeh |
| 1990/91 | 14 | 182 | 504 | 0 | RSSSF | Al-Ansar de Beirute | Safa |
| 1991/92 | 20 | 186 | 467 | 0 | RSSSF | Al-Ansar de Beirute | Al-Tadamon de Beirute |
| 1992/93 | 17 | 274 | 667 | 0 | RSSSF | Al-Ansar de Beirute | Safa |
| 1993/94 | 14 | 182 | 354 | 0 | RSSSF | Al-Ansar de Beirute | Safa |
| 1994/95 | 14 | 182 | 427 | 0 | RSSSF | Al-Ansar de Beirute | Nejmeh |
| 1995/96 | 14 | 182 | 465 | 0 | RSSSF | Al-Ansar de Beirute | Safa |
| 1996/97 | 14 | 182 | 445 | 0 | RSSSF | Al-Ansar de Beirute | Nejmeh |
| 1997/98 | 14 | 161 | 384 | 0 | RSSSF | Al-Ansar de Beirute | Nejmeh |
| 1998/99 | 12 | 132 | 321 | 321 | RSSSF | Al-Ansar de Beirute | Safa |
| 1999/00 | 12 | 132 | 331 | 326 | RSSSF | Nejmeh | Al-Ansar de Beirute |
| 2000/01 | 12 | 132 | 405 | 392 | RSSSF | — | — |
| 2001/02 | 14 | 182 | 525 | 525 | RSSSF | Nejmeh | Sagesse |
| 2002/03 | 12 | 144 | 400 | 140 | RSSSF | Tripoli SC | Nejmeh |
| 2003/04 | 12 | 132 | 379 | 379 | RSSSF | Nejmeh | Al-Ahed |
| 2004/05 | 11 | 110 | 292 | 287 | RSSSF | Nejmeh | Al-Ansar de Beirute |
| 2005/06 | 10 | 90 | 249 | 240 | RSSSF | Al-Ansar de Beirute | Nejmeh |
| 2006/07 | 12 | 132 | 378 | 189 | RSSSF | Al-Ansar de Beirute | Safa |
| 2007/08 | 12 | 132 | 347 | 177 | RSSSF | Al-Ahed | Nejmeh |
| 2008/09 | 11 | 110 | 288 | 0 | RSSSF | Nejmeh | Al-Ahed |
| 2009/10 | 12 | 132 | 340 | 0 | RSSSF | Al-Ahed | Nejmeh |
| 2010/11 | 12 | 132 | 326 | 0 | Wikipédia | Al-Ahed | Safa |
| 2011/12 | 12 | 123 | 323 | 0 | Wikipédia | Safa | Nejmeh |
| 2012/13 | 12 | 132 | 445 | 0 | RSSSF | Safa | Nejmeh |
| 2013/14 | 12 | 132 | 381 | 0 | RSSSF | Nejmeh | Safa |
| 2014/15 | 12 | 132 | 330 | 0 | RSSSF | Al-Ahed | Al-Ansar de Beirute |
| 2015/16 | 12 | 132 | 376 | 0 | RSSSF | Safa | Al-Ahed |
| 2016/17 | 12 | 132 | 367 | 0 | RSSSF | Al-Ahed | Salam Zgharta |
| 2017/18 | 12 | 132 | 335 | 0 | RSSSF | Al-Ahed | Nejmeh |
| 2018/19 | 12 | 132 | 315 | 0 | RSSSF | Al-Ahed | Al-Ansar de Beirute |
| 2019/20 | 12 | 15 | 37 | 0 | RSSSF | — | — |
| 2020/21 | 12 | 96 | 211 | 0 | RSSSF | Al-Ansar de Beirute | Nejmeh |
| 2021/22 | 12 | 116 | 273 | 0 | RSSSF | Al-Ahed | Al-Ansar de Beirute |
| 2022/23 | 12 | 126 | 307 | 0 | RSSSF | Al-Ahed | Nejmeh |
| 2023/24 | 12 | 156 | 369 | 0 | RSSSF | Nejmeh | Al-Ansar de Beirute |
| 2024/25 | 12 | 156 | 430 | 0 | RSSSF | Al-Ansar de Beirute | Safa |
| 2025/26 | 12 | 120 | 292 | 0 | ogol | Al-Ansar de Beirute | Nejmeh |

## Conferência e observações, edição a edição

### 1933/34

- Formato: mata-mata (Edmond Rubeiz Cup; só a final é conhecida).
- Jogos: RSSSF.
- primeira edição, a Edmond Rubeiz Cup, em mata-mata (RSSSF: "top level championship contested in knock-out format for the Edmund Rubeiz Cup"; a Wikipédia: "began in May 1934 as the Edmond Rubeiz Cup"); só a final é conhecida, sem a data.

### 1934/35

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.
- a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026).

### 1935/36

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1936/37

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.
- a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026).

### 1937/38

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.
- a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026).

### 1938/39

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1940/41

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1941/42

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1942/43

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1943/44

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1944/45

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1945/46

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1946/47

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1947/48

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1948/49

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1950/51

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1953/54

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1954/55

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1955/56

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1956/57

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1960/61

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1962/63

- Formato: pontos corridos, 8 clubes (só os jogos e os pontos da tabela final).
- Jogos: nenhuma.
- a RSSSF só tem os jogos e os pontos de cada clube (2 pontos por vitória; fonte: o jornal Le Jour de 19/04/1963); "the F.L.F.A. committee decided to base the championship on a single round robin".

### 1964/65

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1966/67

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1968/69

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1969/70

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.

### 1972/73

- Formato: só o campeão (sem a tabela nem os jogos).
- Jogos: nenhuma.
- a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026).

### 1974/75

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF só tem a tabela "reported" (a publicada na época), sem os jogos.
- a própria RSSSF avisa que os números da tabela "reported" não fecham: "10 more losses than wins; goal record of bottom-2 clubes cannot be correct (more losses than goals conceded) unless numerous matches were awarded 0-0 losses against them"; fica a tabela como publicada.
- a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026).

### 1987/88

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- primeira temporada depois de 13 anos de guerra, toda jogada em 1988 (de abril a outubro); o Nejmeh e o Tadamon Beirut desistiram no 1º turno e todos os jogos deles foram anulados; o Safa e o Shabiba Mazraa desistiram no 2º turno e só os jogos do 1º turno valeram; Safa, Salam Zgharta, Shabab Al-Sahel e Shabiba Mazraa perderam 4 pontos por brigas da torcida (RSSSF).
- Safa: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Salam Zgharta: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Shabab Al-Sahel: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Shabiba Mazraa: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Fouad Saad (Al-Ansar de Beirute), 6.

### 1989/90

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- nominalmente 1989/90, mas jogada toda em 1990 (RSSSF); o Riyada Wal Adab desistiu depois da 3ª rodada e os jogos dele foram anulados.

### 1990/91

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Al-Tadamon de Beirute: 26 8-10-8 32-29 x 26 7-10-9 31-30; tabela RSSSF x Wikipédia, Al-Arz: 26 7-7-12 29-47 x 26 8-7-11 30-46.
- Artilheiro: Fadi Alloush (Al-Ansar de Beirute), 32.

### 1991/92

- Formato: primeira fase (2 grupos), disputa do 3º lugar em ida e volta, repescagem do rebaixamento em ida e volta, final em ida e volta.
- Jogos: RSSSF.
- Al-Istiklal: -4 ponto(s) nas tabelas da RSSSF (punição).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois os eliminados nos grupos, pelos pontos (por jogo só entre grupos de tamanhos diferentes), pelo saldo e pelos gols pró (D-263); os números são os dos grupos (sem o mata-mata).
- Artilheiro: Walid Dahrouj (Safa), 20.

### 1992/93

- Formato: pontos corridos, 17 clubes, com desempate do rebaixamento (jogo e jogo extra).
- Jogos: RSSSF.
- o Salam Zgharta e o Harakat Al-Shabab empataram em 12º (30 pontos): repescagem do rebaixamento em jogo único (0-0) e jogo extra (Salam 1-0 na prorrogação); o Harakat caiu. O Homenetmen perdeu 4 pontos por não comparecer à 8ª rodada.
- Homenetmen de Beirute: -4 ponto(s) na tabela (RSSSF; punição ou bônus).

### 1993/94

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Artilheiro: Mahmoud Hammoud (Nejmeh), 15.

### 1994/95

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.

### 1995/96

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: 7ª rodada: a data do Safa 1-2 Al-Ansar, jogado depois da rodada (2 a 4/11), vem escrita "[Dce 13]" e era lida como autor do jogo de cima: é 13/12/1995.
- Diferenças: tabela RSSSF x Wikipédia, Al-Bourj: 26 11-10-5 28-23 x 25 11-9-5 28-23; tabela RSSSF x Wikipédia, Sagesse: 26 6-14-6 32-31 x 25 6-13-6 32-31.
- Artilheiro: Assaf Khalifa (Nejmeh), 18.

### 1996/97

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Artilheiro: Peter Prospar (Al-Ansar de Beirute), 22.

### 1997/98

- Formato: pontos corridos, 14 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF dá as datas no formato dd/mm e não tem as datas das rodadas 19, 22 e 23 nem os jogos das rodadas 24 a 26.
- Al-Ansar de Beirute: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- correção na página da RSSSF: 17ª rodada: a página dá 13/12 ao Akha'a Al-Ahli 2-1 Safa, entre os jogos de 11 e 12/02 e antes da 18ª rodada (28/02); em 13/12/1997 (11ª rodada) os dois jogaram outros jogos (Borj 0-0 Akha'a Al-Ahli e Tadamon 2-0 Safa): é 13/02/1998.

### 1998/99

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Al-Bourj: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- correção na página da RSSSF: a tabela final da RSSSF dá ao Al-Ahli de Saida 5 vitórias, 6 empates e 10 derrotas (21, para 22 jogos); os 22 jogos da página dão 5-7-10, que fecham os 22 pontos (5x3+7), e a tabela da Wikipédia também dá 5-7-10.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 4 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada); 9 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Haytham Zein (Al-Tadamon de Tiro), 15.

### 1999/00

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: autores com aspas duplas no lugar do apóstrofo do minuto ("(47\")"): o 47º minuto.
- correção na página da RSSSF: autores com o parêntese dos minutos sem fechar ("(56'; 68' -"): os dois gols do Didier Tanboura.
- correção na página da RSSSF: 5ª rodada: a linha dos autores de Salam 1-2 Ansar não fecha o colchete, e a leitura engolia o jogo seguinte (Akha'a Al-Ahli 0-1 Tadamon); com o colchete a temporada tem os 132 jogos e a tabela fecha.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada); 6 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Saheb Abbas (Salam Zgharta), 14; Toninho Santos (Al-Ansar de Beirute), 14.

### 2000/01

- Formato: pontos corridos, 12 clubes (anulada).
- Jogos: RSSSF.
- os jogos da temporada inteira e a tabela "revogada" da RSSSF ("Revoked Final Table"); os 6 jogos manipulados ficaram com a derrota por 0-2 dada aos dois clubes; a federação primeiro anulou os jogos dos 7 clubes envolvidos (a tabela oficial provisória, só com Ansar, Nejmeh, Sagesse, Racing e Homenetmen, deu o título ao Ansar) e em outubro de 2001 cancelou o campeonato: sem campeão, sem rebaixamento, e dois clubes subiram (Bourj e Ahed).
- sem campeão: temporada anulada pelo escândalo de manipulação de resultados (RSSSF: "withheld", "Season annulled"; Wikipédia: "Abandoned"): o título foi dado primeiro ao Tadamon, depois ao Nejmeh e ao Ansar, e em outubro de 2001 a federação cancelou o campeonato (sem campeão, sem rebaixamento); a classificação é a tabela revogada da RSSSF (a de todos os jogos).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 3 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Erol McPharlane (Nejmeh), 21.

### 2001/02

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada); 7 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Mahmoud Majid (Shabab Al-Sahel), 24.

### 2002/03

- Formato: primeira fase em turno e returno (12 clubes), segunda fase em dois grupos (título, 4 clubes; rebaixamento, 4) em turno único, com os pontos da primeira.
- Jogos: RSSSF.
- sem artilheiro (D-75, 30/12/2026): a RSSSF dá Ahmed Itani (Al-Ahed) com 16 e a Wikipédia en (lista dos artilheiros e artigo da temporada) dá Sílvio (Olympic Beirut) com 18; a soma dos gols com autor cobre só 140 dos 400 gols.
- Al-Bourj: -6 ponto(s) na tabela da RSSSF (punição).
- classificação: o grupo do título (1º ao 4º), os da fase regular que não jogaram a segunda fase (5º ao 8º), o grupo do rebaixamento (9º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- correção na página da RSSSF: 14ª rodada: o Olympic 3-0 Bourj abandonado aos 77 minutos (o Bourj abandonou o campo e perdeu 6 pontos) vale com o placar de campo ("result stood"); a página o marca "awd" sem o placar dado, e o jogo não era lido; com ele a tabela da fase regular fecha (Olympic Beirut 22 jogos, 39-12; Bourj 22 jogos, 21-46).

### 2003/04

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: 1ª rodada: a linha dos autores de Homenetmen 1-1 Safa não fecha o colchete, e a leitura engolia a data seguinte ([Oct 26]): os jogos de 26/10 ficavam com a data de 25/10.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada); 15 a uma letra, a letra trocada (fica a mais usada).
- Diferenças: tabela RSSSF x Wikipédia, Homenmen de Beirute: 22 6-3-13 16-37 x 22 4-4-14 31-54; tabela RSSSF x Wikipédia, Homenetmen de Beirute: 22 4-4-14 31-54 x 22 6-3-13 16-37.
- Artilheiro: Mohamed Qassas (Nejmeh), 21.

### 2004/05

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- Al-Akha'a Al-Ahli: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 4 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada); 7 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Mohamed Qassas (Nejmeh), 19.

### 2005/06

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 3 a uma letra, a letra trocada (fica a mais usada).
- Diferenças: tabela RSSSF x Wikipédia, Nejmeh: 18 13-2-3 45-16 x 18 14-2-2 46-14; tabela RSSSF x Wikipédia, Al-Ahed: 18 8-3-7 37-19 x 18 8-3-7 39-17; tabela RSSSF x Wikipédia, Salam Zgharta: 18 6-5-7 19-29 x 18 5-5-8 17-30.
- Artilheiro: Ali Nassereddine (Nejmeh), 17.

### 2006/07

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Salam Zgharta: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Mohammad Ghaddar (Nejmeh), 15.

### 2007/08

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: 1ª rodada: a linha dos autores de Sahel 0-5 Nijmeh fecha com parêntese no lugar do colchete, e a leitura engolia a data seguinte ([Oct 21]): os jogos de 21/10 ficavam com a data de 20/10.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada).
- Diferenças: tabela RSSSF x Wikipédia, Safa: 22 10-5-7 31-30 x 22 10-5-7 31-29; tabela RSSSF x Wikipédia, Shabab Al-Bourj: 22 4-4-14 25-36 x 22 4-4-14 24-36.
- Artilheiro: Mohammad Ghaddar (Nejmeh), 22.

### 2008/09

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: a tabela final da RSSSF dá ao Safa 13 vitórias e 3 empates com 40 pontos (seriam 42); os jogos da página dão 12-4-4, que fecham os 40 pontos, e a tabela da Wikipédia também dá 12-4-4.
- correção na página da RSSSF: a tabela final da RSSSF dá ao Al-Ansar 9 vitórias e 7 empates com 36 pontos (seriam 34); os jogos da página dão 10-6-4, que fecham os 36 pontos, e a tabela da Wikipédia também dá 10-6-4.

### 2009/10

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 125 placares iguais, 7 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.
- Diferenças: 2009-10-13 Al-Mabarra 0-1 Al-Ahed (ogol 1-2); 2010-01-03 Al-Ansar de Beirute 1-0 Al-Mabarra (ogol 1-1); 2010-02-28 Al-Ahli de Saida 1-1 Shabab Al-Sahel (ogol 2-1); 2010-03-14 Al-Mabarra 1-1 Al-Ansar de Beirute (ogol 0-1); 2010-03-20 Al-Ansar de Beirute 2-0 Shabab Al-Sahel (ogol 2-2); 2010-04-02 Al-Ahed 2-1 Al-Mabarra (ogol 1-0); 2010-05-08 Shabab Al-Ghazieh 0-1 Safa (ogol 1-2).

### 2010/11

- Formato: pontos corridos, 12 clubes.
- Jogos: Wikipédia.
- a RSSSF só tem a tabela; os jogos vêm da matriz de resultados da Wikipédia, sem a data.
- os jogos da matriz da Wikipédia fecham a tabela da RSSSF, menos 1 gol: a RSSSF dá ao Safa 37 gols pró e ao Shabab Al-Ghazieh 36 contra; a matriz, com o Safa 3-0 Shabab Al-Ghazieh, dá 38 e 37 (a tabela da Wikipédia também dá 38 e 37); sem terceira fonte, fica a matriz.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data.
- Diferenças: tabela, Safa: RSSSF {'jogos': 22, 'vitorias': 14, 'empates': 3, 'derrotas': 5, 'gols_pro': 37, 'gols_contra': 21}, jogos {'jogos': 22, 'vitorias': 14, 'empates': 3, 'derrotas': 5, 'gols_pro': 38, 'gols_contra': 21}; tabela, Shabab Al-Ghazieh: RSSSF {'jogos': 22, 'vitorias': 5, 'empates': 5, 'derrotas': 12, 'gols_pro': 17, 'gols_contra': 36}, jogos {'jogos': 22, 'vitorias': 5, 'empates': 5, 'derrotas': 12, 'gols_pro': 17, 'gols_contra': 37}; tabela RSSSF x Wikipédia, Safa: 22 14-3-5 37-21 x 22 14-3-5 38-21; tabela RSSSF x Wikipédia, Shabab Al-Ghazieh: 22 5-5-12 17-36 x 22 5-5-12 17-37.

### 2011/12

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: Wikipédia.
- a RSSSF só tem a tabela; os jogos vêm da matriz de resultados da Wikipédia, sem a data.
- a matriz da Wikipédia tem 123 dos 132 jogos (sem a data); a tabela da Wikipédia difere da da RSSSF em 8 clubes, nos gols e, no Al-Ansar, nas vitórias e derrotas; os 9 jogos que faltam não são conhecidos.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data.
- Diferenças: tabela RSSSF x Wikipédia, Al-Ahed: 22 14-6-2 41-17 x 22 14-6-2 40-17; tabela RSSSF x Wikipédia, Al-Ansar de Beirute: 22 12-5-5 35-24 x 22 13-5-4 38-18; tabela RSSSF x Wikipédia, Al-Akha'a Al-Ahli: 22 8-4-10 29-33 x 22 8-4-10 28-32; tabela RSSSF x Wikipédia, Shabab Al-Sahel: 22 7-6-9 23-27 x 22 7-6-9 25-26; tabela RSSSF x Wikipédia, Tripoli SC: 22 5-9-8 27-27 x 22 5-9-8 26-26; tabela RSSSF x Wikipédia, Racing Beirut: 22 5-8-9 18-24 x 22 5-8-9 18-25; tabela RSSSF x Wikipédia, Al-Mabarra: 22 3-4-15 21-42 x 22 3-4-15 21-44; tabela RSSSF x Wikipédia, Al-Ahli de Saida: 22 2-4-16 19-53 x 22 2-4-16 18-53.

### 2012/13

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: 12ª rodada: a segunda data da rodada vem escrita "[Feb 910]" (depois de [Feb 9]) e era lida como autor do jogo de cima: os 4 jogos ficavam com 09/02; é 10/02/2013.

### 2013/14

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: o Ansar 1-1 Racing Beirut tem a nota "[later awarded 0-2?]", com a interrogação; a tabela final da RSSSF conta o 1-1 (Racing 11-5-6, 38-31; Ansar 7-9-6, 28-23; com o 0-2 seriam 12-4-6 e 7-8-7) e a da Wikipédia também conta o empate (Ansar 7-9-6): fica o placar de campo, com a nota.
- Diferenças: tabela RSSSF x Wikipédia, Safa: 22 11-8-3 42-23 x 22 10-9-3 42-23; tabela RSSSF x Wikipédia, Al-Ansar de Beirute: 22 7-9-6 28-23 x 22 7-9-6 27-23; tabela RSSSF x Wikipédia, Al-Ijtimai: 22 2-4-16 26-49 x 22 2-4-16 26-48.

### 2014/15

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 2015/16

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Shabab Baalbek: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- ogol: 131 placares iguais, 0 diferentes.

### 2016/17

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Safa: 22 8-6-8 32-32 x 22 8-7-7 32-32; tabela RSSSF x Wikipédia, Al-Akha'a Al-Ahli: 22 9-2-11 35-37 x 22 9-2-11 34-36; tabela RSSSF x Wikipédia, Shabab Al-Sahel: 22 7-4-11 21-23 x 22 7-4-11 20-22.

### 2017/18

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.

### 2018/19

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.

### 2019/20

- Formato: pontos corridos, 12 clubes (abandonada).
- Jogos: RSSSF.
- a liga parou em 21/01/2020 pelos protestos, depois de 3 rodadas, e foi cancelada em 28/05/2020 pela covid-19, com todos os resultados anulados; ficam os 15 jogos e a tabela do abandono.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- sem campeão: temporada parada em 21/01/2020 pelos protestos e cancelada em 28/05/2020 pela covid-19, com todos os resultados anulados (RSSSF: "abandoned"; Wikipédia: "Abandoned"); a classificação é a tabela no momento do abandono.
- ogol: 15 placares iguais, 0 diferentes.

### 2020/21

- Formato: primeira fase em turno único (12 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 6) em turno único, com os pontos da primeira.
- Jogos: RSSSF.
- a matriz da Wikipédia dá Al-Tadamon de Tiro 0-3 Safa (01/11/2020); a RSSSF dá 0-2, que fecha a tabela dela: fica o 0-2.
- classificação: o grupo do título (1º ao 6º), o grupo do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 96 placares iguais, 0 diferentes.
- Wikipédia: 55 placares iguais, 1 diferentes.
- Diferenças: 2020-11-01 Al-Tadamon de Tiro 0-2 Safa (Wikipédia 0-3).

### 2021/22

- Formato: primeira fase em turno único (12 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 6) em turno único, com os pontos da primeira.
- Jogos: RSSSF.
- Nejmeh: -6 ponto(s) na tabela da RSSSF (punição).
- classificação: o grupo do título (1º ao 6º), o grupo do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- correção na página da RSSSF: grupo do rebaixamento, 12ª rodada: a nota do Safa 0-0 Hikma abandonado pela chuva continua na linha de baixo, ao lado da data seguinte, e o jogo ficava fora; o resultado foi mantido ("result apparently stood"), e com ele a tabela do grupo fecha (Sagesse e Safa com 21 jogos).
- ogol: 114 placares iguais, 0 diferentes.

### 2022/23

- Formato: primeira fase em turno único (12 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 6) em turno e returno, com a metade dos pontos da primeira (arredondada para cima).
- Jogos: RSSSF.
- classificação: o grupo do título, o grupo do rebaixamento; os números são os da temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos.
- ogol: 125 placares iguais, 0 diferentes.

### 2023/24

- Formato: primeira fase em turno único (12 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 6) em três turnos, com a metade dos pontos da primeira (arredondada para cima).
- Jogos: RSSSF.
- classificação: o grupo do título, o grupo do rebaixamento; os números são os da temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos.
- ogol: 139 placares iguais, 5 diferentes.
- Diferenças: 2023-12-16 Nejmeh 1-0 Al-Ahli de Nabatieh (ogol 0-0); 2023-12-10 Tripoli SC 1-0 Sagesse (ogol 0-0); 2024-05-16 Racing Beirut 1-5 Al-Ahed (ogol 5-1); 2024-03-23 Shabab Al-Sahel 0-1 Sagesse (ogol 1-2); 2024-04-12 Al-Ahli de Nabatieh 2-0 Sagesse (ogol 0-0).

### 2024/25

- Formato: primeira fase em turno único (12 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 6) em três turnos, com a metade dos pontos da primeira (arredondada para cima).
- Jogos: RSSSF.
- classificação: o grupo do título, o grupo do rebaixamento; os números são os da temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos.
- ogol: 131 placares iguais, 1 diferentes.
- Diferenças: 2025-07-02 Sagesse 0-2 Al-Ansar de Beirute (ogol 2-0).

### 2025/26

- Formato: primeira fase em turno e returno (12 clubes), segunda fase em dois grupos (título, 4 clubes; rebaixamento, 3) em turno e returno, com a metade dos pontos da primeira (arredondada para cima).
- Jogos: ogol.
- a RSSSF e a Wikipédia só têm as tabelas; os jogos da fase regular vêm do ogol (116 com placar dos 121) e, os 4 adiados das rodadas 5 e 6 que o ogol não tem, de outras fontes (explicacoes.JOGOS_EXTRA, 30/12/2026: Racing Beirut 1-6 Safa e Shabab Al-Sahel 1-1 Al-Ansar em 02/12/2025, Safa 1-0 Shabab Al-Sahel e Al-Ansar 4-1 Al-Bourj em 30/12/2025, os placares que a tabela da RSSSF pede); fica de fora o Racing Beirut x Al-Mabarra de 11/06/2026, sem placar no ogol ("ANU"; pela tabela da RSSSF, Al-Mabarra 1-0, sem fonte). O Al-Bourj desistiu em janeiro de 2026, depois de 11 jogos (RSSSF: "Withdrew"; os jogos que faltavam foram cancelados). A liga parou de março a maio de 2026 pelos ataques israelenses e acabou em julho; a segunda fase fica só com as tabelas.
- Al-Tadamon de Tiro 1-0 Jwaya (2026-02-27), no ogol: corrigido: o ogol dá Al-Tadamon de Tiro 1-0 Jwaya; a tabela da RSSSF dá ao Jwaya 11-5-5 e 31-14 e ao Tadamon 3-8-10 e 12-26 (o ogol, 10-5-6 e 30-15; 4-8-9 e 13-25): o placar está invertido, 0-1.
- Riyadi Al-Abbassieh 3-0 Shabab Al-Sahel (2026-06-24), no ogol: corrigido: o ogol põe o Riyadi Al-Abbassieh como mandante nos dois jogos do par (0-0 em 13/12/2025 e 3-0 em 24/06/2026); a tabela da RSSSF dá ao Riyadi 5-5-11 e 16-30 (o ogol, 6-5-10 e 19-27): o 3-0 foi do Shabab Al-Sahel, em casa.
- Al-Mabarra 4-2 Sagesse (2026-06-25), no ogol: corrigido: o ogol põe o Al-Mabarra como mandante nos dois jogos do par (2-1 em 14/12/2025 e 4-2 em 25/06/2026); a tabela da RSSSF dá ao Sagesse 9-3-9 e 29-27 (o ogol, 8-3-10 e 27-29): o 4-2 foi do Sagesse, em casa.
- Al-Tadamon de Tiro 0-0 Sagesse (2026-12-09), no ogol: corrigido: o ogol põe este jogo da 10ª rodada (os outros são de 19 a 21/12/2025) em 09/12/2026, depois do fim da temporada (julho de 2026): a data não é conhecida.
- fase regular: 120 dos 121 jogos; a tabela da RSSSF confere com os jogos nos 10 clubes que têm todos (Al-Ansar de Beirute, Nejmeh, Al-Ahed, Jwaya, Safa, Sagesse, Shabab Al-Sahel, Riyadi Al-Abbassieh, Al-Tadamon de Tiro, Al-Bourj).
- a segunda fase fica sem os jogos (a RSSSF, a Wikipédia e o ogol só têm as tabelas finais dos grupos).
- classificação: o grupo do título, os da fase regular que não jogaram a segunda fase, o grupo do rebaixamento e quem desistiu; os números são os da temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos.
- Diferenças: Primeira fase: 120 jogos para 121 esperados.
