# Campeonato de Trinidad e Tobago (`tri-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/tri-1/pacote/`, do código `coleta/tri-1/` e do relatório `docs/coleta/tri-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 113, de 1908 a 2025/26; 90 sem jogos.
- **Jogos:** 2577 (2564 com placar); **gols:** 8303; **gols com autor:** 267 (3%); **cartões:** 0.
- **Clubes:** 60; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 112 edições; **tabelas publicadas guardadas para conferência:** 335 linhas.
- **No banco:** ainda não; **último commit do pacote:** 95bc8581.
- **Observação da competição:** Port of Spain Football League (1908-1973), National League (1974-1995), Semi-Professional League (1996-1998) e Professional League / TT Premier League (1999-2025/26), como a contagem de títulos da RSSSF (112). Ficam fora a Tobago League, a Second League e as ligas locais.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Trinidad e Tobago (tri-1), como a lista de campeões da RSSSF (tablest/trinchamp.html, "Number of
Titles": 112). Escopo decidido em 02/12/2026 (ok do Guilherme):

- Port of Spain Football League (1908 a 1973): a liga da capital antes da liga nacional, que a RSSSF soma na contagem de
  títulos de Trinidad e Tobago (o Defence Force chega a 29 com ela);
- National League (1974 a 1995), Semi-Professional League (1996 a 1998), Professional League (1999 a 2019/20) e TT Premier
  Football League (desde 2023, TRI1-011); 1971 (não terminado) sem campeão;
- 1982 e 1983: o campeão da National League, a liga da federação (Defence Force; D-41 B, 09/12/2026), e não o ASL Sports da
  TTPSL rival que a lista da RSSSF põe: o ASL Sports fica na observação (o campeão vem de explicacoes.CAMPEOES_OUTRAS_FONTES);
- ficam fora a Tobago League (regional), a Second League e as ligas locais (Eddie Hart, Fyzabad, Mayaro).

Fontes: a página de temporada da RSSSF (casada pelo título "Trinidad and Tobago <temporada>"; a de 2003 se chama 2003/04).
Até 2003 a liga vem no alto da página, sem título próprio; de 2004 em diante, na seção "Professional League" (o último título
antes do primeiro jogo: os de cima são o índice). O trecho vai até as copas, a 2ª divisão ou Tobago.
```

**Edições:** 113, uma por título, como a contagem de títulos da RSSSF (`trinchamp.html`, 112). Escopo decidido em 02/12/2026: a Port of Spain Football League (1908-1973), a liga da capital antes da liga nacional, que a RSSSF soma na contagem de Trinidad e Tobago (o Defence Force chega a 29 títulos com ela); a National League (1974-1995), a Semi-Professional League (1996-1998) e a Professional League / TT Premier League (1999-2025/26); em 1982 e 1983 o campeão da liga profissional rival (ASL Sports), como a lista; 1971 (não terminado) sem campeão. Ficam fora a Tobago League (regional), a Second League e as ligas locais.

**Fontes:** RSSSF (`data/coleta/tri-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/tri-1/clubes_tri.py`. Pela regra do plano (mudança de cidade = outro clube), North East Stars (Sangre Grande) e AC Port of Spain ficam separados (a RSSSF os soma); Regiment = Defence Force. Homônimos com a cidade: Everton, Nemesis e Queen's Park "de Port of Spain".

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2003, 2006, 2008.
- **Edições sem tabela para conferir** (92): 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2011/12.
- **Edições com menos jogos que o esperado:** 2003 (176 de 180), 2005 (78 de 93), 2007 (151 de 150).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1910s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1930s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 131 | 95% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1041 | 100% | 0% | 100% | 0% | 0% | 0% | 8% | 0.0 |
| 2010s | 10 | 899 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 506 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1908: 6 clubes
- 1909: 7 clubes
- 1910: 8 clubes
- 1911: 4 clubes
- 1912 a 1930: 0 clubes
- 1931: 8 clubes
- 1932 a 1947: 0 clubes
- 1948: 9 clubes
- 1949 a 1997: 0 clubes
- 1998: 12 clubes
- 1999 a 2002: 8 clubes
- 2003: 10 clubes
- 2004: 8 clubes
- 2005: 7 clubes
- 2006 a 2008: 10 clubes
- 2009 a 2010/11: 11 clubes
- 2011/12 a 2012/13: 8 clubes
- 2013/14 a 2014/15: 9 clubes
- 2015/16 a 2018: 10 clubes
- 2019/20: 11 clubes
- 2023: 12 clubes
- 2023/24: 11 clubes
- 2024/25 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1908 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1908 a 1973: Port of Spain Football League <ano>
- 1974 a 1995: National League <ano>
- 1996 a 1998: Semi-Professional League <ano>
- 1999 a 2019/20: Professional League <ano>
- 2023 a 2025/26: TT Premier Football League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1908 a 1997: sem jogos (só a tabela final)
- 1998 a 1999: jogos incompletos; pontos corridos
- 2000 a 2001: sem jogos (só a tabela final)
- 2002 a 2010/11: pontos corridos
- 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2004: Primeira fase (liga); Segunda fase (liga)
- 2005: Primeira fase (liga); Segunda fase (liga)
- 2006: Primeira fase (liga); Segunda fase (liga)
- 2007: Primeira fase (liga); Segunda fase (liga)
- 2008: Primeira fase (liga); Segunda fase (liga)
- 2009: Primeira fase (liga); Segunda fase (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 78 edições
- RSSSF: 32 edições
- Wikipédia en, lista de campeões: 2 edições

**Observações das edições:**

- 1908: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1909: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1910: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1911: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1912: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1913: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1914: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1915: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1919: sem página da RSSSF: só o campeão da lista
- 1920: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1921: sem página da RSSSF: só o campeão da lista
- 1922: sem página da RSSSF: só o campeão da lista
- 1923: sem página da RSSSF: só o campeão da lista
- 1924: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1925: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1926: sem página da RSSSF: só o campeão da lista
- 1927: sem página da RSSSF: só o campeão da lista
- 1928: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1929: sem página da RSSSF: só o campeão da lista
- 1930: sem página da RSSSF: só o campeão da lista
- 1931: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1932: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1933: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1934: sem página da RSSSF: só o campeão da lista
- 1935: sem página da RSSSF: só o campeão da lista
- 1936: sem página da RSSSF: só o campeão da lista
- 1937: sem página da RSSSF: só o campeão da lista
- 1938: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1939: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1940: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1941: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1942: sem página da RSSSF: só o campeão da lista
- 1943: sem página da RSSSF: só o campeão da lista
- 1944: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1945: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1946: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1947: sem página da RSSSF: só o campeão da lista
- 1948: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 1949: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1950: sem página da RSSSF: só o campeão da lista
- 1951: sem página da RSSSF: só o campeão da lista
- 1952: sem página da RSSSF: só o campeão da lista
- 1953: sem página da RSSSF: só o campeão da lista
- 1954: sem página da RSSSF: só o campeão da lista
- 1955: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1956: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1957: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1958: sem página da RSSSF: só o campeão da lista
- 1959: sem página da RSSSF: só o campeão da lista
- 1960: sem página da RSSSF: só o campeão da lista
- 1961: sem página da RSSSF: só o campeão da lista
- 1962: sem página da RSSSF: só o campeão da lista
- 1963: sem página da RSSSF: só o campeão da lista
- 1964: sem página da RSSSF: só o campeão da lista
- 1965: sem página da RSSSF: só o campeão da lista
- 1966: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1967: sem página da RSSSF: só o campeão da lista
- 1968: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1969: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1970: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1971: sem página da RSSSF: só o campeão da lista; temporada não terminada, sem campeão
- 1972: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1973: sem página da RSSSF: só o campeão da lista
- 1974: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1975: sem página da RSSSF: só o campeão da lista
- 1976: sem página da RSSSF: só o campeão da lista
- 1977: sem página da RSSSF: só o campeão da lista
- 1978: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1979: sem página da RSSSF: só o campeão da lista
- 1980: sem página da RSSSF: só o campeão da lista
- 1981: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1982: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista; campeão da National League (liga da federação; D-41); a lista da RSSSF dá o ASL Sports, campeão da TTPSL, a liga profissional rival
- 1983: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista; campeão da National League (liga da federação; D-41); a lista da RSSSF dá o ASL Sports, campeão da TTPSL, a liga profissional rival
- 1984: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1985: sem página da RSSSF: só o campeão da lista
- 1986: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1987: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1988: sem página da RSSSF: só o campeão da lista
- 1989: sem página da RSSSF: só o campeão da lista
- 1990: sem página da RSSSF: só o campeão da lista
- 1991: sem página da RSSSF: só o campeão da lista
- 1992: sem página da RSSSF: só o campeão da lista
- 1993: sem página da RSSSF: só o campeão da lista
- 1994: sem página da RSSSF: só o campeão da lista
- 1995: sem página da RSSSF: só o campeão da lista
- 1996: sem página da RSSSF: só o campeão da lista
- 1997: a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista
- 1998: jogos incompletos: a página não tem as rodadas 12, 14, 20 e 21; a tabela só traz a ordem dos clubes
- 1999: jogos incompletos: a página só tem os jogos até o meio da temporada; a tabela final só traz jogos e pontos
- 2000: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2001: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)
- 2011/12: só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Defence Force: 31
- Maple: 13
- Casuals: 10
- Shamrock: 9
- W Connection: 6
- Sporting Club: 5
- Colts: 4
- San Juan Jabloteh: 4
- Clydesdale: 3
- Everton de Port of Spain: 3
- Notre Dame: 3
- Police FC: 3
- Joe Public: 3
- Central FC: 3
- Malvern: 2
- Trintoc: 2
- North East Stars: 2
- Queen's Park de Port of Spain: 1
- Royal Sussex: 1
- Queen's Royal College: 1
- Fleet Air Arm: 1
- Paragon: 1
- AC Port of Spain: 1
- Sem campeão: 1971

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1908 | Clydesdale | Casuals |
| 1909 | Casuals | Shamrock |
| 1910 | Shamrock | Casuals |
| 1911 | Shamrock | Casuals |
| 1912 | Casuals | Local Forces |
| 1913 | Casuals | Clydesdale |
| 1914 | Clydesdale | Shamrock |
| 1915 | Clydesdale | Shamrock |
| 1919 | Queen's Park de Port of Spain | — |
| 1920 | Royal Sussex | — |
| 1921 | Casuals | — |
| 1922 | Shamrock | — |
| 1923 | Shamrock | — |
| 1924 | Shamrock | — |
| 1925 | Shamrock | — |
| 1926 | Sporting Club | — |
| 1927 | Maple | — |
| 1928 | Maple | — |
| 1929 | Casuals | — |
| 1930 | Everton de Port of Spain | — |
| 1931 | Everton de Port of Spain | Maple |
| 1932 | Everton de Port of Spain | — |
| 1933 | Queen's Royal College | — |
| 1934 | Casuals | — |
| 1935 | Casuals | — |
| 1936 | Sporting Club | — |
| 1937 | Sporting Club | — |
| 1938 | Casuals | Sporting Club |
| 1939 | Notre Dame | — |
| 1940 | Casuals | Belmont Battalion |
| 1941 | Casuals | — |
| 1942 | Colts | — |
| 1943 | Fleet Air Arm | — |
| 1944 | Shamrock | — |
| 1945 | Colts | — |
| 1946 | Notre Dame | Sporting Club |
| 1947 | Colts | Malvern |
| 1948 | Malvern | Notre Dame |
| 1949 | Malvern | Maple |
| 1950 | Maple | Malvern |
| 1951 | Maple | Notre Dame |
| 1952 | Maple | Malvern |
| 1953 | Maple | Sporting Club |
| 1954 | Sporting Club | Maple |
| 1955 | Sporting Club | Malvern |
| 1956 | Notre Dame | Providence |
| 1957 | Colts | Maple |
| 1958 | Shamrock | Malvern |
| 1959 | Shamrock | Malvern |
| 1960 | Maple | Malvern |
| 1961 | Maple | Malvern |
| 1962 | Maple | Shamrock |
| 1963 | Maple | Defence Force |
| 1964 | Paragon | Maple |
| 1965 | Defence Force | Shamrock |
| 1966 | Defence Force | Maple |
| 1967 | Maple | Defence Force |
| 1968 | Maple | Paragon |
| 1969 | Maple | Malvern |
| 1970 | Defence Force | Police FC |
| 1971 | — | — |
| 1972 | Defence Force | Malvern |
| 1973 | Defence Force | Maple |
| 1974 | Defence Force | Maple |
| 1975 | Defence Force | Malvern |
| 1976 | Defence Force | CCI Falcons |
| 1977 | Defence Force | Malvern |
| 1978 | Defence Force | Tesoro Palo Seco |
| 1979 | Police FC | Defence Force |
| 1980 | Defence Force | ASL Sports |
| 1981 | Defence Force | Tesoro Palo Seco |
| 1982 | Defence Force | Forest Reserve Estate Police |
| 1983 | Defence Force | Forest Reserve Estate Police |
| 1984 | Defence Force | — |
| 1985 | Defence Force | Trintoc |
| 1986 | Trintoc | Defence Force |
| 1987 | Defence Force | La Brea Angels |
| 1988 | Trintoc | Defence Force |
| 1989 | Defence Force | Trintoc |
| 1990 | Defence Force | Police FC |
| 1991 | Police FC | Defence Force |
| 1992 | Defence Force | ECM Motown |
| 1993 | Defence Force | United Petrotrin |
| 1994 | Police FC | Defence Force |
| 1995 | Defence Force | Police FC |
| 1996 | Defence Force | — |
| 1997 | Defence Force | Joe Public |
| 1998 | Joe Public | Caledonia AIA |
| 1999 | Defence Force | Joe Public |
| 2000 | W Connection | Defence Force |
| 2001 | W Connection | Joe Public |
| 2002 | San Juan Jabloteh | W Connection |
| 2003 | San Juan Jabloteh | W Connection |
| 2004 | North East Stars | W Connection |
| 2005 | W Connection | San Juan Jabloteh |
| 2006 | Joe Public | W Connection |
| 2007 | San Juan Jabloteh | Joe Public |
| 2008 | San Juan Jabloteh | W Connection |
| 2009 | Joe Public | San Juan Jabloteh |
| 2010/11 | Defence Force | Caledonia AIA |
| 2011/12 | W Connection | T&TEC |
| 2012/13 | Defence Force | Caledonia AIA |
| 2013/14 | W Connection | Central FC |
| 2014/15 | Central FC | W Connection |
| 2015/16 | Central FC | San Juan Jabloteh |
| 2016/17 | Central FC | W Connection |
| 2017 | North East Stars | W Connection |
| 2018 | W Connection | Central FC |
| 2019/20 | Defence Force | La Horquetta Rangers |
| 2023 | Defence Force | AC Port of Spain |
| 2023/24 | AC Port of Spain | Police FC |
| 2024/25 | Defence Force | Central FC |
| 2025/26 | Defence Force | Club Sando |

**Rebaixados marcados na classificação:** 3 em 2 edições (só onde a tabela publicada marca a queda); quem mais caiu: Futgof (1), Point Fortin Civic (1), Caledonia AIA (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1948: Malvern +2
- 1948: St. Mary's -1
- 2002: San Juan Jabloteh +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tri-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **trin98 · 150:** «Rounds 20-21 missing» → «Rounds 20 and 21 missing»: aviso de rodadas que faltam; o leitor lia "Rounds 20-21 missing" como jogo
- **trin1908 · 23:** «19- ?   9» → «9»: gols contra do Local Forces desconhecidos (NB da página): a linha fica sem os gols

### Divergências entre fontes já explicadas (`EXPLICACOES`, 5)

- **1999:** a página traz jogos só com o resultado ("bt", "drw") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: clubes com um ou dois jogos a menos
- **2003:** a página traz jogos só com o resultado ("bt", "drw") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: clubes com um ou dois jogos a menos
- **2003:** a tabela da página é "based on known and inferred results" (a própria RSSSF deduziu parte dos resultados)
- **2006:** San Juan Jabloteh, Caledonia AIA, St. Ann's Rangers e Starworld Strikers: um placar da página difere da tabela (a página avisa que três clubes têm o saldo de outro site)
- **2008:** Caledonia AIA e St. Ann's Rangers: um resultado invertido entre os jogos da página e a tabela

### Identidade dos clubes

Regras em `coleta/tri-1/clubes_tri.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Trinidad e Tobago: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Defence Force, W Connection, San Juan Jabloteh, Joe Public, Central FC), com os
  patrocinadores e grafias das páginas ("CL Financial San Juan Jabloteh", "Neal & Massy Caledonia AIA", "PFCC");
- o mesmo clube: Regiment (1965-1970) = Defence Force (a RSSSF soma os dois); Williams Connection = W Connection; Superstar
  Rangers = St. Ann's Rangers (renomeado em 2008); Fire Services = Arima Fire; Caledonia AIA (Courts, AIA/Fire, Neal & Massy) =
  Morvant Caledonia United; Point Fortin CC / Civic Centre / PFCC; South / San Fernando Starworld Strikers; South West Drillers /
  SW Drillers; FC South End / South End; Ma Pau;
- clubes diferentes, pela regra do plano (mudança de cidade = outro clube): North East Stars (Sangre Grande) e AC Port of
  Spain (o mesmo clube mudado para Port of Spain; a RSSSF soma os dois: divergência no relatório); Police FC e Miscellaneous
  Police; Trintoc e United Petrotrin; Local Forces (1908-1911) e Defence Force; Tesoro Palo Seco (1978, 1981) e United
  Petrotrin; Forest Reserve Estate Police (1982, 1983) e Police FC; CCI Falcons (1976) e Central Falcons;
- vices só da lista da Wikipédia ou das páginas da RSSSF (TRI1-010, 09/12/2026): Belmont Battalion ("Belmot" na página),
  Providence, CCI Falcons, Tesoro Palo Seco ("Tesero" na Wikipédia), Forest Reserve Estate Police, La Brea Angels, ECM Motown;
- nome que já existe no banco ou em outro pacote: a cidade (conferido com o banco, os pacotes e o teste de carga).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (90) e com jogos incompletos (2):** quase toda a Port of Spain Football League e a National League (a RSSSF só tem o campeão, ou a tabela em 1908-1911, 1931 e 1948). A lista não traz o vice: o vice é o 2º da classificação.
- **Edições sem jogos** (90): 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 2000, 2001, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 90 edições sem jogos: quase toda a Port of Spain Football League (1908-1973) e a National League (1974-1995) só com o campeão (a RSSSF tem a tabela em 1908-1911, 1931 e 1948). Fonte que resolveria: Trinidad Guardian / Express ou a TTFA.
- A lista de campeões não traz o vice: o vice é o 2º da classificação (e falta nas edições só com o campeão).
- North East Stars e AC Port of Spain separados (regra do plano: mudança de cidade); a RSSSF os soma.
- A ESPN não cobre a liga.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tri-1.md`):

- TRI1-001 (alta) A/B vice e classificação (clube perdido) — 1999; 2004; 2006; 2007; 2008; 2009; 2010/11: RSSSF trin04 linha 219 " 2.Vibe CT 105 W Connection (Couva) 26 15 6 5 67-26 51"; trin06 linha 17 " 2.Vibe CT 105 W Connection 27 16 6 5 51-20 54"; trin08 linha 19 " 1.Vibe CT 105 W Connection 27 19 4 4 53-18 61"; Wikipéd
- TRI1-002 (alta) B classificação (tabela agregada) — 2004; 2006; 2007; 2008; 2009: RSSSF trin07, linhas 354-363, "Big Six / Final Table": San Juan Jabloteh 62 (campeão), Joe Public 57, W Connection 55, Caledonia AIA 55...; trin06 linha 303 e trin09 linha 277 "Aggregate Final Table"; trin04 linha 217; W
- TRI1-003 (alta) A/B vice e classificação (tabela parcial) — 1999: RSSSF trin99, linhas 10-22 e 112-116, "Final Table": Defence Force 28 j 64, Joe Public 55, Williams Connection 55, San Juan Jabloteh 53, Doc's Khelwalaas 41, Police 23, Futgof 18, Point Fortin CC 13 (excluído); a "Table:
- TRI1-004 (alta) A/B vice e punição inventada — 1908: RSSSF trin1908: " 1.Clydesdale 11 9 1 1 23- 4 19 / 2.Casuals 11 8 1 2 39- 8 17 / 3.Local Forces 10 4 1 5 19- ? 9" (gols contra desconhecidos; o leitor tomou 19 por pontos) e "[*] includes championship play-off between Cl
- TRI1-005 (alta) B classificação (clube perdido) — 2023/24; 2024/25; 2025/26: RSSSF trin2024 linha 23: " 6.1976 FC Phoenix 20 8 3 9 33-37 27 [P]"; rsssf_concacaf.linha_tabela devolve None para nome que começa por número | SUGESTÃO: o clube nas três edições; fonte: https://www.rsssf.org/tablest/tri
- TRI1-006 (media) C jogo da 2ª divisão na 1ª — 2023: RSSSF trin2023, linhas 266-272: seção "Tier 2": "Final / 1976 FC Phoenix 2-1 Petit Valley/Diego Martin United / NB: 1976 FC Phoenix promoted" | SUGESTÃO: tirar o jogo (fim do trecho no título "Tier 2"); fonte: https://ww
- TRI1-007 (media) A/B classificação e vice (a fonte tem a tabela) — 1998: RSSSF trin98, linhas 11-24, "Final Table": 1.Joe Public 51, 2.Caledonia AIA 45, 3.Queen's Park 44, 4.San Juan Jabloteh 36, depois a ordem do 5º ao 12º (Defence Force, Uprising Youths, United Petrotrin, Point Fortin, Supe
- TRI1-008 (alta) A campeão (liga rival x liga da federação) — decisão — 1982; 1983: RSSSF trin82: "TTFA National League 1982" (participantes, entre eles Defence Force) e, à parte, "Trinidad and Tobago Premier Soccer League (TTPSL) 1982 / NB: rival league / ASL Sports [champions]"; trinchamp nota [*3] "c
- TRI1-009 (media) C datas (ano errado) — 2003 (24 jogos); 2010/11 (100); 2012/13 (61); 2015/16 (110); 2025/26 (96, com datas em 2027): Wikipédia en "2010–11 TT Pro League": "season began on 23 April 2010 and ended on 1 February 2011"; RSSSF trin03: "Round 26 [Oct 29] [Dec 3] [Jan 25] / Round 27 [Nov 2]" | SUGESTÃO: lista revisao/CCC/datas_ano_errado.csv
- TRI1-010 (baixa) A vices antigos (fonte nova) — 1908 a 1998 (81 edições sem vice): Wikipédia en "List of Trinidad and Tobago football champions" traz vice e 3º de quase todos os anos (ex.: 1913 Clydesdale, 1946 Sporting Club, 1965 Shamrock, 1997 Joe Public; "Unknown" em 1912 e 1919-1930) | SUGESTÃO: pr
- TRI1-011 (baixa) A nome da época — 2023 a 2025/26: Wikipédia en "TT Premier Football League": a liga é a TT Premier Football League (TTPFL) desde 2023 | SUGESTÃO: nome_oficial "TT Premier Football League 2023" etc.; mexer em: coleta/tri-1/edicoes.py (nome por época)

## 10. Arquivos e comandos

Código em `coleta/tri-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Trinidad e Tobago para data/coleta/tri-1/rsssf/: a lista de campeões (trinchamp.html) e as |
| `clubes_tri.py` | Identidade dos clubes da 1ª divisão de Trinidad e Tobago: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Trinidad e Tobago (tri-1), como a lista de campeões da RSSSF (tablest/trinchamp.html, "Number of |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Trinidad e Tobago, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Trinidad e Tobago e grava o pacote em data/coleta/tri-1/pacote/ e o relatório em docs/coleta/tri-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Trinidad e Tobago nas páginas da RSSSF (data/coleta/tri-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com a ESPN (o ogol entra em 2025 e 2026). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/tri-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-tri-1/`.
- Pacote: `data/coleta/tri-1/pacote/`; relatório: `docs/coleta/tri-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tri-1/baixar_rsssf.py
python coleta/tri-1/importar.py
python coleta/tri-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py tri-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

