# 2ª divisão peruana (Segunda División, Segunda Profesional, Liga2) — coleta de dados

Gerado por `python coleta/per-2/importar.py`. Pacote em `data/coleta/per-2/pacote/`.

**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível de cada época, de 1912 a 2026. **Edições:** 103, uma por título da lista de campeões da RSSSF (`peru2champ.html`): as ligas de Lima até 1972 (Segunda División, División Intermedia, Primera División B, Segunda División), a Segunda División de 1983 a 1987 e a Intermedia de 1984 e 1985 (na lista da Región IX; a Wikipédia em espanhol conta esses campeões como da 2ª divisão), a Segunda Profesional (1988-2018) e a Liga2 (2019 em diante). Os anos com dois campeões na lista (1949, 1986, 1987) viram duas edições ("1949 I" e "1949 II"), como a col-2 em 2025 (decisão do Guilherme). Fora: a Copa Perú (torneio amador nacional, à parte) e a Región IX de 1973 a 1983 (fase regional da Copa Perú). Sem torneio: 1921, 1927, 1937-1938, 1941-1942 e 1973-1982.

**Edições sem jogos (74):** 1912 a 1997: o campeão (e o vice até 1934) da lista; 1983 e 1993 a 1997 com as tabelas da RSSSF.

**Divergências com a Wikipédia em espanhol (fica a RSSSF):** 1929 (RSSSF Sportivo Uruguay, Wikipédia Lawn Tennis), 1936 (Telmo Carbajo x Deportivo Municipal), 1940 (Telmo Carbajo x Santiago Barranco e Telmo Carbajo); a Wikipédia dá campeões em 1937, 1938, 1941, 1942 e 1973, anos sem torneio na RSSSF; em 1949, 1986 e 1987 dá um campeão só.

**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/per-1/rsssf/`): base de jogos de 1998 a 2026, com fases, grupos, rodadas, datas e autores dos gols, e tabelas publicadas (conferência). Wikipédia em espanhol (`data/coleta/per-2/wikipedia/`): a ficha de cada temporada é a segunda fonte do campeão e do vice e a fonte do artilheiro.

**Clubes:** a identidade segue a da per-1 (`coleta/per-1/clubes_per.py`); os clubes que só jogaram a 2ª divisão estão em `coleta/per-2/clubes_per2.py`. Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF. A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 2 até 1992 e 3 a partir de 1993.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1912 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Grau No. 1 | - |
| 1913 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Fry | - |
| 1914 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sport José Gálvez | - |
| 1915 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sport Juan Bielovucic | - |
| 1916 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alianza Chorrillos | - |
| 1917 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Lima | - |
| 1918 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sport Sáenz Peña | - |
| 1919 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Teniente Ruiz | - |
| 1920 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Barranco | - |
| 1922 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Peruano | - |
| 1923 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Association FBC | - |
| 1924 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Lima | - |
| 1925 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Teniente Ruiz | - |
| 1926 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Asociación Alianza | - |
| 1928 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Tabaco | - |
| 1929 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Uruguay | - |
| 1930 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alianza Frigorífico | - |
| 1931 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mariscal Sucre | - |
| 1932 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mariscal Sucre | - |
| 1933 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Carbone | - |
| 1934 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sport Progreso | - |
| 1936 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Telmo Carbajo | - |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alianza Lima | - |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Telmo Carbajo | - |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Telmo Carbajo | - |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ciclista Lima | - |
| 1945 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santiago Barranco | - |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ciclista Lima | - |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jorge Chávez | - |
| 1948 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Centro Iqueño | - |
| 1949 I | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ciclista Lima | - |
| 1949 II | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jorge Chávez | - |
| 1950 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Callao | - |
| 1951 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Asociación Chorrillos | - |
| 1952 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Callao | - |
| 1953 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Carlos Concha | - |
| 1954 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Callao | - |
| 1955 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Carlos Concha | - |
| 1956 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Porvenir Miraflores | - |
| 1957 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mariscal Castilla | - |
| 1958 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión América | - |
| 1959 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mariscal Sucre | - |
| 1960 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defensor Lima | - |
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | KDT Nacional | - |
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mariscal Sucre | - |
| 1963 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Carlos Concha | - |
| 1964 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defensor Arica | - |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mariscal Sucre | - |
| 1966 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Porvenir Miraflores | - |
| 1967 | 0 | 0 (0) | 0 | 0 | 0 / 0 | KDT Nacional | - |
| 1968 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Municipal | - |
| 1969 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo SIMA | - |
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Olímpico | - |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo SIMA | - |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Chalaco | - |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Gonzales Prada | RSSSF (peru83) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Gonzales Prada | - |
| 1984 Intermedia | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo San Agustín | - |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alcides Vigo | - |
| 1985 Intermedia | 0 | 0 (0) | 0 | 0 | 0 / 0 | Guardia Republicana | - |
| 1986 I | 0 | 0 (0) | 0 | 0 | 0 / 0 | AELU | - |
| 1986 II | 0 | 0 (0) | 0 | 0 | 0 / 0 | Internazionale de San Borja | - |
| 1987 I | 0 | 0 (0) | 0 | 0 | 0 / 0 | AELU | - |
| 1987 II | 0 | 0 (0) | 0 | 0 | 0 / 0 | Guardia Republicana | - |
| 1988 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defensor Lima | - |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sport Boys | - |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Hijos de Yurimaguas | - |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Enrique Lau Chun | - |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Huaral | - |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ciclista Lima | RSSSF (peru93) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Huaral | RSSSF (peru94) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Guardia Republicana | RSSSF (peru95) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alcides Vigo | RSSSF (peru96) |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Lawn Tennis | RSSSF (peru97) |
| 1998 | 11 | 57 (57) | 133 | 0 | 1 / 0 | Hijos de Yurimaguas | RSSSF (peru98) |
| 1999 | 12 | 133 (132) | 292 | 0 | 1 / 0 | América Cochahuayco | RSSSF (peru99) |
| 2000 | 14 | 157 (157) | 394 | 165 | 0 / 1 | Deportivo Coopsol | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 18 | 241 (241) | 605 | 334 | 0 / 1 | Alcides Vigo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 | 16 | 240 (240) | 734 | 400 | 1 / 0 | Unión Huaral | RSSSF (peru02) |
| 2003 | 13 | 156 (156) | 373 | 334 | 1 / 0 | Sport Coopsol | RSSSF (peru03) |
| 2004 | 12 | 132 (132) | 359 | 341 | 1 / 0 | Olímpico Somos Perú | RSSSF (peru04) |
| 2005 | 12 | 132 (132) | 342 | 334 | 1 / 0 | Olímpico Somos Perú | RSSSF (peru05) |
| 2006 | 12 | 132 (132) | 319 | 319 | 2 / 0 | Deportivo Municipal | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 | 11 | 111 (111) | 278 | 257 | 1 / 0 | César Vallejo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 | 11 | 135 (135) | 313 | 0 | 0 / 1 | Total Chalaco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 | 12 | 132 (132) | 367 | 0 | 1 / 0 | Sport Boys | RSSSF (peru09) |
| 2010 | 10 | 90 (90) | 271 | 0 | 1 / 0 | Cobresol | RSSSF (peru2010) |
| 2011 | 10 | 131 (131) | 384 | 0 | 0 / 1 | José Gálvez | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012 | 10 | 90 (90) | 242 | 0 | 0 / 1 | Pacífico FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 | 14 | 182 (182) | 478 | 0 | 0 / 1 | Los Caimanes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 | 16 | 240 (240) | 602 | 0 | 1 / 0 | Deportivo Municipal | RSSSF (peru2014) |
| 2015 | 12 | 132 (132) | 353 | 0 | 1 / 0 | Comerciantes Unidos | RSSSF (peru2015) |
| 2016 | 16 | 241 (241) | 639 | 0 | 1 / 0 | Academia Cantolao | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 15 | 211 (209) | 725 | 0 | 0 / 1 | Sport Boys | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 15 | 224 (224) | 739 | 0 | 1 / 0 | César Vallejo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 12 | 140 (140) | 424 | 0 | 0 / 1 | Cienciano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 10 | 48 (48) | 144 | 0 | 1 / 0 | Alianza Atlético | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 12 | 137 (137) | 416 | 0 | 0 / 3 | Atlético Grau | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 13 | 156 (156) | 434 | 0 | 3 / 0 | Cusco FC | RSSSF (peru2022) |
| 2023 | 14 | 192 (192) | 531 | 0 | 1 / 0 | Comerciantes Unidos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 16 | 193 (193) | 536 | 0 | 4 / 2 | Alianza Universidad | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 15 | 170 (170) | 429 | 0 | 3 / 2 | FC Cajamarca | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 18 | 194 (194) | 499 | 0 | 6 / 1 | Universidad San Martín | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1912

- só o campeão e o vice (lista da RSSSF)

### 1913

- só o campeão e o vice (lista da RSSSF)

### 1914

- só o campeão e o vice (lista da RSSSF)

### 1915

- só o campeão e o vice (lista da RSSSF)

### 1916

- só o campeão e o vice (lista da RSSSF)

### 1917

- só o campeão e o vice (lista da RSSSF)

### 1918

- só o campeão e o vice (lista da RSSSF)

### 1919

- só o campeão e o vice (lista da RSSSF)

### 1920

- só o campeão e o vice (lista da RSSSF)

### 1922

- só o campeão e o vice (lista da RSSSF)

### 1923

- só o campeão e o vice (lista da RSSSF)

### 1924

- só o campeão e o vice (lista da RSSSF)

### 1925

- só o campeão e o vice (lista da RSSSF)

### 1926

- só o campeão e o vice (lista da RSSSF)

### 1928

- só o campeão e o vice (lista da RSSSF)

### 1929

- A lista da RSSSF dá o Sportivo Uruguay (División Intermedia); a Wikipédia em espanhol dá o Lawn Tennis ("Primera División B"): fica a RSSSF.
- só o campeão e o vice (lista da RSSSF)

### 1930

- só as tabelas (RSSSF)

### 1931

- só o campeão e o vice (lista da RSSSF)

### 1932

- só o campeão e o vice (lista da RSSSF)

### 1933

- só as tabelas (RSSSF)

### 1934

- só o campeão e o vice (lista da RSSSF)

### 1936

- A lista da RSSSF dá o Telmo Carbajo; a Wikipédia em espanhol dá o Deportivo Municipal: fica a RSSSF.
- só o campeão (lista da RSSSF)

### 1939

- só o campeão (lista da RSSSF)

### 1940

- A lista da RSSSF dá o Telmo Carbajo; a Wikipédia em espanhol dá dois campeões (Santiago Barranco, de Lima, e Telmo Carbajo, do Callao): fica a RSSSF.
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

- só o campeão (lista da RSSSF)

### 1949 I

- A lista da RSSSF dá dois campeões, Ciclista Lima e Jorge Chávez (a Wikipédia em espanhol dá só o Jorge Chávez): uma edição por campeão (decisão do Guilherme, 16/12/2026).
- dois campeões na lista da RSSSF (Ciclista Lima e Jorge Chávez): uma edição por campeão; a Wikipédia em espanhol dá só o Jorge Chávez

### 1949 II

- A lista da RSSSF dá dois campeões, Ciclista Lima e Jorge Chávez (a Wikipédia em espanhol dá só o Jorge Chávez): uma edição por campeão (decisão do Guilherme, 16/12/2026).
- dois campeões na lista da RSSSF (Ciclista Lima e Jorge Chávez): uma edição por campeão; a Wikipédia em espanhol dá só o Jorge Chávez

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

### 1983

- Segunda División "experimental": só a tabela final da RSSSF.
- só as tabelas (RSSSF)
- rebaixados: Lawn Tennis (fontes: Wikipédia)

### 1984

- só o campeão (lista da RSSSF)

### 1984 Intermedia

- A Intermedia de 1984 ("Intermedia A Metropolitano") está na lista da Región IX da RSSSF; a Wikipédia em espanhol dá o campeão (Asociación Deportiva San Agustín) como da 2ª divisão.
- a Intermedia de 1984, na lista da Región IX da RSSSF; a Wikipédia em espanhol dá o campeão como da 2ª divisão

### 1985

- só o campeão (lista da RSSSF)

### 1985 Intermedia

- a Intermedia de 1985, na lista da Región IX da RSSSF; a Wikipédia em espanhol dá o campeão como da 2ª divisão

### 1986 I

- A lista da RSSSF dá dois campeões, Deportivo AELU e Internazionale Cantolao (a Wikipédia em espanhol dá só o Internazionale San Borja): uma edição por campeão.
- dois campeões na lista da RSSSF: uma edição por campeão

### 1986 II

- A lista da RSSSF dá dois campeões, Deportivo AELU e Internazionale Cantolao (a Wikipédia em espanhol dá só o Internazionale San Borja): uma edição por campeão.
- dois campeões na lista da RSSSF: uma edição por campeão

### 1987 I

- A lista da RSSSF dá dois campeões, Deportivo AELU e Guardia Republicana (a Wikipédia em espanhol dá só o AELU): uma edição por campeão.
- dois campeões na lista da RSSSF: uma edição por campeão

### 1987 II

- A lista da RSSSF dá dois campeões, Deportivo AELU e Guardia Republicana (a Wikipédia em espanhol dá só o AELU): uma edição por campeão.
- dois campeões na lista da RSSSF: uma edição por campeão

### 1988

- só o campeão e o vice (lista da RSSSF)

### 1989

- só o campeão e o vice (lista da RSSSF)

### 1990

- só o campeão e o vice (lista da RSSSF)

### 1991

- só o campeão e o vice (lista da RSSSF)

### 1992

- só o campeão e o vice (lista da RSSSF)

### 1993

- só as tabelas (RSSSF)
- rebaixados: AELU, Octavio Espinosa (fontes: Wikipédia)

### 1994

- só as tabelas (RSSSF)
- rebaixados: José Carlos Mariátegui, Juventud La Palma (fontes: Wikipédia)

### 1995

- só as tabelas (RSSSF)
- rebaixados das fontes não reconhecidos como clube desta edição: Municipal de Chorrillos (Deportivo Municipal, fora da edição)

### 1996

- só as tabelas (RSSSF)
- rebaixados das fontes não reconhecidos como clube desta edição: Santa Marina Norte
- rebaixados: Virgen de Chapi (fontes: Wikipédia)

### 1997

- só as tabelas (RSSSF)
- rebaixados: Ciclista Lima, Defensor Lima, Deportivo San Agustín, Unión Supe (fontes: Wikipédia)

### 1998

- O playoff da promoção (Deportivo Municipal 4-1 Hijos de Yurimaguas) e o do rebaixamento (Deportivo Zúñiga x Virgen de Chapi) vêm com a data e a cidade antes do jogo: as linhas foram reescritas no formato do leitor.
- rebaixados: Deportivo Zúñiga (fontes: Wikipédia e RSSSF)

### 1999

- não jogado — Bella Esperanza Hijos de Yurimaguas (1999-10-09)

### 2000

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru00:1073: América Cochahuayco tabela [24, 12, 5, 7, 34, 27] jogos [3, 2, 0, 1, 3, 2] — faltam 21 jogo(s) do clube na página

### 2001

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru01:919: Olímpico Somos Perú tabela [30, 9, 5, 16, 32, 48] jogos [25, 7, 3, 15, 23, 40] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — peru01:919: Deportivo Yurimaguas tabela [30, 3, 8, 19, 24, 56] jogos [1, 0, 0, 1, 1, 2] — faltam 29 jogo(s) do clube na página

### 2002

- rebaixados: Bella Esperanza, Guardia Republicana, Lawn Tennis (fontes: RSSSF)

### 2003

- rebaixados: América Cochahuayco (fontes: RSSSF)
- decidido fora de campo — Alcides Vigo Sport Coopsol (2003-06-07): not played, awarded 0-2
- decidido fora de campo — América Cochahuayco Somos Aduanas (2003-06-07): not played, awarded 0-2

### 2004

- rebaixados: Alcides Vigo (fontes: RSSSF)

### 2005

- rebaixados: AELU, Somos Aduanas, Unión de Campeones, Virgen de Chapi (fontes: RSSSF)
- decidido fora de campo — AELU Somos Aduanas (2005-09-17): awarded 2-0; abandoned at

### 2006

- A "Liga Distrital de Arequipa" da página (linha 1298 em diante, a base da Copa Perú) fica de fora.
- rebaixados: Defensor Villa del Mar, Deportivo Curibamba (fontes: RSSSF)

### 2007

- rebaixados: Alfonso Ugarte, Unión Huaral (fontes: RSSSF)
- decidido fora de campo — La Peña Sporting América Cochahuayco (2007-07-21): awarded 0-2
- não jogado — Olímpico Somos Perú Hijos de Acosvinchos (2007-09-16)
- decidido fora de campo — Alfonso Ugarte Hijos de Acosvinchos (2007-10-07): awarded 0-2, Ugarte dns
- decidido fora de campo — Alfonso Ugarte Universidad San Marcos (2007-10-14): awarded 0-2, Ugarte dns
- decidido fora de campo — Olímpico Somos Perú Alfonso Ugarte (2007-10-28): awarded 2-0
- decidido fora de campo — Alfonso Ugarte América Cochahuayco (2007-11-03): awarded 0-2
- decidido fora de campo — La Peña Sporting Alfonso Ugarte (2007-11-11): awarded 2-0

### 2008

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru08:1129: Ayacucho tabela [27, 14, 8, 5, 36, 20] jogos [17, 9, 5, 3, 18, 9] — faltam 10 jogo(s) do clube na página
- rebaixados: UTC (fontes: RSSSF)
- decidido fora de campo — UTC América Cochahuayco (2008-10-26): awarded 0-2, originally 2-0
- decidido fora de campo — Hijos de Acosvinchos La Peña Sporting (2008-11-16): awarded 2-0, La Peña dns

### 2009

- A "Liga Superior del Departamento de Arequipa" e a "Liga Distrital de Callao" da página (linha 1421 em diante) ficam de fora.
- rebaixados: Deportivo Municipal, Real Academia (fontes: RSSSF)

### 2010

- rebaixados: Tecnológico Suiza Campo Verde (fontes: RSSSF)
- decidido fora de campo — Deportivo Coopsol Tecnológico Suiza Campo Verde (2010-07-17): awarded 3-0, Campo Verde dns
- decidido fora de campo — Deportivo Coopsol Universidad San Marcos (2010-08-07): awarded 3-0; abandoned at 1-1

### 2011

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2011:706: Atlético Torino tabela [26, 9, 3, 14, 19, 39] jogos [26, 9, 3, 14, 19, 36] — a diferença vem de Atlético Torino x Hijos de Acosvinchos (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — peru2011:706: Hijos de Acosvinchos tabela [26, 8, 3, 15, 28, 46] jogos [26, 8, 3, 15, 28, 43] — a diferença vem de Atlético Torino x Hijos de Acosvinchos (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — peru2011:706: Universidad San Marcos tabela [26, 7, 6, 13, 39, 56] jogos [27, 8, 6, 13, 44, 57] — a diferença vem de Universidad San Marcos x Atlético Torino (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — peru2011:706: Universitario de América tabela [26, 6, 6, 14, 29, 35] jogos [25, 5, 6, 14, 24, 34] — a diferença vem de Universitario de América x Hijos de Acosvinchos (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: Universitario de América (fontes: RSSSF)
- decidido fora de campo — Atlético Torino Hijos de Acosvinchos (s/d): Torino and Acosvinchos were both awarded a 0-3 loss by the ADFP-SD
- decidido fora de campo — José Gálvez Atlético Torino (s/d): awarded 3-0, as Torino were suspended for financial reasons
- decidido fora de campo — Atlético Torino Atlético Minero (s/d): awarded 0-3, as Torino were suspended for financial reasons
- decidido fora de campo — Universidad San Marcos Atlético Torino (s/d): awarded 3-0, as Torino were suspended for financial reasons
- decidido fora de campo — Atlético Torino Alianza Unicachi (s/d): awarded 0-3, as Torino were suspended for financial reasons
- decidido fora de campo — Atlético Torino Sport Áncash (s/d): awarded 0-3, as Torino were suspended for financial reasons
- decidido fora de campo — Atlético Torino Deportivo Coopsol (s/d): awarded 0-3, as Torino were suspended for financial reasons
- decidido fora de campo — Alianza Unicachi Universitario de América (s/d): awarded 0-3, as Unicachi did not meet deliver airplane tickets
- decidido fora de campo — Hijos de Acosvinchos Atlético Torino (s/d): awarded 3-0, as Torino were suspended for financial reasons
- decidido fora de campo — Coronel Bolognesi Alianza Unicachi (s/d): awarded 0-3, as Bolognesi were suspended for financial reasons
- decidido fora de campo — Alianza Unicachi José Gálvez (s/d): awarded 0-3, as Unicachi did not meet deliver airplane tickets
- decidido fora de campo — Coronel Bolognesi José Gálvez (s/d): awarded 0-3, as Bolognesi were suspended for financial reasons
- decidido fora de campo — Coronel Bolognesi Universidad San Marcos (s/d): awarded 3-0, as San Marcos don’t played for players strike
- decidido fora de campo — Alianza Unicachi Sport Áncash (s/d): awarded 3-0, as Ancash were suspended for financial reasons
- decidido fora de campo — Sport Áncash Atlético Minero (s/d): awarded 0-3, as Ancash were suspended for financial reasons
- decidido fora de campo — Universitario de América Hijos de Acosvinchos (s/d): awarded 3-0, as Acosvinchos were suspended for financial reasons
- decidido fora de campo — Deportivo Coopsol Sport Áncash (s/d): awarded 3-0, as Ancash were suspended for financial reasons
- decidido fora de campo — Hijos de Acosvinchos Universidad San Marcos (s/d): awarded 0-3, as Acosvinchos were suspended for financial reasons
- decidido fora de campo — Hijos de Acosvinchos Atlético Torino (s/d): awarded 0-3, as Acosvinchos were suspended for financial reasons
- decidido fora de campo — José Gálvez Sport Áncash (s/d): awarded 3-0, as Ancash were suspended for financial reasons

### 2012

- Os jogos do Hijos de Acosvinchos decididos fora de campo contam na tabela da RSSSF de outro jeito (os gols do W.O.). As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2012:1180: Alianza Unicachi tabela [18, 4, 1, 13, 11, 36] jogos [18, 4, 1, 13, 11, 33] — a diferença vem de Alianza Unicachi x Hijos de Acosvinchos (2012-06-17), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — peru2012:1180: Hijos de Acosvinchos tabela [18, 0, 0, 18, 1, 51] jogos [18, 0, 0, 18, 1, 48] — a diferença vem de Alianza Unicachi x Hijos de Acosvinchos (2012-06-17), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- punição: Hijos de Acosvinchos -8 (RSSSF peru2012, linha 1180): os pontos da página são -8 (o sinal de menos se perdeu na leitura)
- punição: Hijos de Acosvinchos -8 (RSSSF peru2012, linha 1360): os pontos da página são -8 (o sinal de menos se perdeu na leitura)
- rebaixados: Alianza Unicachi, Hijos de Acosvinchos (fontes: RSSSF)
- decidido fora de campo — Hijos de Acosvinchos Deportivo Coopsol (2012-06-09): awarded 0-3
- decidido fora de campo — Alianza Unicachi Hijos de Acosvinchos (2012-06-17): awarded 3-0
- decidido fora de campo — Hijos de Acosvinchos Sport Áncash (2012-06-24): awarded 0-3
- decidido fora de campo — Coronel Bolognesi Hijos de Acosvinchos (2012-07-01): awarded 3-0
- decidido fora de campo — Hijos de Acosvinchos Pacífico FC (2012-07-08): awarded 0-3
- decidido fora de campo — Alianza Unicachi Coronel Bolognesi (2012-07-15): awarded 0-3
- decidido fora de campo — Hijos de Acosvinchos Alianza Universidad (2012-07-15): awarded 0-3
- decidido fora de campo — Pacífico FC Alianza Unicachi (2012-07-22): awarded 3-0
- decidido fora de campo — Los Caimanes Hijos de Acosvinchos (2012-07-22): awarded 3-0
- decidido fora de campo — Alianza Unicachi Alianza Universidad (2012-08-05): awarded 0-3
- decidido fora de campo — Hijos de Acosvinchos Atlético Torino (2012-08-05): awarded 0-3
- decidido fora de campo — Atlético Minero Hijos de Acosvinchos (2012-08-29): awarded 3-0
- decidido fora de campo — Los Caimanes Alianza Unicachi (2012-08-29): awarded 3-0
- decidido fora de campo — Deportivo Coopsol Hijos de Acosvinchos (2012-08-19): awarded 3-0
- decidido fora de campo — Alianza Unicachi Atlético Torino (2012-08-19): awarded 0-3
- decidido fora de campo — Hijos de Acosvinchos Alianza Unicachi (2012-08-26): both teams lost 3-0
- decidido fora de campo — Alianza Unicachi Deportivo Coopsol (2012-09-02): awarded 0-3
- decidido fora de campo — Sport Áncash Hijos de Acosvinchos (2012-09-02): awarded 3-0
- decidido fora de campo — Alianza Unicachi Atlético Minero (2012-09-09): awarded 0-3
- decidido fora de campo — Hijos de Acosvinchos Coronel Bolognesi (2012-09-09): awarded 0-3
- decidido fora de campo — Sport Áncash Alianza Unicachi (2012-09-16): awarded 3-0
- decidido fora de campo — Pacífico FC Hijos de Acosvinchos (2012-09-16): awarded 3-0

### 2013

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2013:1214: Sport Áncash tabela [26, 3, 5, 18, 18, 56] jogos [26, 3, 5, 18, 18, 59] — a diferença vem de Alianza Cristiana x Sport Áncash (2013-09-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — peru2013:1214: Alianza Cristiana tabela [26, 1, 2, 23, 8, 62] jogos [26, 1, 2, 23, 8, 65] — a diferença vem de Alianza Cristiana x Sport Áncash (2013-09-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: RSSSF x Wikipédia: Sportivo Huracán só na Wikipédia (ficha da Wikipédia (es_2013)); marcado (não joga a edição seguinte)
- rebaixados: Alianza Cristiana, Sport Áncash, Sportivo Huracán (fontes: Wikipédia; Wikipédia e RSSSF)
- decidido fora de campo — Deportivo Municipal Alianza Cristiana (2013-06-22): awarded 3-0
- decidido fora de campo — Alianza Cristiana Los Caimanes (2013-06-30): awarded 0-3
- decidido fora de campo — Walter Ormeño Alianza Cristiana (2013-07-07): awarded 3-0
- decidido fora de campo — Alianza Cristiana Alfonso Ugarte (2013-07-14): awarded 0-3
- decidido fora de campo — Alianza Cristiana Atlético Minero (2013-07-21): awarded 0-3
- decidido fora de campo — Deportivo Coopsol Alianza Cristiana (2013-08-04): awarded 3-0
- decidido fora de campo — Alianza Cristiana Sport Boys (2013-08-10): awarded 0-3
- decidido fora de campo — Atlético Torino Alianza Cristiana (2013-08-19): awarded 3-0
- decidido fora de campo — Sport Áncash Atlético Minero (2013-08-25): awarded 0-3
- decidido fora de campo — Defensor San Alejandro Alianza Cristiana (2013-08-25): awarded 3-0
- decidido fora de campo — Deportivo Coopsol Sport Áncash (2013-09-01): awarded 3-0
- decidido fora de campo — Alianza Cristiana Sportivo Huracán (2013-09-01): awarded 0-3
- decidido fora de campo — Alianza Universidad Alianza Cristiana (2013-09-08): awarded 3-0
- decidido fora de campo — Sport Áncash Sport Boys (2013-09-08): awarded 0-3
- decidido fora de campo — Alianza Cristiana Sport Áncash (2013-09-15): awarded 0-3 loss to both
- decidido fora de campo — Sport Victoria Alianza Cristiana (2013-09-22): awarded 3-0
- decidido fora de campo — Sport Áncash Defensor San Alejandro (2013-09-22): awarded 0-3
- decidido fora de campo — Sportivo Huracán Sport Áncash (2013-09-30): awarded 3-0
- decidido fora de campo — Alianza Cristiana Deportivo Municipal (2013-09-30): awarded 0-3
- decidido fora de campo — Sport Áncash Alianza Universidad (2013-10-06): awarded 0-3
- decidido fora de campo — Los Caimanes Alianza Cristiana (2013-10-06): awarded 3-0
- decidido fora de campo — Alianza Cristiana Walter Ormeño (2013-10-13): awarded 0-3
- decidido fora de campo — Sport Áncash Atlético Torino (2013-10-13): awarded 0-3
- decidido fora de campo — Alfonso Ugarte Alianza Cristiana (2013-10-20): awarded 3-0
- decidido fora de campo — Sport Victoria Sport Áncash (2013-10-20): awarded 3-0

### 2014

- rebaixados: RSSSF x Wikipédia: Alfonso Ugarte só na Wikipédia (ficha da Wikipédia (es_2014)); marcado (não joga a edição seguinte)
- rebaixados: RSSSF x Wikipédia: Defensor San Alejandro só na Wikipédia (ficha da Wikipédia (es_2014)); marcado (não joga a edição seguinte)
- rebaixados: RSSSF x Wikipédia: Pacífico FC só na Wikipédia (ficha da Wikipédia (es_2014)); marcado (não joga a edição seguinte)
- rebaixados: Alfonso Ugarte, Defensor San Alejandro, José Gálvez, Pacífico FC, Walter Ormeño (fontes: Wikipédia; Wikipédia e RSSSF)
- decidido fora de campo — Pacífico FC Carlos Mannucci (2014-05-04): awarded 3-0
- decidido fora de campo — Alianza Universidad Alfonso Ugarte (2014-05-10): awarded 3-0
- decidido fora de campo — Willy Serrato Defensor San Alejandro (2014-11-09): awarded 3-0, San Alejandro dns

### 2015

- rebaixados: Atlético Minero, San Simón (fontes: Wikipédia e RSSSF)
- decidido fora de campo — Carlos Mannucci Alianza Universidad (2015-08-09): awarded 0-3, match not played
- decidido fora de campo — Deportivo Coopsol San Simón (2015-09-06): awarded 3-0; San Simón suspended for financial reasons
- decidido fora de campo — San Simón Carlos Mannucci (2015-09-13): awarded 0-3, as San Simón suspended for financial reasons
- decidido fora de campo — Sport Boys San Simón (2015-09-20): awarded 3-0, as San Simón suspended for financial reasons
- decidido fora de campo — San Simón Los Caimanes (2015-09-27): awarded 0-3, as San Simón suspended for financial reasons
- decidido fora de campo — San Simón Sport Victoria (2015-10-04): awarded 0-3, as San Simón suspended for financial reasons
- decidido fora de campo — Atlético Minero San Simón (2015-10-11): awarded 3-0, as San Simón suspended for financial reasons
- decidido fora de campo — San Simón Unión Huaral (2015-10-18): awarded 0-3, as San Simón suspended for financial reasons
- decidido fora de campo — Atlético Torino San Simón (2015-10-25): awarded 3-0, as San Simón suspended for financial reasons

### 2016

- rebaixados: Atlético Torino, Unión Tarapoto (fontes: Wikipédia e RSSSF)
- decidido fora de campo — Cienciano Deportivo Coopsol (2016-04-24): Awarded 0-3, Res-20-CJ-ADFPsd-2016
- decidido fora de campo — Unión Huaral Unión Tarapoto (2016-04-24): Awarded 3-0, Res-19-CJ-ADFPsd-2016
- decidido fora de campo — Willy Serrato Sport Victoria (2016-04-24): Awarded 0-3, Res-10-CJ-ADFPsd-2016
- decidido fora de campo — Academia Cantolao Unión Tarapoto (2016-05-22): Awarded 3-0
- decidido fora de campo — Unión Tarapoto Sport Victoria (2016-08-07): Awarded 0-3, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Alfredo Salinas Unión Tarapoto (2016-08-14): Awarded 3-0, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Unión Tarapoto Unión Huaral (2016-08-21): Awarded 0-3, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Sport Loreto Unión Tarapoto (2016-08-28): Awarded 3-0, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Unión Tarapoto Willy Serrato (2016-09-04): Awarded 0-3, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Los Caimanes Unión Tarapoto (2016-09-11): Awarded 3-0, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Unión Tarapoto Academia Cantolao (2016-09-18): Awarded 0-3, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Alianza Universidad Unión Tarapoto (2016-09-25): Awarded 3-0, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Unión Tarapoto Cienciano (2016-10-02): Awarded 0-3, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Carlos Mannucci Unión Tarapoto (2016-10-09): Awarded 3-0, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Unión Tarapoto Deportivo Coopsol (2016-10-16): Awarded 0-3, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Atlético Torino Unión Tarapoto (2016-10-23): Awarded 3-0, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Unión Tarapoto Los Chankas (2016-10-30): Awarded 0-3, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Sport Áncash Unión Tarapoto (2016-11-06): Awarded 3-0, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Unión Tarapoto Sport Boys (2016-11-13): Awarded 0-3, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Sport Victoria Unión Tarapoto (2016-11-21): Awarded 3-0, Res-004-JD/ADFP-SD-2016
- decidido fora de campo — Unión Tarapoto Alfredo Salinas (2016-11-27): Awarded 0-3, Res-004-JD/ADFP-SD-2016

### 2017

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2017:1246: César Vallejo tabela [28, 16, 9, 3, 76, 29] jogos [29, 16, 10, 3, 77, 30] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — peru2017:1246: Sport Boys tabela [28, 16, 9, 3, 54, 23] jogos [29, 16, 10, 3, 55, 24] — sobram 1 jogo(s) do clube na página
- rebaixados: Defensor La Bocana, Sport Áncash (fontes: Wikipédia e RSSSF)
- decidido fora de campo — Sport Victoria Los Caimanes (2017-11-04): awarded 0-3, Res-168-CJ-ADFP-SD 2017
- não jogado — Alfredo Salinas Deportivo Coopsol (2017-11-05): match not fixtured

### 2018

- rebaixados: RSSSF x Wikipédia: Deportivo Hualgayoc só na Wikipédia (ficha da Wikipédia (es_2018)); marcado (não joga a edição seguinte)
- rebaixados: Alfredo Salinas, Deportivo Hualgayoc, Willy Serrato (fontes: Wikipédia; Wikipédia e RSSSF)
- decidido fora de campo — Los Caimanes Carlos Mannucci (2018-06-10): awarded 0-3, originally 2-1
- decidido fora de campo — Alfredo Salinas César Vallejo (2018-06-17): awarded 0-3; originally 2-1
- decidido fora de campo — Alfredo Salinas Carlos Mannucci (2018-08-12): awarded 0-3; abandoned at 2-1
- decidido fora de campo — Deportivo Coopsol Sport Loreto (2018-08-29): awarded 3-0, Sport Loreto forfeited
- decidido fora de campo — Los Caimanes Willy Serrato (2018-09-09): awarded 3-0, Serrato Pacasmayo forfeited
- decidido fora de campo — Alfredo Salinas Unión Huaral (2018-09-30): awarded 0-3, Res-101-CJ-FPF-2018

### 2019

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2019:1353: Atlético Grau tabela [22, 13, 2, 7, 52, 30] jogos [24, 14, 2, 8, 57, 33] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — peru2019:1353: Santos FC (Peru) tabela [22, 12, 5, 5, 29, 21] jogos [24, 12, 5, 7, 29, 26] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — peru2019:1353: Deportivo Coopsol tabela [22, 12, 3, 7, 39, 27] jogos [24, 14, 3, 7, 44, 27] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — peru2019:1353: Comerciantes Unidos tabela [22, 10, 3, 9, 32, 33] jogos [24, 11, 3, 10, 35, 38] — sobram 2 jogo(s) do clube na página
- rebaixados: RSSSF x Wikipédia: Sport Victoria só na Wikipédia (ficha da Wikipédia (es_2019)); marcado (não joga a edição seguinte)
- rebaixados: Los Caimanes, Sport Loreto, Sport Victoria (fontes: Wikipédia; Wikipédia e RSSSF)
- decidido fora de campo — Sport Victoria Alianza Atlético (2019-08-11): see Note 1][Awarded 0-3, see Note 2
- decidido fora de campo — Alianza Atlético Santos FC (Peru) (2019-07-28): Awarded 3-0, originally 0-1
- decidido fora de campo — Sport Victoria Comerciantes Unidos (2019-08-18): Awarded 0-3, see Note 2
- decidido fora de campo — Deportivo Coopsol Unión Huaral (2019-08-25): Awarded 3-0, originally 0-0
- decidido fora de campo — Atlético Grau Sport Victoria (2019-08-25): Awarded 3-0, see Note 2
- decidido fora de campo — Alianza Atlético Sport Victoria (2019-09-01): Awarded 3-0, see Note 2
- decidido fora de campo — Sport Victoria Juan Aurich (2019-09-08): Awarded 0-3, see Note 2
- decidido fora de campo — Los Caimanes Sport Victoria (2019-09-15): Awarded 3-0, see Note 2
- decidido fora de campo — Sport Victoria Santos FC (Peru) (2019-09-22): Awarded 0-3, see Note 2
- decidido fora de campo — Sport Victoria Unión Huaral (2019-09-29): Awarded 0-3, see Note 2
- decidido fora de campo — Deportivo Coopsol Sport Victoria (2019-10-06): Awarded 3-0, see Note 2
- decidido fora de campo — Sport Victoria Cienciano (2019-10-13): Awarded 0-3, see Note 2
- decidido fora de campo — Los Chankas Sport Victoria (2019-10-21): Awarded 3-0, see Note 2
- decidido fora de campo — Sport Victoria Sport Loreto (2019-10-27): Awarded 0-3, see Note 2
- decidido fora de campo — Comerciantes Unidos Sport Victoria (2019-11-03): Awarded 3-0, see Note 2
- decidido fora de campo — Sport Victoria Atlético Grau (2019-11-10): Awarded 0-3, see Note 2

### 2020

- A "Liga Distrital de Arequipa" da página (linha 1137 em diante) fica de fora.

### 2021

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2021:971: Deportivo Llacuabamba tabela [11, 4, 4, 3, 22, 22] jogos [11, 4, 4, 3, 21, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — peru2021:1121: Atlético Grau tabela [11, 5, 3, 3, 21, 14] jogos [12, 6, 3, 3, 23, 15] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — peru2021:1121: Sport Chavelines tabela [11, 4, 4, 3, 21, 18] jogos [12, 4, 4, 4, 22, 20] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — peru2021:1275: Sport Chavelines tabela [22, 11, 6, 5, 49, 34] jogos [24, 11, 6, 7, 51, 38] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — peru2021:1275: Atlético Grau tabela [22, 11, 6, 5, 39, 24] jogos [23, 12, 6, 5, 41, 25] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — peru2021:1275: Unión Comercio tabela [22, 10, 7, 5, 38, 24] jogos [24, 11, 8, 5, 40, 25] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — peru2021:1275: Carlos Stein tabela [22, 9, 7, 6, 31, 25] jogos [25, 11, 8, 6, 35, 27] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — peru2021:1275: Deportivo Llacuabamba tabela [22, 9, 6, 7, 33, 35] jogos [23, 9, 6, 8, 34, 37] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — peru2021:1275: Los Chankas tabela [22, 8, 8, 6, 36, 28] jogos [23, 8, 8, 7, 37, 30] — sobram 1 jogo(s) do clube na página

### 2022

- rebaixados: Sport Chavelines (fontes: Wikipédia e RSSSF)
- decidido fora de campo — Cusco FC Sport Chavelines (2022-07-23): awarded 3-0][Inca Garcilaso de la Vega Stadium, Cusco

### 2023

- rebaixados: Alfonso Ugarte (fontes: Wikipédia e RSSSF)
- decidido fora de campo — Alfonso Ugarte Unión Huaral (2023-08-17): awarded 0-3][Monumental UNA Stadium, Puno
- decidido fora de campo — Carlos Stein Alfonso Ugarte (2023-09-05): awarded 3-0][Carlos Samamé Cáceres Stadium, Ferreñafe
- decidido fora de campo — Alfonso Ugarte Ayacucho (2023-09-13): awarded 0-3;originally 1-1]  [Modelo Stadium, Ilave
- decidido fora de campo — Alfonso Ugarte Juan Aurich (2023-09-21): awarded 0-3][Modelo Stadium, Ilave
- decidido fora de campo — Santos FC (Peru) Alfonso Ugarte (2023-09-27): awarded 3-0][12 de Noviembre Stadium, Nasca
- decidido fora de campo — Santos FC (Peru) Comerciantes FC (2023-10-06): ***][awarded 0-3][12 de Noviembre Stadium, Nasca ***] Santos FC suspended for administrative faults.

### 2024

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2024:985: Deportivo Municipal tabela [16, 4, 8, 4, 16, 21] jogos [16, 4, 8, 4, 16, 18] — a diferença vem de Binacional x Deportivo Municipal (2024-07-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — peru2024:985: César Vallejo tabela [16, 2, 5, 9, 12, 22] jogos [0, 0, 0, 0, 0, 0] — faltam 16 jogo(s) do clube na página
- tabela publicada x jogos — peru2024:985: Binacional tabela [16, 7, 1, 8, 20, 21] jogos [16, 7, 1, 8, 20, 18] — a diferença vem de Binacional x Deportivo Municipal (2024-07-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — peru2024:1526: César Vallejo tabela [6, 3, 2, 1, 15, 4] jogos [0, 0, 0, 0, 0, 0] — faltam 6 jogo(s) do clube na página
- punição sem conferir com a linha: Carlos Stein -1 (RSSSF peru2024, linha 1526: 0V 0E 0 pts, marca «[-1]»): fora do ajuste
- punição sem conferir com a linha: Carlos Stein -1 (RSSSF peru2024, linha 1570: 0V 0E 0 pts, marca «[-1]»): fora do ajuste
- rebaixados: RSSSF x Wikipédia: Deportivo Municipal só na Wikipédia (ficha da Wikipédia (es_2024)); marcado (não joga a edição seguinte)
- rebaixados das fontes não reconhecidos como clube desta edição: Juan Aurich (Juan Aurich, fora da edição); Unión Huaral (Unión Huaral, fora da edição)
- rebaixados: Carlos Stein, Deportivo Municipal (fontes: Wikipédia; Wikipédia e RSSSF)
- decidido fora de campo — Carlos Stein Juan Pablo II (2024-06-25): awarded 0-3
- decidido fora de campo — Binacional Deportivo Municipal (2024-07-15): awarded 0-3 for both] [* *] The match EMD Binacional versus Dep. Municipal (round 17) was suspended for violations
- decidido fora de campo — Deportivo Municipal Ayacucho (2024-07-22): awarded 0-3] [**
- decidido fora de campo — Santos FC (Peru) Binacional (2024-07-22): awarded 3-0] [** **] EMD Binacional and Dep. Municipal were suspended for violations in licensing regulations.
- decidido fora de campo — Alianza Universidad Deportivo Municipal (2024-08-12): Non-scheduled] [awarded 3-0
- decidido fora de campo — Deportivo Municipal ADA Jaén (2024-08-18): Non-scheduled] [awarded 0-3
- decidido fora de campo — Deportivo Municipal Deportivo Coopsol (2024-08-23): Non-scheduled] [awarded 0-3
- decidido fora de campo — Deportivo Municipal Deportivo Llacuabamba (2024-09-01): Non-scheduled] [awarded 0-3
- decidido fora de campo — Deportivo Municipal Alianza Universidad (2024-09-08): Non-scheduled] [awarded 0-3
- decidido fora de campo — ADA Jaén Deportivo Municipal (2024-09-12): Non-scheduled] [awarded 3-0
- decidido fora de campo — Deportivo Coopsol Deportivo Municipal (2024-09-17): Non-scheduled] [awarded 3-0
- decidido fora de campo — Deportivo Municipal Santos FC (Peru) (2024-09-23): Non-scheduled] [awarded 0-3
- decidido fora de campo — Deportivo Llacuabamba Deportivo Municipal (2024-09-27): Non-scheduled] [awarded 3-0

### 2025

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2025:1144: Comerciantes FC tabela [14, 8, 4, 2, 25, 12] jogos [14, 8, 4, 2, 25, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — peru2025:1144: Universidad San Martín tabela [14, 6, 2, 6, 17, 20] jogos [14, 6, 2, 6, 16, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — peru2025:1387: Pirata FC tabela [8, 4, 1, 3, 12, 10] jogos [8, 3, 1, 4, 11, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — peru2025:1387: Universidad San Martín tabela [8, 3, 1, 4, 11, 11] jogos [8, 4, 1, 3, 12, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- PER2-015: 40 jogos de "Grupo do rebaixamento" vão para "Segunda fase" (os dois clubes estão juntos na tabela dessa fase)
- rebaixados: Deportivo Coopsol (fontes: Wikipédia e RSSSF)

### 2026

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — peru2026:1228: Bentín Tacna Heroica tabela [16, 7, 5, 4, 20, 17] jogos [16, 8, 5, 3, 22, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — peru2026:1228: Sport Huancayo (reservas) tabela [16, 7, 3, 6, 21, 15] jogos [16, 7, 4, 5, 22, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — peru2026:1228: Alianza Universidad tabela [16, 6, 5, 5, 20, 17] jogos [16, 5, 6, 5, 18, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — peru2026:1228: Ayacucho tabela [16, 6, 4, 6, 22, 19] jogos [16, 5, 4, 7, 19, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: RSSSF x Wikipédia: Binacional só na RSSSF (nota da tabela publicada ("Relegated")); marcado (não joga a edição seguinte; sem edição seguinte para conferir)
- rebaixados: Binacional, FC San Marcos (fontes: RSSSF; Wikipédia e RSSSF)
- decidido fora de campo — FC San Marcos Pirata FC (2026-04-20): awarded 0-3
- decidido fora de campo — Carlos Mannucci FC San Marcos (2026-04-27): awarded 3-0
- decidido fora de campo — FC San Marcos Deportivo Llacuabamba (2026-05-04): awarded 0-3
- decidido fora de campo — Universidad San Martín FC San Marcos (2026-05-11): awarded 3-0
- decidido fora de campo — FC San Marcos ADA Jaén (2026-05-17): awarded 0-3
- decidido fora de campo — César Vallejo FC San Marcos (2026-06-01): awarded 3-0
- decidido fora de campo — Unión Comercio FC San Marcos (2026-07-20): awarded 3-0
- decidido fora de campo — FC San Marcos Academia Cantolao (2026-07-26): awarded 0-3
- decidido fora de campo — Pirata FC FC San Marcos (2026-08-02): awarded 3-0
- decidido fora de campo — FC San Marcos Carlos Mannucci (2026-08-09): awarded 0-3
- decidido fora de campo — Deportivo Llacuabamba FC San Marcos (2026-08-17): awarded 3-0
- decidido fora de campo — FC San Marcos Universidad San Martín (2026-08-24): awarded 0-3
- decidido fora de campo — ADA Jaén FC San Marcos (2026-08-30): awarded 3-0
- decidido fora de campo — FC San Marcos César Vallejo (2026-09-13): awarded 0-3
- decidido fora de campo — César Vallejo FC San Marcos (2026-09-27): awarded 3-0
- decidido fora de campo — FC San Marcos CNI (2026-10-12): awarded 0-3
- decidido fora de campo — FC San Marcos César Vallejo (2026-10-26): awarded 0-3
- decidido fora de campo — CNI FC San Marcos (2026-10-31): awarded 3-0

