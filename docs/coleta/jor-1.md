# Campeonato Jordaniano (1ª divisão) — coleta de dados

Gerado por `python coleta/jor-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/jor-1/pacote/`.

**Edições:** 74. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1944 a 2025/26, as edições da lista de
campeões da RSSSF; 2026/27, em andamento, fica de fora). Campeão: a lista da RSSSF (`jordchamp.html`); vice: o 2º da
tabela. Só o campeão de 1944 a 1966 e em 1992/93 e 1994/95 (nenhuma fonte confiável tem a tabela); 1944 com os quatro
participantes; 1993/94 com os dois primeiros (só jogos e pontos). Sem campeão: 1998 (abandonado), com a tabela do
abandono. Títulos: Al-Faisaly de Amman 35, Al-Wehdat 17, Al-Ahli de Amman 8, Al-Jazeera de Amman 3, Al-Ramtha 3, Al-Hussein de Irbid 3, Shabab Al-Ordon 2, Jordan Club 1, Amman 1.

**Fora do pacote:** a copa, a supercopa, o Shield (o "League Shield" de pré-temporada, 2001), a 2ª e a 3ª divisão; os
anos sem liga (1948, 1953, 1957, 1958, 1967 a 1969 e 2019/20).

**Fontes:** RSSSF (`data/coleta/jor-1/rsssf/`, pasta `tablesj/`: uma página por temporada, com a tabela; a tabela de
confrontos de 1980 a 1990; as rodadas com as datas e os autores de 1998 em diante); ogol (competição "liga-jordania",
jogos de 2017/18 em diante, `data/coleta/jor-1/ogol/` e `data/cache/ogol-jor-1/`); Wikipédia em inglês (artigos das
temporadas, com a tabela de 1970 em diante e, em parte, a matriz de resultados; os artigos dos clubes, em
`data/coleta/jor-1/wikipedia/`); Soccerway (pendências de fonte de 25/12/2026: a página de resultados de 2010/11, 2011/12
e 2012/13, que só mostra os ~103 últimos jogos de cada temporada; `coleta/jor-1/soccerway.py`,
`data/coleta/jor-1/soccerway/` e `data/cache/sw-jor-1/`): 103 jogos de 2010/11 (de 110); 2011/12, a data de 101 jogos e os 2 que a matriz da Wikipédia não tem; 2012/13, a data das rodadas 14 e 15 (11 jogos).

**Clubes:** 40, todos da Jordânia. Nome na grafia da Wikipédia em inglês, sem "SC"/"FC", com a cidade quando o nome
é também de um clube de outro país (Al-Faisaly de Amman, Al-Ahli de Amman, Al-Jazeera de Amman, Al-Arabi de Irbid,
Al-Hussein de Irbid...). Identidade pela regra D-29 a, pelos artigos dos clubes e pela RSSSF (motivos no
`coleta/jor-1/clubes_jor.py`): Al-Wehdat = Al-Deffatain (1986-1989); Al-Ahli = Koban Club (1944); Ittihad Al-Ramtha =
"Ramtha Union"; Al-Sarhan = Sama Al-Sarhan; Shabab Al-Ordon = Al-Qadisiya (decisão D-288, 30/12/2026); separados: Moghayer Al-Sarhan ≠
Al-Sarhan, Al-Hussein ≠ Shabab Al-Hussein, Al-Ramtha ≠ Ittihad Al-Ramtha.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora. Jogos: a
RSSSF (as rodadas, com a data, e a tabela de confrontos, sem a data, juntas: o mesmo mando e o mesmo placar é o mesmo
jogo; o resto da tabela de confrontos entra sem a data); o ogol em 2025/26 e para conferir; a matriz da Wikipédia em
2011/12 (sem jogos na RSSSF nem no ogol), com a data e a rodada do Soccerway onde ele tem o jogo; o Soccerway em 2010/11
(a RSSSF só tem a tabela). Intervalo de datas na página (regra D-228, 25/12/2026: "Round 1 [Apr 20-22]", "[Nov 8,9]"):
o jogo fica sem data, com "data entre ... (a página dá só o intervalo)" na observação (89 jogos: 1998 61, 1999 28). O desempate do título (1972, 1977, 1996/97, 2011/12) na fase
"Desempate do título". Correções com prova em `coleta/jor-1/explicacoes.py`. Classificação: a tabela final da RSSSF (a da
Wikipédia em 1996/97, quando a RSSSF só tem os pontos), com o campeão em cima; 2003/04 em fases (`parte2.py`). Pontos por
vitória tirados da tabela. Rebaixado: o marcado na tabela, o perdedor da "Relegation Playoff" da página (1976, 1988,
2010/11, 2013/14) e os de `explicacoes.REBAIXADO` (1996/97, a marca da RSSSF; 2005/06, o excluído), conferidos com a
temporada seguinte. Artilheiro (D-75): só quando duas fontes dão o mesmo jogador com os mesmos gols, entre a soma dos gols
com autor (95% dos gols e a temporada com todos os jogos), a lista "Topscorers" da RSSSF e o top_goalscorer da Wikipédia en.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares da
RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia; o Soccerway contra os jogos da RSSSF (2012/13) e da
matriz da Wikipédia (2011/12), no placar e na data.

**Edições sem jogos:** 33 (1944, 1945, 1946, 1947, 1949, 1950, 1951, 1952, 1954, 1955, 1956, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1970, 1971, 1973, 1974, 1975, 1976, 1978, 1979, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1997).

**Resumo:** 4121 jogos, 1836 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1944 | 4 | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1945 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1946 |  | 0 | 0 | 0 | nenhuma | Jordan Club | — |
| 1947 |  | 0 | 0 | 0 | nenhuma | Al-Ahli de Amman | — |
| 1949 |  | 0 | 0 | 0 | nenhuma | Al-Ahli de Amman | — |
| 1950 |  | 0 | 0 | 0 | nenhuma | Al-Ahli de Amman | — |
| 1951 |  | 0 | 0 | 0 | nenhuma | Al-Ahli de Amman | — |
| 1952 |  | 0 | 0 | 0 | nenhuma | Al-Jazeera de Amman | — |
| 1954 |  | 0 | 0 | 0 | nenhuma | Al-Ahli de Amman | — |
| 1955 |  | 0 | 0 | 0 | nenhuma | Al-Jazeera de Amman | — |
| 1956 |  | 0 | 0 | 0 | nenhuma | Al-Jazeera de Amman | — |
| 1959 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1960 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1961 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1962 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1963 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1964 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1965 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1966 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1970 | 6 | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | Al-Ahli de Amman |
| 1971 | 6 | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 1972 | 6 | 1 | 1 | 0 | RSSSF | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 1973 | 6 | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | Al-Ahli de Amman |
| 1974 | 6 | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 1975 | 6 | 0 | 0 | 0 | nenhuma | Al-Ahli de Amman | Al-Faisaly de Amman |
| 1976 | 6 | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | Al-Hussein de Irbid |
| 1977 | 6 | 1 | 3 | 0 | RSSSF | Al-Faisaly de Amman | Al-Jeel |
| 1978 | 6 | 0 | 0 | 0 | nenhuma | Al-Ahli de Amman | Al-Ramtha |
| 1979 | 8 | 0 | 0 | 0 | nenhuma | Al-Ahli de Amman | Al-Hussein de Irbid |
| 1980 | 10 | 90 | 199 | 0 | RSSSF | Al-Wehdat | Al-Ramtha |
| 1981 | 10 | 90 | 220 | 0 | RSSSF | Al-Ramtha | Al-Faisaly de Amman |
| 1982 | 10 | 90 | 205 | 0 | RSSSF | Al-Ramtha | Al-Wehdat |
| 1983 | 10 | 90 | 239 | 0 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 1984 | 12 | 132 | 261 | 0 | RSSSF | Amman | Al-Faisaly de Amman |
| 1985 | 12 | 132 | 304 | 0 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 1986 | 10 | 90 | 208 | 0 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 1987 | 10 | 90 | 181 | 0 | RSSSF | Al-Wehdat | Al-Ramtha |
| 1988 | 10 | 90 | 176 | 0 | RSSSF | Al-Faisaly de Amman | Al-Ramtha |
| 1989 | 10 | 90 | 209 | 0 | RSSSF | Al-Faisaly de Amman | Al-Ramtha |
| 1990 | 10 | 81 | 193 | 0 | RSSSF | Al-Faisaly de Amman | Al-Hussein de Irbid |
| 1991/92 | 10 | 0 | 0 | 0 | nenhuma | Al-Wehdat | Al-Faisaly de Amman |
| 1992/93 |  | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | — |
| 1993/94 | 2 | 0 | 0 | 0 | nenhuma | Al-Faisaly de Amman | Al-Ramtha |
| 1994/95 |  | 0 | 0 | 0 | nenhuma | Al-Wehdat | — |
| 1995/96 | 12 | 0 | 0 | 0 | nenhuma | Al-Wehdat | Al-Ramtha |
| 1996/97 | 10 | 1 | 2 | 2 | RSSSF | Al-Wehdat | Al-Faisaly de Amman |
| 1997 | 10 | 0 | 0 | 0 | nenhuma | Al-Wehdat | Al-Faisaly de Amman |
| 1998 | 10 | 64 | 168 | 0 | RSSSF | — | — |
| 1999 | 12 | 132 | 459 | 436 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 2000 | 10 | 90 | 304 | 299 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 2001 | 10 | 89 | 263 | 261 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 2002/03 | 10 | 90 | 291 | 285 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 2003/04 | 10 | 51 | 152 | 150 | RSSSF | Al-Faisaly de Amman | Al-Hussein de Irbid |
| 2004/05 | 10 | 90 | 288 | 281 | RSSSF | Al-Wehdat | Al-Hussein de Irbid |
| 2005/06 | 10 | 90 | 263 | 122 | RSSSF | Shabab Al-Ordon | Al-Faisaly de Amman |
| 2006/07 | 10 | 90 | 237 | 0 | RSSSF | Al-Wehdat | Al-Faisaly de Amman |
| 2007/08 | 10 | 90 | 267 | 0 | RSSSF | Al-Wehdat | Al-Faisaly de Amman |
| 2008/09 | 10 | 90 | 242 | 0 | RSSSF | Al-Wehdat | Shabab Al-Ordon |
| 2009/10 | 12 | 132 | 339 | 0 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 2010/11 | 11 | 103 | 271 | 0 | Soccerway | Al-Wehdat | Al-Faisaly de Amman |
| 2011/12 | 12 | 133 | 370 | 0 | Wikipédia | Al-Faisaly de Amman | Al-Ramtha |
| 2012/13 | 12 | 132 | 361 | 0 | RSSSF | Shabab Al-Ordon | Al-Wehdat |
| 2013/14 | 12 | 132 | 335 | 0 | RSSSF | Al-Wehdat | Al-Faisaly de Amman |
| 2014/15 | 12 | 132 | 261 | 0 | RSSSF | Al-Wehdat | Al-Jazeera de Amman |
| 2015/16 | 12 | 132 | 277 | 0 | RSSSF | Al-Wehdat | Al-Faisaly de Amman |
| 2016/17 | 12 | 132 | 295 | 0 | RSSSF | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 2017/18 | 12 | 132 | 327 | 0 | RSSSF | Al-Wehdat | Al-Jazeera de Amman |
| 2018/19 | 12 | 132 | 313 | 0 | RSSSF | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 2020/21 | 12 | 132 | 331 | 0 | RSSSF | Al-Wehdat | Al-Jazeera de Amman |
| 2021 | 12 | 132 | 337 | 0 | RSSSF | Al-Ramtha | Al-Wehdat |
| 2022 | 12 | 132 | 312 | 0 | RSSSF | Al-Faisaly de Amman | Al-Wehdat |
| 2023/24 | 12 | 132 | 334 | 0 | RSSSF | Al-Hussein de Irbid | Al-Faisaly de Amman |
| 2024/25 | 12 | 132 | 350 | 0 | ogol | Al-Hussein de Irbid | Al-Wehdat |
| 2025/26 | 10 | 135 | 372 | 0 | ogol | Al-Hussein de Irbid | Al-Faisaly de Amman |

## Conferência e observações, edição a edição

### 1944

- Formato: pontos corridos, 4 clubes (só a lista dos clubes e o campeão).
- Jogos: nenhuma.
- primeira temporada da liga (RSSSF: só os quatro participantes e o campeão).

### 1945

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1946

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1947

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1949

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1950

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1951

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1952

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1954

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1955

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1956

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1959

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1960

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1961

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1962

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1963

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1964

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1965

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1966

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1970

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1971

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1972

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.

### 1973

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1974

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1975

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1976

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1977

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Al-Ahli de Amman: 10 2-3-5 10-16 x 10 2-3-5 10-1.

### 1978

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1979

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1980

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 90 placares iguais, 0 diferentes.
- Artilheiro: Sahil Ghazawy (Al-Hussein de Irbid), 14 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1981

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 90 placares iguais, 0 diferentes.
- Artilheiro: Khalid Alzaabi (Al-Ramtha), 14 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1982

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Artilheiro: Munir Misbah (Al-Hussein de Irbid), 9 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1983

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Al-Hussein de Irbid: +2 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Ibrahim Sadiya (Amman), 13 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1984

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- os jogos da tabela de confrontos dão ao Al-Nasr 4-9-9, 27-34 e ao Ain Karem 6-7-9, 19-28, e a tabela da RSSSF, 5-8-9, 27-33 e 6-6-10, 18-28 (um dos jogos entre os dois, empatado na tabela de confrontos, vale vitória do Al-Nasr na tabela); sem outra fonte, ficam os jogos.
- 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Diferenças: tabela, Al-Nasr de Amman: RSSSF {'jogos': 22, 'vitorias': 5, 'empates': 8, 'derrotas': 9, 'gols_pro': 27, 'gols_contra': 33}, jogos {'jogos': 22, 'vitorias': 4, 'empates': 9, 'derrotas': 9, 'gols_pro': 27, 'gols_contra': 34}; tabela, Ain Karem: RSSSF {'jogos': 22, 'vitorias': 6, 'empates': 6, 'derrotas': 10, 'gols_pro': 18, 'gols_contra': 28}, jogos {'jogos': 22, 'vitorias': 6, 'empates': 7, 'derrotas': 9, 'gols_pro': 19, 'gols_contra': 28}.
- Artilheiro: Jamal Ibrahim (Al-Nasr de Amman), 12 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1985

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Artilheiro: Jamal Ibrahim (Al-Nasr de Amman), 15 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1986

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- título decidido num desempate entre o Al-Faisaly e o Al-Wehdat (os dois com 25 pontos), abandonado com 2-0 para o Al-Faisaly no 1º tempo (RSSSF: "abandoned after serious crowd disturbances"); o jogo fica fora (sem placar final); o Al-Wehdat, com saldo melhor, fica em 2º.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Artilheiro: Ratib Al-Dawood (Al-Ramtha), 12 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1987

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Artilheiro: Faiz Bidaiwi (Al-Ramtha), 9 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1988

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Artilheiro: Faiz Bidaiwi (Al-Ramtha), 10 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1989

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).

### 1990

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 81 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Artilheiro: Arif Hussain (Al-Hussein de Irbid), 11 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1991/92

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1992/93

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1993/94

- Formato: pontos corridos (só os dois primeiros, com os jogos e os pontos).
- Jogos: nenhuma.
- a RSSSF só tem os dois primeiros, com os jogos e os pontos (a tabela da Wikipédia, sem fonte, dá outra ordem: não entra).
- Artilheiro: Jeries Tadros (Al-Faisaly de Amman), 19 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 1994/95

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1995/96

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1996/97

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.
- o título decidido no desempate (Al-Wehdat 1-1 Al-Faisaly, 4-2 nos pênaltis); a tabela da RSSSF só tem os pontos: os números são os da tabela da Wikipédia, que bate com os pontos da RSSSF.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).

### 1997

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Al-Hussein de Irbid: +2 ponto(s) na tabela (RSSSF; punição ou bônus).

### 1998

- Formato: pontos corridos, 10 clubes (abandonada).
- Jogos: RSSSF.
- campeonato abandonado (RSSSF: "apparently abandoned"); a tabela no momento do abandono.
- a tabela da RSSSF dá 13 jogos ao Shabab Al-Hussein com 3-4-5 (12); os jogos dão 3-5-5; a Wikipédia, 12 jogos.
- 61 jogos sem data: a rodada da RSSSF dá só o intervalo de dias ("Round 1 [Apr 20-22]"; regra D-228, 25/12/2026: "data entre ..." na observação do jogo).
- sem campeão: campeonato abandonado (RSSSF: "apparently abandoned"); a classificação é a tabela no momento do abandono.
- Shabab Al-Ordon: -2 ponto(s) na tabela (RSSSF; punição ou bônus).
- Diferenças: tabela, Shabab Al-Hussein: RSSSF {'jogos': 13, 'vitorias': 3, 'empates': 4, 'derrotas': 5, 'gols_pro': 14, 'gols_contra': 22}, jogos {'jogos': 13, 'vitorias': 3, 'empates': 5, 'derrotas': 5, 'gols_pro': 14, 'gols_contra': 22}; tabela RSSSF x Wikipédia, Shabab Al-Hussein: 13 3-4-5 14-22 x 12 3-4-5 14-22.

### 1999

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 28 jogos sem data: a rodada da RSSSF dá só o intervalo de dias ("Round 1 [Apr 20-22]"; regra D-228, 25/12/2026: "data entre ..." na observação do jogo).
- 3 gol(s) com a grafia do jogador unificada no clube (D-313: Ayman Abou Habla -> Ayman Abou-Habla; Jamal Abou Abed -> Jamal Abou-Abed; Jamal Al-wahidi -> Jamal Al-Wahidi).
- Diferenças: tabela RSSSF x Wikipédia, Al-Ahli de Amman: 22 11-4-7 54-48 x 22 11-4-7 47-29.
- Artilheiro: Bassam Al-Khatib (Al-Ahli de Amman), 22 (lista de artilheiros da RSSSF e Wikipédia en (top_goalscorer) (D-324)).

### 2000

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Artilheiro: Jeries Tadros (Al-Faisaly de Amman), 23 (soma dos gols com autor (299 de 304) e lista de artilheiros da RSSSF (a mesma página dos jogos); Wikipédia en (top_goalscorer) dá 24 ("Jeris Tadrus"): o mesmo jogador, fica a soma, que cobre 95% (D-324, D-253)).

### 2001

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a página da RSSSF começa pelo "League Shield" de pré-temporada (fica fora); a liga é a "League Championship 2001".
- 1 gol(s) com a grafia do jogador unificada no clube (D-313: Abdullah Abou Zama'a -> Abdullah Abou-Zama'a).
- Artilheiro: Fadi Lafi (Al-Wehdat), 16 (soma dos gols com autor (261 de 263) e Wikipédia en (top_goalscorer) (D-324)).

### 2002/03

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- rodadas 1 a 4 (20 jogos) em julho de 2002: a página abre com a "Round 1 [Jul 12]", antes das rodadas de agosto de 2002 (antes, julho de 2003).
- 8 gol(s) com a grafia do jogador unificada no clube (D-313: Muayad Abu Koshk -> Muayad Abu-Koshk; Raafat Ali -> Ra'afat Ali; Raafat Hammad -> Ra'afat Hammad).

### 2003/04

- Formato: primeira fase, grupo do título.
- Jogos: RSSSF.
- fase preliminar em turno único (10 clubes), depois o grupo do título (os 4 primeiros) e o do rebaixamento (os 4 últimos; a RSSSF não tem os resultados: "relegated: Al-Jazeera and Al-Yarmouk").
- classificação: cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 1 gol(s) com a grafia do jogador unificada no clube (D-313: Bashar Bani-Yassine -> Bashar Bani Yassine).

### 2004/05

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 6 gol(s) com a grafia do jogador unificada no clube (D-313: Alaa Al-Moumny -> Ala'a Al-Moumny; Alaa Ibrahim -> Ala'a Ibrahim; Raafat Ali -> Ra'afat Ali).
- Artilheiro: Ala'a Ibrahim (Al-Wehdat), 14 (soma dos gols com autor (281 de 288) e Wikipédia en (top_goalscorer) (D-324)).

### 2005/06

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- 1 gol(s) com a grafia do jogador unificada no clube (D-313: Basam al Khateeb -> Basam Al Khateeb).

### 2006/07

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Al-Hussein de Irbid: 18 7-5-6 26-18 x 16 7-5-4 26-18.

### 2007/08

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2008/09

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 72 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Jazeera de Amman: 18 9-3-6 33-27 x 18 9-3-6 33-28; tabela RSSSF x Wikipédia, Al-Hussein de Irbid: 18 5-1-12 12-27 x 18 5-1-12 13-27.

### 2009/10

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2009-09-25 Al-Jazeera de Amman 0-1 Al-Yarmouk de Amman (Wikipédia 1-0); tabela RSSSF x Wikipédia, Al-Jazeera de Amman: 22 7-5-10 27-30 x 22 8-5-9 28-29; tabela RSSSF x Wikipédia, Al-Yarmouk de Amman: 22 5-7-10 21-29 x 22 4-7-11 20-30.

### 2010/11

- Formato: pontos corridos, 11 clubes (jogos incompletos).
- Jogos: Soccerway.
- o Al-Ahli de Amman desistiu no meio da temporada e os jogos dele foram anulados (RSSSF: "withdrew, all matches annulled"; o Soccerway não os tem); o Kfarsoum e o Al-Hussein de Irbid empataram em 10º e foram à repescagem (Kfarsoum 3-1, fora do pacote, como as outras repescagens).
- 103 jogos do Soccerway (a RSSSF só tem a tabela; a página do Soccerway só mostra os últimos jogos da temporada).
- faltam 7 jogos (os primeiros da temporada, que a página do Soccerway não mostra: Al-Arabi de Irbid x Shabab Al-Ordon, Al-Baqa'a x Al-Hussein de Irbid, Al-Jazeera de Amman x Al-Baqa'a, Al-Ramtha x Kfarsoum, Al-Yarmouk de Amman x Al-Hussein de Irbid, Mansheyat Bani Hasan x Al-Wehdat, Shabab Al-Ordon x Al-Ramtha); o que falta a cada clube na tabela da RSSSF cabe neles (nenhum clube passa da tabela).

### 2011/12

- Formato: pontos corridos, 12 clubes, com desempate do título.
- Jogos: Wikipédia.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos); a data e a rodada pelo Soccerway, onde ele tem o jogo.
- Shabab Al-Ordon x Al-Jalil: placar do Soccerway (3-1; a matriz da Wikipédia dá 1-1), com o qual a tabela da RSSSF fecha.
- 2 jogo(s) que a matriz da Wikipédia não tem, pelo Soccerway: Al-Jalil 5-1 Kfarsoum (2011-10-20); Al-Baqa'a 0-0 Al-Yarmouk de Amman (2011-10-20).
- Soccerway (a página só mostra os 103 últimos jogos): 99 jogos casados.
- Soccerway: 99 placares iguais, 0 diferentes.

### 2012/13

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Al-Wehdat x Shabab Al-Hussein (2012-11-26): mando do Soccerway (a RSSSF dá o Shabab Al-Hussein em casa nos dois jogos).
- rodadas 14 e 15: 11 jogos com a data do Soccerway (a RSSSF repete "[Jan 20]" em cada dia das rodadas 14 e 15 de 2012/13 (cada clube com dois jogos em 20/01/2013); o Soccerway, que dá a mesma data da RSSSF nos outros 92 jogos com data que as duas têm, põe a 14 de 20 a 22/01 e a 15 de 25 a 28/01).
- Soccerway (a página só mostra os 104 últimos jogos): 104 jogos casados; data igual à da RSSSF em 92, diferente em 0.
- Soccerway: 104 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2014/15

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Wikipédia: 130 placares iguais, 0 diferentes.

### 2015/16

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 2016/17

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 131 placares iguais, 0 diferentes.
- Wikipédia: 130 placares iguais, 2 diferentes.
- Diferenças: 2017-10-28 Shabab Al-Aqaba 1-1 Al-Yarmouk de Amman (Wikipédia 2-2); 2017-11-03 Shabab Al-Ordon 2-1 Al-Ahli de Amman (Wikipédia 1-2).

### 2018/19

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 110 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2021-01-16 Al-Ahli de Amman 2-5 Ma'an (Wikipédia 1-2).

### 2021

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 130 placares iguais, 0 diferentes.
- Wikipédia: 127 placares iguais, 3 diferentes.
- Diferenças: 2021-04-23 Shabab Al-Aqaba 1-2 Al-Salt (Wikipédia 0-2); 2021-08-21 Al-Hussein de Irbid 3-3 Al-Jazeera de Amman (Wikipédia 3-1); 2021-09-26 Al-Faisaly de Amman 0-1 Shabab Al-Aqaba (Wikipédia 3-1).

### 2022

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 131 placares iguais, 0 diferentes.
- Wikipédia: 130 placares iguais, 2 diferentes.
- Diferenças: 2024-08-22 Al-Wehdat 2-1 Ma'an (Wikipédia 2-0); 2025-04-18 Al-Wehdat 2-1 Al-Hussein de Irbid (Wikipédia 1-0).

### 2025/26

- Formato: pontos corridos, 10 clubes.
- Jogos: ogol.
- três turnos (27 rodadas): cada par joga três vezes, um dos clubes duas em casa; o ogol põe o Al-Baqa'a em dois jogos em 31/10/2025 (o da 9ª rodada, adiado, e o da 10ª): o da 9ª fica com a data do transfermarkt, 20/01/2026 (JOGO_CORRIGE).
- Shabab Al-Ordon x Al-Ahli de Amman (2025-09-02): corrigido: data do transfermarkt, calendário JO1L 2025 (data/cache/tm-jor-1/2025.html): 2:0 em 25/09/2025 (rodada 8); o ogol dá 02/09/2025.
- Al-Wehdat x Al-Baqa'a (2025-10-31): corrigido: data do transfermarkt, calendário JO1L 2025 (data/cache/tm-jor-1/2025.html): 4:2 em 20/01/2026 (rodada 9 adiada); o ogol dá 31/10/2025, o dia em que o Al-Baqa'a jogou a rodada 10 com o Al-Sarhan.
