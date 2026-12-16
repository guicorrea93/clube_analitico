# 3º nível uruguaio — coleta de dados

Gerado por `python coleta/uru-3/importar.py`. Pacote em `data/coleta/uru-3/pacote/`.

**Escopo (A, ok do Guilherme, 16/12/2026):** o 3º nível de cada época, de 1913 a 2026. **Edições:** 111, uma por título das listas da RSSSF: División Extra (1913-1941, `uruexchamp.html`; 1925 e 1929 sem torneio), Divisional Intermedia (1942-1971; 1948 não terminou) e Segunda División Amateur e sucessoras (1972-2026, `uru3champ.html`: Primera C, Liga Metropolitana Amateur, Segunda Divisional (B) Amateur, Primera Divisional Amateur em 2021 e Tercera Divisional de 2022 em diante). Calendário europeu de 2007/08 a 2015/16 (a lista põe o ano do fim).

**Edições sem jogos (81):** de 1913 a 1995 (só o campeão; 1994 com as tabelas da Primera C).

**Fora do pacote:** os torneios do interior (OFI), a Divisional D e as Divisiones Extra de 1942 em diante (4º nível) e os playoffs contra a 4ª divisão.

**Fontes:** RSSSF: as páginas do 3º nível de 1999 a 2008/09 (`data/coleta/uru-3/rsssf/uru3-*`) e a seção do 3º nível das páginas anuais em `data/coleta/uru-1/rsssf/` (1994, 1996-1998 e 2009/10 em diante): jogos, fases, rodadas, datas e autores dos gols; tabelas publicadas (conferência). As listas de campeões dão o campeão.

**Clubes:** a identidade segue a uru-2, a uru-copa e a uru-1 (`coleta/uru-3/clubes_uru3.py` encadeia o da uru-2). "Huracán" de 1954 em diante é o Huracán de Paso de la Arena (o Huracán Buceo vem como "Huracán Buceo" ou "CSyD Huracán"); "Italiano" de 1990 em diante é o Deportivo Italiano (o Sportivo Italiano, campeão de 1985, vem como "C.S. Italiano").

**Regras:** o placar é o da RSSSF. A promoção contra a 2ª divisão e os desempates começam por "Desempate" e não contam na tabela; quem só joga desempates fica fora da classificação. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1913 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Independencia | - |
| 1914 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Charley | - |
| 1915 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Worcester de Montevideo | - |
| 1916 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Liverpool de Montevideo | - |
| 1917 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Miramar | - |
| 1918 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Fénix | - |
| 1919 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Lito | - |
| 1920 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colón de Montevideo | - |
| 1921 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bella Vista | - |
| 1922 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Capurro | - |
| 1923 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Belgrano de Montevideo | - |
| 1924 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Washington de Montevideo | - |
| 1926 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Tiro Federal de Montevideo | - |
| 1927 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Tiro Federal de Montevideo | - |
| 1928 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Oriental | - |
| 1930 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maroñas de Montevideo | - |
| 1931 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Juventud de Montevideo | - |
| 1932 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Última Hora de Montevideo | - |
| 1933 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Luz | - |
| 1934 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Artigas de Montevideo | - |
| 1935 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bolton Wanderers de Montevideo | - |
| 1936 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Uruguay Montevideo | - |
| 1937 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Miramar | - |
| 1938 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Artigas de Montevideo | - |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | San Carlos de Montevideo | - |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rosarino Central | - |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Olivol | - |
| 1942 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Fénix | - |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Danubio | - |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Olivol | - |
| 1945 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bahía de Montevideo | - |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Canillitas | - |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Artigas de Montevideo | - |
| 1948 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1949 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Fénix | - |
| 1950 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Uruguay Montevideo | - |
| 1951 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cerrito | - |
| 1952 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mar de Fondo | - |
| 1953 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Canillitas | - |
| 1954 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colón de Montevideo | - |
| 1955 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Uruguay Montevideo | - |
| 1956 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Progreso | - |
| 1957 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Uruguay Montevideo | - |
| 1958 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mar de Fondo | - |
| 1959 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bella Vista | - |
| 1960 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Huracán Buceo | - |
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mar de Fondo | - |
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Luz | - |
| 1963 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Progreso | - |
| 1964 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Platense de Montevideo | - |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Uruguay Montevideo | - |
| 1966 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rentistas | - |
| 1967 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Huracán Buceo | - |
| 1968 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alto Perú | - |
| 1969 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mar de Fondo | - |
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cerrito | - |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Misiones | - |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Salus | - |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Española | - |
| 1974 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Misiones | - |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Progreso | - |
| 1976 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Luz | - |
| 1977 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Salus | - |
| 1978 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Progreso | - |
| 1979 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Universidad Mayor de Montevideo | - |
| 1980 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Española | - |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Platense de Montevideo | - |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cerrito | - |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Huracán de Paso de la Arena | - |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Teresa | - |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Italiano de Montevideo | - |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | El Tanque Sisley | - |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Española | - |
| 1988 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colón de Montevideo | - |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Basáñez | - |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Huracán de Paso de la Arena | - |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Fénix | - |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Luz | - |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Uruguay Montevideo | - |
| 1994 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Platense de Montevideo | RSSSF (uru94) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventud de Las Piedras | - |
| 1996 | 9 | 32 (40) | 92 | 0 | 1 / 1 | Villa Española | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1997 | 10 | 57 (57) | 154 | 0 | 1 / 1 | El Tanque Sisley | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1998 | 9 | 45 (45) | 153 | 139 | 0 / 2 | Cerrito | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1999 | 11 | 63 (65) | 192 | 184 | 0 / 2 | Villa Teresa | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000 | 11 | 61 (61) | 198 | 194 | 1 / 1 | Colón de Montevideo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 9 | 40 (40) | 119 | 103 | 1 / 0 | La Luz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 | 8 | 41 (41) | 122 | 113 | 2 / 0 | Uruguay Montevideo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 | 7 | 39 (39) | 124 | 120 | 1 / 0 | La Luz | RSSSF (uru3-03) |
| 2004 | 7 | 45 (45) | 134 | 126 | 0 / 2 | Oriental de La Paz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 | 8 | 40 (40) | 133 | 45 | 2 / 0 | Platense de Montevideo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 | 9 | 46 (46) | 144 | 127 | 0 / 2 | Boston River | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007/08 | 7 | 39 (39) | 119 | 114 | 0 / 2 | Oriental de La Paz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008/09 | 12 | 133 (133) | 442 | 401 | 2 / 0 | Oriental de La Paz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009/10 | 13 | 146 (146) | 403 | 361 | 1 / 1 | Huracán de Paso de la Arena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010/11 | 13 | 144 (144) | 522 | 504 | 1 / 1 | Villa Teresa | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011/12 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Montevideo City Torque | - |
| 2012/13 | 4 | 12 (12) | 31 | 0 | 1 / 0 | Canadian | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013/14 | 11 | 69 (69) | 273 | 267 | 2 / 1 | Villa Española | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014/15 | 12 | 79 (79) | 235 | 206 | 1 / 2 | Oriental de La Paz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015/16 | 13 | 90 (90) | 308 | 305 | 3 / 0 | Cerrito | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 15 | 156 (156) | 441 | 258 | 3 / 0 | Albion de Montevideo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 16 | 154 (154) | 443 | 429 | 1 / 2 | Bella Vista | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 17 | 166 (166) | 492 | 477 | 3 / 0 | Rocha FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 18 | 86 (86) | 200 | 197 | 1 / 0 | Uruguay Montevideo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 21 | 129 (129) | 315 | 304 | 2 / 0 | Miramar Misiones | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 23 | 166 (166) | 397 | 388 | 4 / 0 | Tacuarembó | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 24 | 166 (166) | 425 | 423 | 6 / 0 | Colón de Montevideo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 26 | 166 (166) | 374 | 374 | 4 / 4 | Artigas de Montevideo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 27 | 154 (154) | 411 | 408 | 6 / 1 | Paysandú FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 29 | 276 (276) | 707 | 693 | 4 / 0 | Bella Vista | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1913

- só o campeão (lista da RSSSF)

### 1914

- só o campeão (lista da RSSSF)

### 1915

- só o campeão (lista da RSSSF)

### 1916

- só o campeão (lista da RSSSF)

### 1917

- só o campeão (lista da RSSSF)

### 1918

- só o campeão (lista da RSSSF)

### 1919

- só o campeão (lista da RSSSF)

### 1920

- só o campeão (lista da RSSSF)

### 1921

- só o campeão (lista da RSSSF)

### 1922

- só o campeão (lista da RSSSF)

### 1923

- só o campeão (lista da RSSSF)

### 1924

- só o campeão (lista da RSSSF) (uruexchamp.html; 1925 e 1929 sem torneio)

### 1926

- só o campeão (lista da RSSSF) (uruexchamp.html; 1925 e 1929 sem torneio)

### 1927

- só o campeão (lista da RSSSF)

### 1928

- só o campeão (lista da RSSSF) (uruexchamp.html; 1925 e 1929 sem torneio)

### 1930

- só o campeão (lista da RSSSF) (uruexchamp.html; 1925 e 1929 sem torneio)

### 1931

- só o campeão (lista da RSSSF)

### 1932

- só o campeão (lista da RSSSF)

### 1933

- só o campeão (lista da RSSSF)

### 1934

- só o campeão (lista da RSSSF)

### 1935

- só o campeão (lista da RSSSF)

### 1936

- só o campeão (lista da RSSSF)

### 1937

- só o campeão (lista da RSSSF)

### 1938

- só o campeão (lista da RSSSF)

### 1939

- só o campeão (lista da RSSSF)

### 1940

- só o campeão (lista da RSSSF)

### 1941

- só o campeão (lista da RSSSF)

### 1942

- só o campeão (lista da RSSSF)

### 1943

- só o campeão (lista da RSSSF)

### 1944

- só o campeão (lista da RSSSF)

### 1945

- só o campeão (lista da RSSSF)

### 1946

- só o campeão (lista da RSSSF)

### 1947

- só o campeão (lista da RSSSF)

### 1948

- campeonato não terminou (greve), sem campeão

### 1949

- só o campeão (lista da RSSSF)

### 1950

- só o campeão (lista da RSSSF)

### 1951

- só o campeão (lista da RSSSF)

### 1952

- só o campeão (lista da RSSSF)

### 1953

- só o campeão (lista da RSSSF)

### 1954

- só o campeão (lista da RSSSF)

### 1955

- só o campeão (lista da RSSSF)

### 1956

- só o campeão (lista da RSSSF)

### 1957

- só o campeão (lista da RSSSF)

### 1958

- só o campeão (lista da RSSSF)

### 1959

- só o campeão (lista da RSSSF)

### 1960

- só o campeão (lista da RSSSF)

### 1961

- só o campeão (lista da RSSSF)

### 1962

- só o campeão (lista da RSSSF)

### 1963

- só o campeão (lista da RSSSF)

### 1964

- só o campeão (lista da RSSSF)

### 1965

- só o campeão (lista da RSSSF)

### 1966

- só o campeão (lista da RSSSF)

### 1967

- só o campeão (lista da RSSSF)

### 1968

- só o campeão (lista da RSSSF)

### 1969

- só o campeão (lista da RSSSF)

### 1970

- só o campeão (lista da RSSSF)

### 1971

- só o campeão (lista da RSSSF)

### 1972

- só o campeão (lista da RSSSF)

### 1973

- só o campeão (lista da RSSSF)

### 1974

- só o campeão (lista da RSSSF)

### 1975

- só o campeão (lista da RSSSF)

### 1976

- só o campeão (lista da RSSSF)

### 1977

- só o campeão (lista da RSSSF)

### 1978

- só o campeão (lista da RSSSF)

### 1979

- só o campeão (lista da RSSSF)

### 1980

- só o campeão (lista da RSSSF)

### 1981

- só o campeão (lista da RSSSF)

### 1982

- só o campeão (lista da RSSSF)

### 1983

- só o campeão (lista da RSSSF)

### 1984

- só o campeão (lista da RSSSF)

### 1985

- só o campeão (lista da RSSSF)

### 1986

- só o campeão (lista da RSSSF)

### 1987

- só o campeão (lista da RSSSF)

### 1988

- só o campeão (lista da RSSSF)

### 1989

- só o campeão (lista da RSSSF)

### 1990

- só o campeão (lista da RSSSF)

### 1991

- só o campeão (lista da RSSSF)

### 1992

- só o campeão (lista da RSSSF)

### 1993

- só o campeão (lista da RSSSF)

### 1994

- só as tabelas (página anual da uru-1)

### 1995

- só o campeão (lista da RSSSF)

### 1996

- A página da RSSSF começa na 3ª rodada da 1ª fase: faltam as rodadas 1 e 2 (por isso a tabela da 1ª fase tem 1 ou 2 jogos a mais por clube).
- tabela publicada x jogos — uru96:780: Villa Española tabela [8, 8, 0, 0, 26, 4] jogos [6, 6, 0, 0, 23, 4] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — uru96:780: El Tanque Sisley tabela [8, 5, 2, 1, 14, 6] jogos [7, 4, 2, 1, 9, 6] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — uru96:780: Oriental de La Paz tabela [8, 5, 1, 2, 16, 5] jogos [6, 4, 1, 1, 11, 3] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — uru96:780: Salus tabela [8, 4, 1, 3, 12, 9] jogos [6, 2, 1, 3, 9, 9] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — uru96:780: Parque del Plata tabela [8, 3, 2, 3, 10, 5] jogos [6, 2, 2, 2, 8, 3] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — uru96:780: Alto Perú tabela [8, 3, 0, 5, 11, 22] jogos [6, 2, 0, 4, 9, 17] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — uru96:780: Huracán de Paso de la Arena tabela [8, 2, 2, 4, 5, 11] jogos [7, 2, 2, 3, 5, 10] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — uru96:780: Villa Teresa tabela [8, 0, 2, 6, 3, 13] jogos [6, 0, 2, 4, 3, 11] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — uru96:780: Albion de Montevideo tabela [8, 0, 2, 6, 2, 24] jogos [6, 0, 2, 4, 2, 16] — faltam 2 jogo(s) do clube na página

### 1997

- tabela publicada x jogos — uru97:686: Cerrito tabela [9, 3, 3, 3, 20, 16] jogos [9, 3, 3, 3, 20, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1998

- tabela publicada x jogos — uru98:1083: Villa Teresa tabela [7, 7, 0, 0, 17, 4] jogos [7, 6, 0, 1, 17, 7] — a diferença vem de Villa Teresa x Huracán de Paso de la Arena (1998-08-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — uru98:1083: Parque del Plata tabela [7, 3, 1, 3, 11, 15] jogos [6, 2, 1, 3, 8, 14] — a diferença vem de Alto Perú x Parque del Plata (1998-08-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — uru98:1083: Alto Perú tabela [7, 0, 2, 5, 8, 25] jogos [6, 0, 2, 4, 7, 22] — a diferença vem de Alto Perú x Parque del Plata (1998-08-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — uru98:1083: Huracán de Paso de la Arena tabela [7, 0, 1, 6, 5, 13] jogos [7, 1, 1, 5, 8, 13] — a diferença vem de Villa Teresa x Huracán de Paso de la Arena (1998-08-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — uru98:1198: Cerrito tabela [6, 3, 2, 1, 9, 7] jogos [8, 5, 2, 1, 16, 9] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — uru98:1198: Villa Teresa tabela [6, 3, 1, 2, 10, 5] jogos [8, 3, 1, 4, 12, 12] — sobram 2 jogo(s) do clube na página
- decidido fora de campo — Alto Perú Parque del Plata (1998-08-09): *
- decidido fora de campo — Villa Teresa 1-0 Huracán de Paso de la Arena (1998-08-09): *]  originally 1-1, awarded 1-3 to Parque del Plata due to Atlo Perú fielding an
- decidido fora de campo — Cerrito Parque del Plata (1998-09-27): awarded 2-0 to Cerrito since Parque
- decidido fora de campo — Villa Teresa Parque del Plata (1998-10-11): awarded 2-0 to Villa Teresa since Parque

### 1999

- tabela publicada x jogos — uru3-99:16: Uruguay Montevideo tabela [10, 6, 4, 0, 20, 7] jogos [8, 5, 3, 0, 19, 7] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — uru3-99:16: Oriental de La Paz tabela [10, 6, 3, 1, 15, 3] jogos [9, 6, 3, 0, 15, 2] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — uru3-99:16: Huracán de Paso de la Arena tabela [10, 5, 2, 3, 17, 14] jogos [9, 5, 1, 3, 17, 14] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — uru3-99:219: Villa Teresa tabela [6, 5, 1, 0, 14, 1] jogos [6, 4, 2, 0, 9, 0] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — uru3-99:219: Huracán de Paso de la Arena tabela [6, 2, 2, 2, 5, 10] jogos [5, 2, 2, 1, 5, 6] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — uru3-99:219: Oriental de La Paz tabela [6, 1, 2, 3, 7, 7] jogos [5, 1, 1, 3, 6, 6] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — uru3-99:219: Uruguay Montevideo tabela [6, 1, 1, 4, 7, 15] jogos [4, 0, 1, 3, 1, 9] — faltam 2 jogo(s) do clube na página
- linha de nota que repete o jogo Huracán de Paso de la Arena x Uruguay Montevideo (uru3-99:82): fica de fora
- linha de nota que repete o jogo Oriental de La Paz x Uruguay Montevideo (uru3-99:184): fica de fora
- linha de nota que repete o jogo Villa Teresa x Uruguay Montevideo (uru3-99:225): fica de fora
- linha de nota que repete o jogo Huracán de Paso de la Arena x Uruguay Montevideo (uru3-99:240): fica de fora
- linha de nota que repete o jogo Oriental de La Paz x Uruguay Montevideo (uru3-99:253): fica de fora
- linha de nota que repete o jogo Villa Teresa x Uruguay Montevideo (uru3-99:289): fica de fora
- linha de nota que repete o jogo Villa Teresa x Uruguay Montevideo (uru3-99:294): fica de fora
- decidido fora de campo — Villa Teresa Platense de Montevideo (1999-09-26): awarded 2-0, Platense did not play due to
- decidido fora de campo — Albion de Montevideo Platense de Montevideo (1999-10-03): awarded 2-0, Platense did not play due to
- decidido fora de campo — Boston River Platense de Montevideo (1999-10-10): awarded 2-0, Platense did not play due to
- decidido fora de campo — La Luz Platense de Montevideo (1999-10-17): awarded 2-0, Platense did not play due to

### 2000

- tabela publicada x jogos — uru3-00:20: Colón de Montevideo tabela [10, 6, 3, 1, 17, 10] jogos [10, 5, 3, 2, 17, 10] — a diferença vem de Colón de Montevideo x Platense de Montevideo (2000-09-02), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — uru3-00:20: Platense de Montevideo tabela [10, 4, 3, 3, 18, 7] jogos [10, 5, 3, 2, 18, 7] — a diferença vem de Colón de Montevideo x Platense de Montevideo (2000-09-02), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- decidido fora de campo — Colón de Montevideo Platense de Montevideo (2000-09-02): finished 0-2; points awarded to Colon (goals 0-2)

### 2001

- decidido fora de campo — Boston River Platense de Montevideo (2001-11-04): awarded 4-0; abandoned at half-time at

### 2002

- decidido fora de campo — Uruguay Montevideo Platense de Montevideo (2002-11-10): awarded 2-0, Platense dns
- decidido fora de campo — Boston River La Luz (2002-11-10): awarded 0-2, Boston River dns

### 2003

- decidido fora de campo — Parque del Plata Oriental de La Paz (2003-11-16): awarded 2-0, Oriental dns
- decidido fora de campo — Alto Perú Boston River (2003-11-30): awarded 2-0, Boston dns

### 2004

- tabela publicada x jogos — uru3-04:19: Mar de Fondo tabela [6, 4, 1, 1, 11, 3] jogos [7, 4, 2, 1, 12, 4] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru3-04:19: Oriental de La Paz tabela [6, 4, 1, 1, 10, 5] jogos [7, 4, 2, 1, 11, 6] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru3-04:135: Boston River tabela [6, 4, 1, 1, 17, 7] jogos [8, 5, 1, 2, 22, 12] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — uru3-04:135: Oriental de La Paz tabela [6, 4, 1, 1, 13, 8] jogos [8, 5, 1, 2, 18, 13] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — uru3-04:135: Alto Perú tabela [5, 0, 2, 3, 2, 12] jogos [5, 0, 2, 3, 1, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- não jogado — Alto Perú Mar de Fondo (s/d)

### 2005

- decidido fora de campo — Parque del Plata Alto Perú (2005-09-18): awarded 0-2, Parque dns

### 2006

- tabela publicada x jogos — uru3-06:25: Huracán Buceo tabela [6, 2, 0, 4, 6, 8] jogos [0, 0, 0, 0, 0, 0] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — uru3-06:25: Mar de Fondo tabela [5, 1, 0, 4, 3, 9] jogos [4, 0, 0, 4, 2, 9] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — uru3-06:140: Huracán Buceo tabela [5, 1, 2, 2, 7, 10] jogos [0, 0, 0, 0, 0, 0] — faltam 5 jogo(s) do clube na página
- não jogado — Huracán de Paso de la Arena Villa Española (2006-09-24)
- não jogado — Huracán Buceo Villa Española (2006-10-08)
- abandonado/suspenso, sem valer — Huracán de Paso de la Arena Boston River (2006-10-11): abandoned at 0-2 in 50'
- abandonado/suspenso, sem valer — Mar de Fondo Huracán de Paso de la Arena (2006-10-25): abandoned at 1-0 in 55' due
- não jogado — Boston River Mar de Fondo (2006-11-01): not played due to irrelevance
- decidido fora de campo — Parque del Plata Oriental de La Paz (2006-11-01): awarded 0-2, Parque del
- não jogado — Albion de Montevideo Parque del Plata (2006-12-10): not played due to irrelevance
- não jogado — Alto Perú Huracán de Paso de la Arena (2006-12-13): not played due to irrelevance
- não jogado — Oriental de La Paz Parque del Plata (2006-12-13): not played due to irrelevance

### 2007/08

- tabela publicada x jogos — uru3-08:27: Huracán Buceo tabela [6, 2, 1, 3, 7, 9] jogos [0, 0, 0, 0, 0, 0] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — uru3-08:120: Huracán Buceo tabela [6, 2, 2, 2, 10, 10] jogos [0, 0, 0, 0, 0, 0] — faltam 6 jogo(s) do clube na página
- decidido fora de campo — Albion de Montevideo Mar de Fondo (2007-10-21): awarded 2-0, Mar de Fondo dns

### 2008/09

- decidido fora de campo — Basáñez Coraceros Polo Club (2009-05-03): awarded 0-2; Basáñez suspended
- decidido fora de campo — Huracán de Paso de la Arena Basáñez (2009-05-17): awarded 2-0; Basáñez suspended
- decidido fora de campo — Basáñez Montevideo City Torque (2009-05-21): awarded 0-2; Basáñez suspended
- decidido fora de campo — Villa Teresa Basáñez (2009-05-31): awarded 2-0; Basáñez suspended
- decidido fora de campo — Basáñez Parque del Plata (2009-06-07): awarded 0-2; Basáñez suspended
- decidido fora de campo — Uruguay Montevideo Basáñez (2009-06-14): awarded 2-0; Basáñez suspended
- decidido fora de campo — Oriental de La Paz Platense de Montevideo (2009-06-14): awarded 3-1; originally 1-1,
- decidido fora de campo — Platense de Montevideo Basáñez (2009-07-05): awarded 2-0; Basáñez suspended
- decidido fora de campo — Basáñez Alto Perú (2009-07-11): awarded 0-2; Basáñez suspended
- decidido fora de campo — Basáñez Oriental de La Paz (2009-07-19): awarded 0-2; Basáñez suspended
- decidido fora de campo — Basáñez Mar de Fondo (2009-07-26): awarded 0-2; Basáñez suspended
- não jogado — Villa Teresa Platense de Montevideo (2009-07-26)

### 2009/10

- tabela publicada x jogos — uru2010:1438: Huracán de Paso de la Arena tabela [11, 8, 3, 0, 22, 4] jogos [12, 9, 3, 0, 24, 4] — a outra tabela publicada (uru2010) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — uru2010:1438: Uruguay Montevideo tabela [11, 8, 3, 0, 19, 5] jogos [12, 8, 3, 1, 19, 7] — a outra tabela publicada (uru2010) fecha com os jogos: o erro é desta tabela
- anulado — Basáñez 2-1 Alto Perú (2009-09-27): annulled
- anulado — Mar de Fondo 0-4 Basáñez (2009-10-04): annulled
- anulado — Basáñez 0-3 Villa Teresa (2009-10-18): annulled
- anulado — Colón de Montevideo 1-1 Basáñez (2009-10-29): annulled
- não jogado — Huracán de Paso de la Arena Basáñez (2009-11-01)
- não jogado — Basáñez Coraceros Polo Club (2009-11-08)
- não jogado — Albion de Montevideo Basáñez (2009-11-22)
- não jogado — Basáñez Parque del Plata (2009-12-02)
- não jogado — Basáñez Montevideo City Torque (2009-12-13)
- não jogado — Platense de Montevideo Basáñez (2009-12-17)
- decidido fora de campo — Villa Teresa Parque del Plata (2009-12-17): awarded 3-0, Parque dns
- não jogado — Mar de Fondo Platense de Montevideo (2009-12-27)
- decidido fora de campo — Coraceros Polo Club Huracán de Paso de la Arena (2009-12-27): awarded 0-3, Coraceros dns
- decidido fora de campo — Parque del Plata Albion de Montevideo (2009-12-27): awarded 0-3, Parque dns
- não jogado — Terremoto Basáñez (2009-12-27)
- decidido fora de campo — Alto Perú Mar de Fondo (2009-12-30): awarded 3-0, Mar de Fondo dns
- decidido fora de campo — Platense de Montevideo Coraceros Polo Club (2009-12-30): awarded 3-0, Coraceros dns
- não jogado — Basáñez Uruguay Montevideo (2009-12-30)
- decidido fora de campo — Platense de Montevideo Uruguay Montevideo (2010-04-11): awarded 4-7; originally 4-4; Santiago Pereyra 1, Gustavo Toranza 3,  Platense used suspended players
- decidido fora de campo — Terremoto Villa Teresa (2010-07-24): awarded 0-3, Terremoto dns

### 2010/11

- tabela publicada x jogos — uru2011:1288: Alto Perú tabela [12, 3, 3, 6, 19, 24] jogos [11, 2, 3, 6, 17, 24] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2011:1288: Albion de Montevideo tabela [12, 1, 1, 10, 6, 37] jogos [11, 1, 1, 9, 6, 35] — faltam 1 jogo(s) do clube na página
- decidido fora de campo — Parque del Plata Mar de Fondo (2010-12-19): awarded 2-0, match not played

### 2011/12

- sem ocorrências

### 2012/13

- sem ocorrências

### 2013/14

- tabela publicada x jogos — uru2014:1656: Villa Española tabela [16, 13, 1, 2, 42, 13] jogos [18, 15, 1, 2, 47, 16] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — uru2014:1656: Oriental de La Paz tabela [16, 11, 1, 4, 46, 21] jogos [18, 11, 1, 6, 49, 26] — sobram 2 jogo(s) do clube na página

### 2014/15

- tabela publicada x jogos — uru2015:1474: Basáñez tabela [11, 8, 2, 1, 30, 10] jogos [12, 8, 2, 2, 31, 12] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2015:1474: Oriental de La Paz tabela [11, 8, 2, 1, 27, 10] jogos [12, 9, 2, 1, 29, 11] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2015:1733: Oriental de La Paz tabela [17, 12, 3, 2, 38, 14] jogos [18, 13, 3, 2, 40, 15] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2015:1733: Basáñez tabela [17, 10, 4, 3, 40, 22] jogos [18, 10, 4, 4, 41, 24] — sobram 1 jogo(s) do clube na página
- decidido fora de campo — Albion de Montevideo Platense de Montevideo (2014-11-20): awarded 3-0
- decidido fora de campo — Uruguay Montevideo Platense de Montevideo (2014-11-23): awarded 3-0
- decidido fora de campo — Platense de Montevideo Mar de Fondo (2014-12-04): awarded 0-3
- decidido fora de campo — Alto Perú Platense de Montevideo (2014-12-06): awarded 3-0
- decidido fora de campo — Artigas de Montevideo Platense de Montevideo (2014-12-14): awarded 3-0

### 2015/16

- W.O./pontos para o visitante — Alto Perú 2-2 Potencia (2015-11-07): awarded 2-2 win to Potencia due to ineligibly
- decidido fora de campo — Cerrito Mar de Fondo (2015-12-20): awarded 3-0, Mar de Fondo dns

### 2017

- abandonado/suspenso, sem valer — Platense de Montevideo Parque del Plata (2017-08-13): abandoned at 1-0 in 65' as fence collapsed
- abandonado/suspenso, sem valer — Uruguay Montevideo Albion de Montevideo (2017-10-15): abandoned at 1-2 in 67'

### 2018

- tabela publicada x jogos — uru2018:1935: Bella Vista tabela [7, 4, 3, 0, 11, 6] jogos [8, 4, 4, 0, 12, 7] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2018:1935: Colón de Montevideo tabela [7, 4, 3, 0, 11, 6] jogos [8, 4, 4, 0, 12, 7] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2018:2053: Bella Vista tabela [22, 16, 4, 2, 42, 14] jogos [23, 16, 5, 2, 43, 15] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2018:2053: Colón de Montevideo tabela [22, 15, 6, 1, 43, 20] jogos [23, 15, 7, 1, 44, 21] — sobram 1 jogo(s) do clube na página
- decidido fora de campo — Los Halcones Huracán Buceo (2018-05-13): awarded 3-0; Huracán Buceo suspended for
- abandonado/suspenso, sem valer — La Luz Colón de Montevideo (2018-09-22): abandoned at 2-1 in 89'
- abandonado/suspenso, sem valer — Uruguay Montevideo Huracán de Paso de la Arena (2018-10-21): abandoned at 0-1 in 73' for security reasons

### 2019

- sem ocorrências

### 2020

- W.O./pontos para o mandante — Oriental de La Paz 0-1 Platense de Montevideo (2020-09-05): awarded 0-1 win to Oriental; goals stood
- W.O./pontos para o visitante — Los Halcones 2-2 Salus (2020-09-06): awarded 2-2 win to Salus; goals stood
- W.O./pontos para o mandante — Alto Perú 2-3 Mar de Fondo (2020-10-21): awarded 2-3 win to Alto Perú; goals stood
- W.O./pontos para o mandante — Basáñez 3-3 Platense de Montevideo (2020-10-24): awarded 3-3 win to Basáñez; goals stood

### 2021

- Segunda Fase em turno único com os pontos e os gols trazidos da Primera Fase (os do Grupo A multiplicados por 10/9): as tabelas dela somam as duas fases e ficam fora da conferência.
- tabela uru2021:1696 fora da conferência: tabela de início da Segunda Fase (pontos e gols trazidos da Primera Fase, sem jogos)
- tabela uru2021:1785 fora da conferência: tabela final da Segunda Fase com os pontos e os gols trazidos da Primera Fase (ajustados)

### 2022

- W.O./pontos para o visitante — Artigas de Montevideo 0-0 Canadian (2022-07-28): win awarded to Canadian; goal records unchanged
- W.O./pontos para o mandante — Huracán Buceo 2-3 Artigas de Montevideo (2022-07-31): win awarded to Huracán Buceo; goal records unchanged
- W.O./pontos para o visitante — Canadian 1-1 Mar de Fondo (2022-10-02): win awarded to Mar de Fondo; goal records unchanged

### 2023

- abandonado/suspenso, sem valer — Cooper Villa Española (2023-07-01): abandoned at 0-0 in 68' due to insufficient

### 2024

- tabela publicada x jogos — uru2024:1851: Villa Española tabela [10, 6, 3, 1, 20, 7] jogos [12, 6, 5, 1, 22, 9] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — uru2024:1861: Frontera Rivera tabela [10, 6, 2, 2, 22, 4] jogos [11, 6, 2, 3, 22, 5] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2024:1871: Villa Teresa tabela [10, 5, 5, 0, 13, 3] jogos [11, 5, 6, 0, 13, 3] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2024:2433: Central Español tabela [15, 9, 5, 1, 24, 13] jogos [16, 10, 5, 1, 26, 14] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2024:2433: Bella Vista tabela [15, 9, 4, 2, 21, 10] jogos [16, 9, 4, 3, 22, 12] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2024:2433: Deportivo Colonia tabela [15, 7, 5, 3, 20, 8] jogos [17, 8, 6, 3, 23, 10] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — uru2024:2433: Frontera Rivera tabela [15, 7, 3, 5, 26, 10] jogos [16, 7, 3, 6, 26, 11] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2024:2433: Villa Española tabela [15, 6, 6, 3, 22, 11] jogos [17, 6, 8, 3, 24, 13] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — uru2024:2433: Villa Teresa tabela [15, 6, 6, 3, 21, 16] jogos [16, 6, 7, 3, 21, 16] — sobram 1 jogo(s) do clube na página
- W.O./pontos para o mandante — Alto Perú 0-2 Deportivo Italiano de Montevideo (2024-06-23): awarded win to Alto Perú (goal records unchanged)
- W.O./pontos para o mandante — Central Español 1-2 Artigas de Montevideo (2024-11-10): awarded win to Central Español (goal records unchanged)

### 2025

- tabela publicada x jogos — uru2025:2506: Paysandú FC tabela [14, 11, 3, 0, 24, 6] jogos [17, 13, 4, 0, 32, 7] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — uru2025:2506: Huracán de Paso de la Arena tabela [14, 10, 1, 3, 24, 9] jogos [15, 10, 1, 4, 24, 14] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2025:2506: Bella Vista tabela [14, 10, 0, 4, 45, 11] jogos [15, 10, 0, 5, 45, 13] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — uru2025:2506: Durazno FC tabela [14, 9, 0, 5, 34, 15] jogos [16, 10, 1, 5, 36, 16] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — uru2025:2506: Deportivo Italiano de Montevideo tabela [14, 7, 5, 2, 27, 8] jogos [15, 7, 5, 3, 27, 9] — sobram 1 jogo(s) do clube na página
- W.O./pontos para o mandante — Sud América 0-0 Alto Perú (2025-06-08): awarded 0-0 win to Sud América; originally 0-0,
- decidido fora de campo — Deportivo Colonia Alto Perú (2025-07-27): awarded 3-0; Alto Perú showed with 2 players

### 2026

- Torneo Inicial (três séries e mata-mata) e Torneo Final (turno único entre os 6 primeiros de cada série): a última rodada do Torneo Final e o Segundo Ascenso ainda sem resultado na página (D-30); os Repechajes foram cancelados.
- W.O./pontos para o mandante — Alto Perú 0-0 Cooper (2026-05-02): awarded 0-0 win to Alto Perú; Cooper
- W.O./pontos para o visitante — Bella Vista 3-0 Los Halcones (2026-05-02): awarded win to Halcones (goal records unchanged) Elián Osvaldo Peralta Villamayor 8,     because Bella Vista used suspended technical director
- W.O./pontos para o visitante — Cooper 0-0 Deportivo Italiano de Montevideo (2026-05-10): awarded 0-0 win to Italiano
- W.O./pontos para o mandante — Deutscher FK 0-0 Cooper (2026-05-17): awarded 0-0 win to Deutscher FK
- W.O./pontos para o mandante — Bella Vista 0-0 Cooper (2026-05-24): awarded 0-0 win to Bella Vista
- W.O./pontos para o visitante — Cooper 0-0 Rocha FC (2026-06-01): awarded 0-0 win to Rocha
- W.O./pontos para o mandante — Rampla Juniors 0-0 Cooper (2026-06-08): awarded 0-0 win to Rampla Juniors
- W.O./pontos para o visitante — Cooper 0-0 Mar de Fondo (2026-06-14): awarded 0-0 win to Mar de Fondo
- abandonado/suspenso, sem valer — Villa Teresa Villa Española (2026-06-14): abandoned at 0-1 in 63' due to injury player
- W.O./pontos para o visitante — Cooper 0-0 Frontera Rivera (2026-06-21): awarded 0-0 win to Frontera Rivera
- W.O./pontos para o mandante — Los Halcones 0-0 Cooper (2026-06-28): awarded 0-0 win to Halcones
- decidido fora de campo — Artigas de Montevideo Rampla Juniors (2026-10-21): awarded 3-0, Rampla dns
- decidido fora de campo — Deportivo Italiano de Montevideo Sud América (2026-11-14): awarded 3-0, Sud América forfeited
- decidido fora de campo — Deutscher FK Sud América (s/d): awarded 3-0, Sud América forfeited
- decidido fora de campo — Deportivo Colonia Salus (s/d): awarded 3-0, Salus forfeited

