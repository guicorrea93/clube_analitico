# Campeonato de Trinidad e Tobago — coleta de dados

Gerado por `python coleta/tri-1/importar.py`. Pacote em `data/coleta/tri-1/pacote/`.

**Edições:** 113, uma por título, como a contagem de títulos da RSSSF (`trinchamp.html`, 112). Escopo decidido em 02/12/2026: a Port of Spain Football League (1908-1973), a liga da capital antes da liga nacional, que a RSSSF soma na contagem de Trinidad e Tobago (o Defence Force chega a 29 títulos com ela); a National League (1974-1995), a Semi-Professional League (1996-1998) e a Professional League / TT Premier League (1999-2025/26); em 1982 e 1983 o campeão da liga profissional rival (ASL Sports), como a lista; 1971 (não terminado) sem campeão. Ficam fora a Tobago League (regional), a Second League e as ligas locais.

**Edições sem jogos (90) e com jogos incompletos (1):** quase toda a Port of Spain Football League e a National League (a RSSSF só tem o campeão, ou a tabela em 1908-1911, 1931 e 1948). A lista não traz o vice: o vice é o 2º da classificação.

**Fontes:** RSSSF (`data/coleta/tri-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/tri-1/clubes_tri.py`. Pela regra do plano (mudança de cidade = outro clube), North East Stars (Sangre Grande) e AC Port of Spain ficam separados (a RSSSF os soma); Regiment = Defence Force. Homônimos com a cidade: Everton, Nemesis e Queen's Park "de Port of Spain".

**Pontos:** 2 ou 3 por vitória conforme a tabela publicada de cada temporada.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1908 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Clydesdale | RSSSF (trin1908) |
| 1909 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | RSSSF (trin1909) |
| 1910 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | RSSSF (trin1910) |
| 1911 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | RSSSF (trin1911) |
| 1912 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1913 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1914 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Clydesdale | lista de campeões da RSSSF (campeão e vice) |
| 1915 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Clydesdale | lista de campeões da RSSSF (campeão e vice) |
| 1919 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Queen's Park de Port of Spain | lista de campeões da RSSSF (campeão e vice) |
| 1920 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Royal Sussex | lista de campeões da RSSSF (campeão e vice) |
| 1921 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1922 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | lista de campeões da RSSSF (campeão e vice) |
| 1923 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | lista de campeões da RSSSF (campeão e vice) |
| 1924 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | lista de campeões da RSSSF (campeão e vice) |
| 1925 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | lista de campeões da RSSSF (campeão e vice) |
| 1926 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Club | lista de campeões da RSSSF (campeão e vice) |
| 1927 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1928 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1929 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1930 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Everton de Port of Spain | lista de campeões da RSSSF (campeão e vice) |
| 1931 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Everton de Port of Spain | RSSSF (trin31) |
| 1932 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Everton de Port of Spain | lista de campeões da RSSSF (campeão e vice) |
| 1933 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Queen's Royal College | lista de campeões da RSSSF (campeão e vice) |
| 1934 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1935 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1936 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Club | lista de campeões da RSSSF (campeão e vice) |
| 1937 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Club | lista de campeões da RSSSF (campeão e vice) |
| 1938 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Notre Dame | lista de campeões da RSSSF (campeão e vice) |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Casuals | lista de campeões da RSSSF (campeão e vice) |
| 1942 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colts | lista de campeões da RSSSF (campeão e vice) |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Fleet Air Arm | lista de campeões da RSSSF (campeão e vice) |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | lista de campeões da RSSSF (campeão e vice) |
| 1945 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colts | lista de campeões da RSSSF (campeão e vice) |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Notre Dame | lista de campeões da RSSSF (campeão e vice) |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colts | lista de campeões da RSSSF (campeão e vice) |
| 1948 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Malvern | RSSSF (trin48) |
| 1949 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Malvern | lista de campeões da RSSSF (campeão e vice) |
| 1950 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1951 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1952 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1953 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1954 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Club | lista de campeões da RSSSF (campeão e vice) |
| 1955 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Club | lista de campeões da RSSSF (campeão e vice) |
| 1956 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Notre Dame | lista de campeões da RSSSF (campeão e vice) |
| 1957 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colts | lista de campeões da RSSSF (campeão e vice) |
| 1958 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | lista de campeões da RSSSF (campeão e vice) |
| 1959 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Shamrock | lista de campeões da RSSSF (campeão e vice) |
| 1960 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1963 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1964 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Paragon | lista de campeões da RSSSF (campeão e vice) |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1966 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1967 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1968 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1969 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maple | lista de campeões da RSSSF (campeão e vice) |
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1974 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1976 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1977 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1978 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1979 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Police FC | lista de campeões da RSSSF (campeão e vice) |
| 1980 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sports | lista de campeões da RSSSF (campeão e vice) |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sports | lista de campeões da RSSSF (campeão e vice) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Trintoc | lista de campeões da RSSSF (campeão e vice) |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1988 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Trintoc | lista de campeões da RSSSF (campeão e vice) |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Police FC | lista de campeões da RSSSF (campeão e vice) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Police FC | lista de campeões da RSSSF (campeão e vice) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1998 | 12 | 90 (90) | 318 | 0 | 0 / 0 | Joe Public | lista de campeões da RSSSF (campeão e vice) |
| 1999 | 8 | 41 (41) | 143 | 0 | 0 / 1 | Defence Force | RSSSF (trin99) |
| 2000 | 8 | 0 (0) | 0 | 0 | 0 / 0 | W Connection | RSSSF (trin00) |
| 2001 | 7 | 0 (0) | 0 | 0 | 0 / 0 | W Connection | lista de campeões (RSSSF e Wikipédia) |
| 2002 | 8 | 112 (112) | 378 | 0 | 1 / 0 | San Juan Jabloteh | RSSSF (trin02) |
| 2003 | 10 | 176 (180) | 593 | 3 | 0 / 1 | San Juan Jabloteh | RSSSF (trin03) |
| 2004 | 8 | 99 (99) | 398 | 0 | 3 / 0 | North East Stars | RSSSF (trin04) |
| 2005 | 7 | 78 (93) | 258 | 0 | 3 / 0 | W Connection | RSSSF (trin05) |
| 2006 | 10 | 150 (150) | 422 | 0 | 5 / 1 | Joe Public | RSSSF (trin06) |
| 2007 | 10 | 151 (151) | 432 | 264 | 5 / 0 | San Juan Jabloteh | RSSSF (trin07) |
| 2008 | 10 | 150 (150) | 454 | 0 | 1 / 2 | San Juan Jabloteh | RSSSF (trin08) |
| 2009 | 11 | 125 (125) | 371 | 0 | 5 / 0 | Joe Public | RSSSF (trin09) |
| 2010/11 | 11 | 100 (100) | 255 | 0 | 2 / 0 | Defence Force | RSSSF (trin2010) |
| 2011/12 | 8 | 0 (0) | 0 | 0 | 0 / 0 | W Connection | RSSSF (trin2012) |
| 2012/13 | 8 | 84 (84) | 273 | 0 | 1 / 0 | Defence Force | RSSSF (trin2013) |
| 2013/14 | 9 | 108 (108) | 318 | 0 | 1 / 0 | W Connection | RSSSF (trin2014) |
| 2014/15 | 9 | 108 (108) | 346 | 0 | 1 / 0 | Central FC | RSSSF (trin2015) |
| 2015/16 | 10 | 135 (135) | 444 | 0 | 1 / 0 | Central FC | RSSSF (trin2016) |
| 2016/17 | 10 | 90 (90) | 314 | 0 | 1 / 0 | Central FC | RSSSF (trin2017) |
| 2017 | 10 | 90 (90) | 263 | 0 | 1 / 0 | North East Stars | RSSSF (trin2017a) |
| 2018 | 10 | 90 (90) | 318 | 0 | 1 / 0 | W Connection | RSSSF (trin2018) |
| 2019/20 | 11 | 94 (94) | 284 | 0 | 1 / 0 | Defence Force | RSSSF (trin2020) |
| 2023 | 14 | 133 (133) | 433 | 0 | 1 / 0 | Defence Force | RSSSF (trin2023) |
| 2023/24 | 11 | 110 (110) | 358 | 0 | 1 / 0 | AC Port of Spain | RSSSF (trin2024) |
| 2024/25 | 12 | 132 (132) | 490 | 0 | 1 / 0 | Defence Force | RSSSF (trin2025) |
| 2025/26 | 12 | 132 (132) | 443 | 0 | 1 / 0 | Defence Force | RSSSF (trin2026) |

## Conferência e correções, edição a edição

### 1908

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1909

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1910

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1911

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1912

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1913

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1914

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1915

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1919

- sem página da RSSSF: só o campeão da lista

### 1920

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1921

- sem página da RSSSF: só o campeão da lista

### 1922

- sem página da RSSSF: só o campeão da lista

### 1923

- sem página da RSSSF: só o campeão da lista

### 1924

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1925

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1926

- sem página da RSSSF: só o campeão da lista

### 1927

- sem página da RSSSF: só o campeão da lista

### 1928

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1929

- sem página da RSSSF: só o campeão da lista

### 1930

- sem página da RSSSF: só o campeão da lista

### 1931

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1932

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1933

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1934

- sem página da RSSSF: só o campeão da lista

### 1935

- sem página da RSSSF: só o campeão da lista

### 1936

- sem página da RSSSF: só o campeão da lista

### 1937

- sem página da RSSSF: só o campeão da lista

### 1938

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1939

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1940

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1941

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1942

- sem página da RSSSF: só o campeão da lista

### 1943

- sem página da RSSSF: só o campeão da lista

### 1944

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1945

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1946

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1947

- sem página da RSSSF: só o campeão da lista

### 1948

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1949

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1950

- sem página da RSSSF: só o campeão da lista

### 1951

- sem página da RSSSF: só o campeão da lista

### 1952

- sem página da RSSSF: só o campeão da lista

### 1953

- sem página da RSSSF: só o campeão da lista

### 1954

- sem página da RSSSF: só o campeão da lista

### 1955

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1956

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1957

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1958

- sem página da RSSSF: só o campeão da lista

### 1959

- sem página da RSSSF: só o campeão da lista

### 1960

- sem página da RSSSF: só o campeão da lista

### 1961

- sem página da RSSSF: só o campeão da lista

### 1962

- sem página da RSSSF: só o campeão da lista

### 1963

- sem página da RSSSF: só o campeão da lista

### 1964

- sem página da RSSSF: só o campeão da lista

### 1965

- sem página da RSSSF: só o campeão da lista

### 1966

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1967

- sem página da RSSSF: só o campeão da lista

### 1968

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1969

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1970

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1971

- sem página da RSSSF: só o campeão da lista

### 1972

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1973

- sem página da RSSSF: só o campeão da lista

### 1974

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1975

- sem página da RSSSF: só o campeão da lista

### 1976

- sem página da RSSSF: só o campeão da lista

### 1977

- sem página da RSSSF: só o campeão da lista

### 1978

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1979

- sem página da RSSSF: só o campeão da lista

### 1980

- sem página da RSSSF: só o campeão da lista

### 1981

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1982

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1983

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1984

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1985

- sem página da RSSSF: só o campeão da lista

### 1986

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1987

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1988

- sem página da RSSSF: só o campeão da lista

### 1989

- sem página da RSSSF: só o campeão da lista

### 1990

- sem página da RSSSF: só o campeão da lista

### 1991

- sem página da RSSSF: só o campeão da lista

### 1992

- sem página da RSSSF: só o campeão da lista

### 1993

- sem página da RSSSF: só o campeão da lista

### 1994

- sem página da RSSSF: só o campeão da lista

### 1995

- sem página da RSSSF: só o campeão da lista

### 1996

- sem página da RSSSF: só o campeão da lista

### 1997

- a página da RSSSF não tem a tabela nem os jogos da liga: só o campeão da lista

### 1998

- sem ocorrências

### 1999

- a página traz jogos só com o resultado ("bt", "drw") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: clubes com um ou dois jogos a menos
- tabela publicada x jogos — trin99:104: Defence Force tabela [11, 8, 0, 3, 25, 4] jogos [10, 8, 0, 2, 25, 4] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — trin99:104: San Juan Jabloteh tabela [12, 6, 3, 3, 20, 15] jogos [11, 6, 2, 3, 20, 15] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — trin99:104: Point Fortin Civic tabela [11, 3, 1, 7, 12, 33] jogos [10, 3, 0, 7, 12, 33] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — trin99:104: Police FC tabela [11, 2, 2, 7, 12, 27] jogos [10, 1, 2, 7, 13, 27] — faltam 1 jogo(s) do clube na página

### 2000

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2001

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2002

- sem ocorrências

### 2003

- a página traz jogos só com o resultado ("bt", "drw") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: clubes com um ou dois jogos a menos
- a tabela da página é "based on known and inferred results" (a própria RSSSF deduziu parte dos resultados)
- tabela publicada x jogos — trin03:15: Joe Public tabela [36, 12, 15, 9, 50, 44] jogos [35, 12, 15, 8, 50, 44] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — trin03:15: Defence Force tabela [36, 15, 5, 16, 62, 64] jogos [36, 15, 4, 17, 60, 65] — a diferença vem de Tobago United x Defence Force (2003-06-29), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — trin03:15: Caledonia AIA tabela [36, 9, 7, 20, 36, 66] jogos [34, 8, 7, 19, 37, 67] — a diferença vem de Tobago United x Caledonia AIA (2003-07-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — trin03:15: Arima Fire tabela [36, 9, 6, 21, 41, 70] jogos [36, 10, 5, 21, 42, 68] — a diferença vem de Arima Fire x Defence Force (2003-08-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — trin03:15: South West Institute of Football tabela [36, 6, 8, 22, 44, 85] jogos [33, 5, 7, 21, 41, 85] — a diferença vem de Tobago United x South West Institute of Football (2003-05-04), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — trin03:15: Tobago United tabela [36, 4, 4, 28, 20, 109] jogos [30, 1, 3, 26, 21, 107] — a diferença vem de Tobago United x South West Institute of Football (2003-05-04), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- decidido fora de campo — Tobago United South West Institute of Football (2003-05-04): abandoned at 1-0 in 13' due to
- decidido fora de campo — Tobago United Defence Force (2003-06-29): awarded 0-3 by default
- decidido fora de campo — Arima Fire 2-2 Defence Force (2003-08-03): awarded 3-0?
- decidido fora de campo — Tobago United 0-3 Caledonia AIA (2003-07-27): awarded?; 1-4,0-1?
- abandonado/suspenso, sem valer — South West Institute of Football Tobago United (2004-11-30): abandoned at 2-2

### 2004

- sem ocorrências

### 2005

- decidido fora de campo — Defence Force United Petrotrin (2005-04-09): awarded 3-0

### 2006

- San Juan Jabloteh, Caledonia AIA, St. Ann's Rangers e Starworld Strikers: um placar da página difere da tabela (a página avisa que três clubes têm o saldo de outro site)
- tabela publicada x jogos — trin06:20: San Juan Jabloteh tabela [27, 14, 8, 5, 49, 22] jogos [27, 14, 8, 5, 48, 21] — a outra tabela publicada (trin06) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — trin06:20: Caledonia AIA tabela [27, 14, 4, 9, 44, 35] jogos [27, 14, 4, 9, 45, 36] — a outra tabela publicada (trin06) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — trin06:20: St. Ann's Rangers tabela [27, 10, 7, 10, 35, 42] jogos [27, 11, 6, 10, 36, 42] — a outra tabela publicada (trin06) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — trin06:20: Starworld Strikers tabela [27, 5, 4, 18, 27, 55] jogos [27, 5, 3, 19, 26, 55] — a outra tabela publicada (trin06) fecha com os jogos: o erro é desta tabela
- decidido fora de campo — Tobago United St. Ann's Rangers (2006-08-12): awarded 0-3, Tobago U. failed to

### 2007

- não jogado — Tobago United United Petrotrin (2007-04-21): annulled due to technical error

### 2008

- Caledonia AIA e St. Ann's Rangers: um resultado invertido entre os jogos da página e a tabela
- tabela publicada x jogos — trin08:22: Caledonia AIA tabela [27, 12, 5, 10, 42, 38] jogos [27, 13, 5, 9, 43, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — trin08:22: St. Ann's Rangers tabela [27, 9, 7, 11, 50, 52] jogos [27, 8, 7, 12, 49, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — trin08:335: Caledonia AIA tabela [32, 13, 7, 12, 48, 45] jogos [32, 14, 7, 11, 49, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2009

- sem ocorrências

### 2010/11

- anulado — FC South End 2-0 Tobago United (2011-05-01): annulled
- anulado — Tobago United 1-4 Joe Public (2011-05-15): annulled
- anulado — Tobago United 2-2 North East Stars (2011-05-22): annulled
- anulado — Ma Pau 3-1 Tobago United (2011-05-29): annulled
- anulado — Tobago United 3-1 Police FC (2011-06-05): annulled
- anulado — Tobago United 3-0 St. Ann's Rangers (2011-06-12): annulled
- anulado — Tobago United 0-4 San Juan Jabloteh (2011-06-19): annulled
- anulado — Tobago United 0-2 W Connection (2011-06-26): annulled
- anulado — Tobago United 0-3 Defence Force (2011-07-03): annulled
- anulado — Caledonia AIA 3-0 Tobago United (2011-07-12): annulled

### 2011/12

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2012/13

- sem ocorrências

### 2013/14

- sem ocorrências

### 2014/15

- sem ocorrências

### 2015/16

- sem ocorrências

### 2016/17

- decidido fora de campo — Central FC Point Fortin Civic (2017-01-21): awarded 3-0, Point Fortin showed late

### 2017

- sem ocorrências

### 2018

- decidido fora de campo — St. Ann's Rangers San Juan Jabloteh (2018-09-21): awarded 0-3, unprepared pitch
- decidido fora de campo — St. Ann's Rangers North East Stars (2018-11-03): awarded 3-0

### 2019/20

- sem ocorrências

### 2023

- sem ocorrências

### 2023/24

- sem ocorrências

### 2024/25

- decidido fora de campo — Central FC AC Port of Spain (2025-04-11): awarded 3-0, AC Port of Spain

### 2025/26

- decidido fora de campo — Point Fortin Civic Club Sando (2026-12-26): awarded 0-3
- decidido fora de campo — Eagles FC Caledonia AIA (2027-01-09): awarded 0-3, Eagles forfeited
- decidido fora de campo — 1976 FC Phoenix Central FC (2027-03-15): awarded 3-0, Central forfeited
- decidido fora de campo — Miscellaneous Police 1976 FC Phoenix (2027-04-06): awarded 0-0; match not played; clubs agreed

