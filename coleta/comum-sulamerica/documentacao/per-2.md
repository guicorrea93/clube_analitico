# Segunda Divisão Peruana (`per-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/per-2/pacote/`, do código `coleta/per-2/` e do relatório `docs/coleta/per-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 103, de 1912 a 2026; 74 sem jogos.
- **Jogos:** 4529 (4522 com placar); **gols:** 12355; **gols com autor:** 2484 (20%); **cartões:** 0.
- **Clubes:** 164; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 37 edições; **tabelas publicadas guardadas para conferência:** 480 linhas.
- **No banco:** sim; **último commit do pacote:** 8c115538f.
- **Observação da competição:** 2ª divisão peruana de 1912 a 2026, com o torneio de cada época: as ligas de Lima (Segunda División 1912-1925, División Intermedia 1926-1934, Primera División B 1936-1940, Segunda División 1943-1972), a Segunda División de 1983-1987 e a Intermedia de 1984 e 1985, a Segunda Profesional (1988-2018) e a Liga2 (2019 em diante), aberta aos clubes de fora de Lima a partir de 2006. Uma edição por título da lista da RSSSF; os anos com dois campeões (1949, 1986, 1987) em duas edições. A Copa Perú fica de fora. Jogos de 1998 a 2026; antes, o campeão (e o vice até 1934), com as tabelas de 1983 e 1993-1997.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão peruana (per-2): o 2º nível de cada época (escopo A, aprovado pelo Guilherme em 16/12/2026), 103
edições de 1912 a 2026, uma por título da lista de campeões da RSSSF (peru2champ.html):

- Segunda División (1912-1925; sem torneio em 1921), División Intermedia (1926-1934; 1927 sem campeão), Primera División B
  (1936, 1939, 1940) e Segunda División de Lima (1943-1972): ligas de Lima (e Callao), como a lista da RSSSF;
- Segunda División de 1983 a 1987 (1983 "experimental") e a Intermedia de 1984 e 1985 (na lista da Región IX da RSSSF; a
  Wikipédia em espanhol conta esses campeões como da 2ª divisão);
- Segunda Profesional (1988-2018) e Liga2 (2019 em diante), aberta aos clubes de fora de Lima a partir de 2006.
Anos com dois campeões na lista (1949, 1986, 1987): uma edição por campeão ("1949 I" e "1949 II"), como a col-2 fez em
2025 (decisão do Guilherme, 16/12/2026). Ficam de fora a Copa Perú (torneio amador nacional, à parte) e a Región IX de
1973 a 1983 (fase regional da Copa Perú). Sem torneio: 1921, 1927, 1937-1938, 1941-1942 e 1973-1982 (RSSSF; a
Wikipédia dá campeões em 1937, 1938, 1941, 1942 e 1973: ficam anotados).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da 2ª divisão das páginas anuais da per-1
  (data/coleta/per-1/rsssf/, só leitura): 1998 a 2026;
- tabelas: trechos da RSSSF lidos só pelas tabelas (1983, 1993-1997, as Intermedias de 1930 e 1933).
```

**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/per-1/rsssf/`): base de jogos de 1998 a 2026, com fases, grupos, rodadas, datas e autores dos gols, e tabelas publicadas (conferência). Wikipédia em espanhol (`data/coleta/per-2/wikipedia/`): a ficha de cada temporada é a segunda fonte do campeão e do vice e a fonte do artilheiro.

**Clubes:** a identidade segue a da per-1 (`coleta/per-1/clubes_per.py`); os clubes que só jogaram a 2ª divisão estão em `coleta/per-2/clubes_per2.py`. Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF. A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 2 até 1992 e 3 a partir de 1993.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (11; motivo no relatório, na edição): 2000, 2008, 2011, 2012, 2013, 2017, 2019, 2021, 2024, 2025, 2026.
- **Edições sem tabela para conferir** (74): 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1922, 1923, 1924, 1925, 1926, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1936, 1939, 1940, 1943, 1944, 1945, 1946, 1947, 1948, 1949 I, 1949 II, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1983, 1984, 1984 Intermedia, 1985, 1985 Intermedia, 1986 I, 1986 II, 1987 I, 1987 II, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 1999 (133 de 132), 2017 (211 de 209).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1930s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 11 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 190 | 99% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1568 | 100% | 0% | 100% | 0% | 0% | 0% | 61% | 0.0 |
| 2010s | 10 | 1681 | 92% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 1090 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1912 a 1929:  clubes
- 1930: 20 clubes
- 1931 a 1932:  clubes
- 1933: 18 clubes
- 1934 a 1972:  clubes
- 1983: 14 clubes
- 1984 a 1992:  clubes
- 1993 a 1996: 12 clubes
- 1997: 14 clubes
- 1998: 11 clubes
- 1999: 12 clubes
- 2000: 14 clubes
- 2001 a 2002: 16 clubes
- 2003: 13 clubes
- 2004 a 2006: 12 clubes
- 2007: 11 clubes
- 2008: 10 clubes
- 2009: 12 clubes
- 2010 a 2012: 10 clubes
- 2013: 14 clubes
- 2014: 16 clubes
- 2015: 12 clubes
- 2016: 16 clubes
- 2017 a 2018: 15 clubes
- 2019: 12 clubes
- 2020: 10 clubes
- 2021: 12 clubes
- 2022: 13 clubes
- 2023: 14 clubes
- 2024: 16 clubes
- 2025: 15 clubes
- 2026: 18 clubes

**Pontos por vitória:**

- 1912 a 1932: 2
- 1933: 3
- 1934 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1912 a 1925: Segunda División <ano>
- 1926 a 1934: División Intermedia <ano>
- 1936 a 1940: Primera División B <ano>
- 1943 a 1972: Segunda División <ano>
- 1983: Segunda División <ano> (experimental)
- 1984: Segunda División <ano>
- 1984 Intermedia: Intermedia <ano> (Intermedia A Metropolitano)
- 1985: Segunda División <ano>
- 1985 Intermedia: Intermedia <ano>
- 1986 I a 1987 II: Segunda División <ano>
- 1988 a 2018: Segunda Profesional <ano>
- 2019 a 2026: Liga2 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1912 a 1997: sem jogos (só a tabela final)
- 1998 a 2001: pontos corridos + desempate
- 2002 a 2005: pontos corridos
- 2006: 2 grupos
- 2007: pontos corridos + desempate
- 2008 a 2010: pontos corridos
- 2011: pontos corridos + desempate
- 2012 a 2015: pontos corridos
- 2016: pontos corridos + mata-mata
- 2017: pontos corridos
- 2018: pontos corridos + mata-mata
- 2019: pontos corridos
- 2020: pontos corridos + mata-mata
- 2021 a 2022: pontos corridos
- 2023: pontos corridos + mata-mata
- 2024: 2 grupos + pontos corridos + 2 grupos + mata-mata
- 2025: 2 grupos + pontos corridos + mata-mata + 2 grupos + mata-mata + desempate
- 2026: 2 grupos + 3 grupos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1998: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1999: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 2000: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 2001: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 2007: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)
- 2011: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2016: Primeira fase (liga); Semifinal (mata_mata, jogo_unico)
- 2018: Primeira fase (liga); Disputa do 3º lugar (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2019: Primeira fase (liga); Liguillas (liga)
- 2020: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: Fase 1 (liga); Fase 2 (liga); Primeira fase (liga); Liguillas (liga)
- 2022: Apertura (liga); Clausura (liga)
- 2023: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024: Primeira fase (grupos, 2 grupos); Repechaje (liga); Grupo do rebaixamento (liga); Liguillas (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2025: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Disputa do 3º lugar (mata_mata, ida_volta); Segunda fase (grupos, 2 grupos); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate do 2º lugar (mata_mata, ida_volta)
- 2026: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (grupos, 2 grupos); Liguillas (grupos, 3 grupos); Semifinal (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 20 edições
- calculada: 17 edições

**Observações das edições:**

- 1912: só o campeão e o vice (lista da RSSSF)
- 1913: só o campeão e o vice (lista da RSSSF)
- 1914: só o campeão e o vice (lista da RSSSF)
- 1915: só o campeão e o vice (lista da RSSSF)
- 1916: só o campeão e o vice (lista da RSSSF)
- 1917: só o campeão e o vice (lista da RSSSF)
- 1918: só o campeão e o vice (lista da RSSSF)
- 1919: só o campeão e o vice (lista da RSSSF)
- 1920: só o campeão e o vice (lista da RSSSF)
- 1922: só o campeão e o vice (lista da RSSSF)
- 1923: só o campeão e o vice (lista da RSSSF)
- 1924: só o campeão e o vice (lista da RSSSF)
- 1925: só o campeão e o vice (lista da RSSSF)
- 1926: só o campeão e o vice (lista da RSSSF)
- 1928: só o campeão e o vice (lista da RSSSF)
- 1929: só o campeão e o vice (lista da RSSSF)
- 1930: só as tabelas (RSSSF)
- 1931: só o campeão e o vice (lista da RSSSF)
- 1932: só o campeão e o vice (lista da RSSSF)
- 1933: só as tabelas (RSSSF)
- 1934: só o campeão e o vice (lista da RSSSF)
- 1936: só o campeão (lista da RSSSF)
- 1939: só o campeão (lista da RSSSF)
- 1940: só o campeão (lista da RSSSF)
- 1943: só o campeão (lista da RSSSF)
- 1944: só o campeão (lista da RSSSF)
- 1945: só o campeão (lista da RSSSF)
- 1946: só o campeão (lista da RSSSF)
- 1947: só o campeão (lista da RSSSF)
- 1948: só o campeão (lista da RSSSF)
- 1949 I: dois campeões na lista da RSSSF (Ciclista Lima e Jorge Chávez): uma edição por campeão; a Wikipédia em espanhol dá só o Jorge Chávez
- 1949 II: dois campeões na lista da RSSSF (Ciclista Lima e Jorge Chávez): uma edição por campeão; a Wikipédia em espanhol dá só o Jorge Chávez
- 1950: só o campeão (lista da RSSSF)
- 1951: só o campeão (lista da RSSSF)
- 1952: só o campeão (lista da RSSSF)
- 1953: só o campeão (lista da RSSSF)
- 1954: só o campeão (lista da RSSSF)
- 1955: só o campeão (lista da RSSSF)
- 1956: só o campeão (lista da RSSSF)
- 1957: só o campeão (lista da RSSSF)
- 1958: só o campeão (lista da RSSSF)
- 1959: só o campeão (lista da RSSSF)
- 1960: só o campeão (lista da RSSSF)
- 1961: só o campeão (lista da RSSSF)
- 1962: só o campeão (lista da RSSSF)
- 1963: só o campeão (lista da RSSSF)
- 1964: só o campeão (lista da RSSSF)
- 1965: só o campeão (lista da RSSSF)
- 1966: só o campeão (lista da RSSSF)
- 1967: só o campeão (lista da RSSSF)
- 1968: só o campeão (lista da RSSSF)
- 1969: só o campeão (lista da RSSSF)
- 1970: só o campeão (lista da RSSSF)
- 1971: só o campeão (lista da RSSSF)
- 1972: só o campeão (lista da RSSSF)
- 1983: só as tabelas (RSSSF)
- 1984: só o campeão (lista da RSSSF)
- 1984 Intermedia: a Intermedia de 1984, na lista da Región IX da RSSSF; a Wikipédia em espanhol dá o campeão como da 2ª divisão
- 1985: só o campeão (lista da RSSSF)
- 1985 Intermedia: a Intermedia de 1985, na lista da Región IX da RSSSF; a Wikipédia em espanhol dá o campeão como da 2ª divisão
- 1986 I: dois campeões na lista da RSSSF: uma edição por campeão
- 1986 II: dois campeões na lista da RSSSF: uma edição por campeão
- 1987 I: dois campeões na lista da RSSSF: uma edição por campeão
- 1987 II: dois campeões na lista da RSSSF: uma edição por campeão
- 1988: só o campeão e o vice (lista da RSSSF)
- 1989: só o campeão e o vice (lista da RSSSF)
- 1990: só o campeão e o vice (lista da RSSSF)
- 1991: só o campeão e o vice (lista da RSSSF)
- 1992: só o campeão e o vice (lista da RSSSF)
- 1993: só as tabelas (RSSSF)
- 1994: só as tabelas (RSSSF)
- 1995: só as tabelas (RSSSF)
- 1996: só as tabelas (RSSSF)
- 1997: só as tabelas (RSSSF)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Mariscal Sucre: 5
- Ciclista Lima: 4
- Telmo Carbajo: 3
- Unión Callao: 3
- Carlos Concha: 3
- Deportivo Municipal: 3
- Alcides Vigo: 3
- Guardia Republicana: 3
- Sport Boys: 3
- Unión Huaral: 3
- Sportivo Lima: 2
- Teniente Ruiz: 2
- Jorge Chávez: 2
- Porvenir Miraflores: 2
- Defensor Lima: 2
- KDT Nacional: 2
- Deportivo SIMA: 2
- Unión Gonzales Prada: 2
- AELU: 2
- Hijos de Yurimaguas: 2
- Olímpico Somos Perú: 2
- César Vallejo: 2
- Comerciantes Unidos: 2
- Atlético Grau No. 1: 1
- Sporting Fry: 1
- Sport José Gálvez: 1
- Sport Juan Bielovucic: 1
- Alianza Chorrillos: 1
- Sport Sáenz Peña: 1
- Unión Barranco: 1
- Atlético Peruano: 1
- Association FBC: 1
- Asociación Alianza: 1
- Sporting Tabaco: 1
- Sportivo Uruguay: 1
- Alianza Frigorífico: 1
- Unión Carbone: 1
- Sport Progreso: 1
- Alianza Lima: 1
- Santiago Barranco: 1
- Centro Iqueño: 1
- Asociación Chorrillos: 1
- Mariscal Castilla: 1
- Unión América: 1
- Defensor Arica: 1
- Atlético Olímpico: 1
- Atlético Chalaco: 1
- Deportivo San Agustín: 1
- Internazionale de San Borja: 1
- Enrique Lau Chun: 1
- Lawn Tennis: 1
- América Cochahuayco: 1
- Deportivo Coopsol: 1
- Sport Coopsol: 1
- Total Chalaco: 1
- Cobresol: 1
- José Gálvez: 1
- Pacífico FC: 1
- Los Caimanes: 1
- Academia Cantolao: 1
- Cienciano: 1
- Alianza Atlético: 1
- Atlético Grau: 1
- Cusco FC: 1
- Alianza Universidad: 1
- FC Cajamarca: 1
- Universidad San Martín: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1912 | Atlético Grau No. 1 | Unión Miraflores |
| 1913 | Sporting Fry | Atlético Peruano |
| 1914 | Sport José Gálvez | Unión Miraflores |
| 1915 | Sport Juan Bielovucic | Unión Miraflores |
| 1916 | Alianza Chorrillos | Unión Perú |
| 1917 | Sportivo Lima | Asociación Alianza |
| 1918 | Sport Sáenz Peña | Sport Huascar |
| 1919 | Teniente Ruiz | Association FBC |
| 1920 | Unión Barranco | Unión Miraflores |
| 1922 | Atlético Peruano | Sport Juan Bielovucic |
| 1923 | Association FBC | Sporting Fry |
| 1924 | Sportivo Lima | Asociación Alianza |
| 1925 | Teniente Ruiz | Deportivo Nacional |
| 1926 | Asociación Alianza | Santa Catalina |
| 1928 | Sporting Tabaco | Unión Estrella |
| 1929 | Sportivo Uruguay | Intelectual Raymondi |
| 1930 | Alianza Frigorífico | Alianza Cóndor |
| 1931 | Mariscal Sucre | Sport Progreso |
| 1932 | Mariscal Sucre | Sport Boys |
| 1933 | Unión Carbone | Sportivo Melgar |
| 1934 | Sport Progreso | Sportivo Melgar |
| 1936 | Telmo Carbajo | — |
| 1939 | Alianza Lima | — |
| 1940 | Telmo Carbajo | — |
| 1943 | Telmo Carbajo | Progresista Apurímac |
| 1944 | Ciclista Lima | Telmo Carbajo |
| 1945 | Santiago Barranco | — |
| 1946 | Ciclista Lima | Unión Callao |
| 1947 | Jorge Chávez | Santiago Barranco |
| 1948 | Centro Iqueño | Santiago Barranco |
| 1949 I | Ciclista Lima | — |
| 1949 II | Jorge Chávez | — |
| 1950 | Unión Callao | Asociación Chorrillos |
| 1951 | Asociación Chorrillos | — |
| 1952 | Unión Callao | Porvenir Miraflores |
| 1953 | Carlos Concha | — |
| 1954 | Unión Callao | KDT Nacional |
| 1955 | Carlos Concha | Porvenir Miraflores |
| 1956 | Porvenir Miraflores | Unión América |
| 1957 | Mariscal Castilla | Carlos Concha |
| 1958 | Unión América | Porvenir Miraflores |
| 1959 | Mariscal Sucre | KDT Nacional |
| 1960 | Defensor Lima | Carlos Concha |
| 1961 | KDT Nacional | Asociación Chorrillos |
| 1962 | Mariscal Sucre | Carlos Concha |
| 1963 | Carlos Concha | Porvenir Miraflores |
| 1964 | Defensor Arica | Porvenir Miraflores |
| 1965 | Mariscal Sucre | — |
| 1966 | Porvenir Miraflores | — |
| 1967 | KDT Nacional | — |
| 1968 | Deportivo Municipal | Atlético Olímpico |
| 1969 | Deportivo SIMA | Mariscal Sucre |
| 1970 | Atlético Olímpico | Centro Iqueño |
| 1971 | Deportivo SIMA | Atlético Chalaco |
| 1972 | Atlético Chalaco | Porvenir Miraflores |
| 1983 | Unión Gonzales Prada | Academia Cantolao |
| 1984 | Unión Gonzales Prada | — |
| 1984 Intermedia | Deportivo San Agustín | — |
| 1985 | Alcides Vigo | — |
| 1985 Intermedia | Guardia Republicana | — |
| 1986 I | AELU | — |
| 1986 II | Internazionale de San Borja | — |
| 1987 I | AELU | — |
| 1987 II | Guardia Republicana | — |
| 1988 | Defensor Lima | Juventud La Palma |
| 1989 | Sport Boys | Juventud La Palma |
| 1990 | Hijos de Yurimaguas | Walter Ormeño |
| 1991 | Enrique Lau Chun | Deportivo Zúñiga |
| 1992 | Unión Huaral | — |
| 1993 | Ciclista Lima | Guardia Republicana |
| 1994 | Unión Huaral | Hijos de Yurimaguas |
| 1995 | Guardia Republicana | Deportivo Zúñiga |
| 1996 | Alcides Vigo | Hijos de Yurimaguas |
| 1997 | Lawn Tennis | Bella Esperanza |
| 1998 | Hijos de Yurimaguas | Alcides Vigo |
| 1999 | América Cochahuayco | Sporting Cristal (reservas) |
| 2000 | Deportivo Coopsol | Alcides Vigo |
| 2001 | Alcides Vigo | AELU |
| 2002 | Unión Huaral | Defensor Villa del Mar |
| 2003 | Sport Coopsol | Sporting Cristal (reservas) |
| 2004 | Olímpico Somos Perú | Deportivo Municipal |
| 2005 | Olímpico Somos Perú | Deportivo Coopsol |
| 2006 | Deportivo Municipal | Universidad San Marcos |
| 2007 | César Vallejo | Atlético Minero |
| 2008 | Total Chalaco | Ayacucho |
| 2009 | Sport Boys | Cobresol |
| 2010 | Cobresol | Sport Áncash |
| 2011 | José Gálvez | Deportivo Coopsol |
| 2012 | Pacífico FC | Deportivo Coopsol |
| 2013 | Los Caimanes | Alfonso Ugarte |
| 2014 | Deportivo Municipal | Deportivo Coopsol |
| 2015 | Comerciantes Unidos | Los Caimanes |
| 2016 | Academia Cantolao | Sport Áncash |
| 2017 | Sport Boys | César Vallejo |
| 2018 | César Vallejo | Carlos Mannucci |
| 2019 | Cienciano | Deportivo Coopsol |
| 2020 | Alianza Atlético | Juan Aurich |
| 2021 | Atlético Grau | Carlos Stein |
| 2022 | Cusco FC | Unión Comercio |
| 2023 | Comerciantes Unidos | Los Chankas |
| 2024 | Alianza Universidad | Juan Pablo II |
| 2025 | FC Cajamarca | Deportivo Moquegua |
| 2026 | Universidad San Martín | Carlos Mannucci |

**Rebaixados marcados na classificação:** 67 em 32 edições (só onde a tabela publicada marca a queda); quem mais caiu: Alfonso Ugarte (3), Lawn Tennis (2), AELU (2), Virgen de Chapi (2), Deportivo Municipal (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1933: Peruvian Boys -1
- 1933: Juventud Chorrillos -17
- 1994: Bella Esperanza +1
- 1996: Bella Esperanza -1
- 1996: Universitario de América -10
- 2007: Unión Huaral -2
- 2009: Deportivo Municipal -4
- 2011: Sport Áncash -16
- 2011: Atlético Torino -1
- 2012: Sport Áncash -4
- 2012: Coronel Bolognesi -4
- 2012: Atlético Torino -10
- 2012: Alianza Unicachi -6
- 2012: Hijos de Acosvinchos -8
- 2013: Sport Boys -4
- 2013: Sport Áncash -4
- 2013: Alianza Cristiana -4
- 2014: Alfonso Ugarte -4
- 2014: Sport Boys -4
- 2014: José Gálvez -6
- 2014: Walter Ormeño -2
- 2015: Comerciantes Unidos -2
- 2015: Atlético Torino -2
- 2015: Sport Boys -4
- 2015: Carlos Mannucci -2
- 2015: San Simón -8
- 2016: Willy Serrato -4
- 2016: Sport Boys -12
- 2016: Atlético Torino -6
- 2017: Deportivo Hualgayoc -2
- 2017: Cienciano -4
- 2017: Alfredo Salinas -4
- 2017: Los Caimanes -6
- 2017: Defensor La Bocana -14
- 2017: Sport Áncash -2
- 2022: Santos FC (Peru) -2
- 2022: Comerciantes Unidos -1
- 2022: Unión Huaral -2
- 2022: Juan Aurich -2
- 2022: Sport Chavelines -3
- 2024: FC San Marcos -3
- 2024: ADA Jaén -1
- 2024: Deportivo Municipal -3
- 2024: Binacional -12
- 2024: Deportivo Moquegua -2
- 2025: Carlos Mannucci -2
- 2026: Binacional -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/per-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 11)

- **peru98 · 916:** «Dec 20   Lima     Deportivo Municipal - Hijos de Yurimaguas    4-1  [aet]» → «Deportivo Municipal   4-1   Hijos de Yurimaguas  [aet]»: linha com a data e a cidade antes do jogo ("Dec 20   Lima   A - B   4-1"): vai para o formato do leitor
- **peru98 · 921:** «Dec 19  Lima      Deportivo Zúñiga - Virgen de Chapi           3-3  [aet, 5-6 pen]» → «Deportivo Zúñiga   3-3   Virgen de Chapi  [aet, 5-6 pen]»: linha com a data e a cidade antes do jogo ("Dec 20   Lima   A - B   4-1"): vai para o formato do leitor
- **peru99 · 1307:** «América Cochahuayco - Deportivo Pesquero    2-2 [aet, 3-4 pen]» → «América Cochahuayco   2-2   Deportivo Pesquero  [aet, 3-4 pen]»: Promotion Playoff de 1999 no formato "A - B   placar" (como o de 1998): vai para o formato do leitor
- **peru2025 · 1598:** «niv. Cesar Vallejo      0-1 Dep. Moquegua» → «Cesar Vallejo      0-1 Dep. Moquegua»: PER2-015: ida do "Second Place definition" de 2025 [Nov 9] com "niv." antes do mandante (lixo da página; a volta, Dep. Moquegua 3-2 Cesar Vallejo, está na linha 1601): o jogo entra
- **peru95 · 540:** «22  16   5   2   37-17   50» → «22  15   5   2   37-17   50»: PER2-001: Deportivo Zúñiga com 16+5+2 = 23 jogos em 22 e 16×3+5 = 53 pontos em 50: são 15 vitórias (15+5+2 = 22, 15×3+5 = 50); sem a troca a linha do vice some da tabela
- **peru08 · 1137:** «27  7  5 16  34-41  26» → «27  7  5 15  34-41  26»: América Cochahuayco com 7+5+16 = 28 jogos em 27; os 26 pontos (7×3+5) dão 15 derrotas
- **peru08 · 1400:** «27  7  5 16  34-41  26» → «27  7  5 15  34-41  26»: a mesma linha da tabela repetida na página (América Cochahuayco: 15 derrotas)
- **peru08 · 1140:** «27  4  8 16  16-40  17» → «27  3  8 16  16-40  17»: Universidad Técnica Cajamarca com 4+8+16 = 28 jogos em 27; os 17 pontos (3×3+8) dão 3 vitórias
- **peru08 · 1403:** «27  4  8 16  16-40  17» → «27  3  8 16  16-40  17»: a mesma linha da tabela repetida na página (Universidad Técnica Cajamarca: 3 vitórias)
- **peru2011 · 882:** «San Marcos    1-5  San Marcos» → «San Marcos    1-5  U. America»: PER2-016: a página dá "San Marcos 1-5 San Marcos" na fecha 24 (Liguillas); o adversário é o U América FC: a tabela cruzada da Liguilla Descenso da Wikipédia em espanhol ("Segunda División Peruana 2011") dá Univ. San Marcos 1-5 U América FC, e é o único jogo do San Marcos contra o U América que falta na página (o outro é U. América 0-0 San Marcos, fecha 19)
- **peru2010 · 1202:** «Cobresol             1-1 Deportivo Coopsol» → «Deportivo Coopsol    1-1 Cobresol»: PER2-020: no 2º turno (29/08) o mando é do Deportivo Coopsol: o Cobresol já recebeu o Coopsol no 1º turno (20/06, Cobresol 1-0 Deportivo Coopsol, mesma página) e ficava com 10 jogos em casa e 8 fora; o calendário do transfermarkt (Liga 2, temporada 2009/10) dá 29/08/2010 Deportivo Coopsol 1-1 Cobresol

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2024 · peru2024:1017:** [data = 2024-04-09] PER2-019: W.O. da rodada 1 (06 a 09/04) listado depois do "[Jun 25]" do jogo adiado Santos x Ayacucho; data 09/04/2024 pelo calendário do transfermarkt

### Divergências entre fontes já explicadas (`EXPLICACOES`, 27)

- **1929:** A lista da RSSSF dá o Sportivo Uruguay (División Intermedia); a Wikipédia em espanhol dá o Lawn Tennis ("Primera División B"): fica a RSSSF.
- **1936:** A lista da RSSSF dá o Telmo Carbajo; a Wikipédia em espanhol dá o Deportivo Municipal: fica a RSSSF.
- **1940:** A lista da RSSSF dá o Telmo Carbajo; a Wikipédia em espanhol dá dois campeões (Santiago Barranco, de Lima, e Telmo Carbajo, do Callao): fica a RSSSF.
- **1949 I:** A lista da RSSSF dá dois campeões, Ciclista Lima e Jorge Chávez (a Wikipédia em espanhol dá só o Jorge Chávez): uma edição por campeão (decisão do Guilherme, 16/12/2026).
- **1983:** Segunda División "experimental": só a tabela final da RSSSF.
- **1984 Intermedia:** A Intermedia de 1984 ("Intermedia A Metropolitano") está na lista da Región IX da RSSSF; a Wikipédia em espanhol dá o campeão (Asociación Deportiva San Agustín) como da 2ª divisão.
- **1986 I:** A lista da RSSSF dá dois campeões, Deportivo AELU e Internazionale Cantolao (a Wikipédia em espanhol dá só o Internazionale San Borja): uma edição por campeão.
- **1987 I:** A lista da RSSSF dá dois campeões, Deportivo AELU e Guardia Republicana (a Wikipédia em espanhol dá só o AELU): uma edição por campeão.
- **1998:** O playoff da promoção (Deportivo Municipal 4-1 Hijos de Yurimaguas) e o do rebaixamento (Deportivo Zúñiga x Virgen de Chapi) vêm com a data e a cidade antes do jogo: as linhas foram reescritas no formato do leitor.
- **2006:** A "Liga Distrital de Arequipa" da página (linha 1298 em diante, a base da Copa Perú) fica de fora.
- **2009:** A "Liga Superior del Departamento de Arequipa" e a "Liga Distrital de Callao" da página (linha 1421 em diante) ficam de fora.
- **2012:** Os jogos do Hijos de Acosvinchos decididos fora de campo contam na tabela da RSSSF de outro jeito (os gols do W.O.). As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2020:** A "Liga Distrital de Arequipa" da página (linha 1137 em diante) fica de fora.
- **1949 II:** A lista da RSSSF dá dois campeões, Ciclista Lima e Jorge Chávez (a Wikipédia em espanhol dá só o Jorge Chávez): uma edição por campeão (decisão do Guilherme, 16/12/2026).
- **1986 II:** A lista da RSSSF dá dois campeões, Deportivo AELU e Internazionale Cantolao (a Wikipédia em espanhol dá só o Internazionale San Borja): uma edição por campeão.
- **1987 II:** A lista da RSSSF dá dois campeões, Deportivo AELU e Guardia Republicana (a Wikipédia em espanhol dá só o AELU): uma edição por campeão.
- **2000:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2001:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2008:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2011:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2013:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2017:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2019:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2021:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2024:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2025:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- **2026:** As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.

### Identidade dos clubes

Regras em `coleta/per-2/clubes_per2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da 2ª divisão peruana (per-2): as regras daqui vêm antes das da 1ª divisão (coleta/per-1/clubes_per.py), que
valem para os clubes que já estão nela. Casam o nome inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Sporting Cristal B") entram como clube à parte, "<clube> (reservas)", como nas outras 2ªs
divisões. Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Peru)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (74):** 1912 a 1997: o campeão (e o vice até 1934) da lista; 1983 e 1993 a 1997 com as tabelas da RSSSF.
- **Edições sem jogos** (74): 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1922, 1923, 1924, 1925, 1926, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1936, 1939, 1940, 1943, 1944, 1945, 1946, 1947, 1948, 1949 I, 1949 II, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1983, 1984, 1984 Intermedia, 1985, 1985 Intermedia, 1986 I, 1986 II, 1987 I, 1987 II, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão do Peru; escopo A: o 2º nível de cada época, 1912-2026; anos com dois campeões em duas edições). Ainda não está no banco.
- Sem jogos: 1912-1997 (o campeão, e o vice até 1934; 1983 e 1993-1997 com as tabelas da RSSSF). Jogos de 1998 a 2026. Fonte que resolveria os anos antigos: jornais de Lima (El Comercio) e a FPF.
- Divergências de campeão com a Wikipédia em espanhol (1929, 1936, 1940; campeões em 1937, 1938, 1941, 1942 e 1973, sem torneio na RSSSF): ficam a RSSSF; terceira fonte pedida.
- Artilheiros só onde a ficha da Wikipédia traz (4 edições); as listas da RSSSF não entraram.
- A Copa Perú fica de fora (competição à parte; pode entrar depois como per-copa ou como 2º nível da época).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/per-2.md`):

- PER2-001 (alta) A vice — 1995: RSSSF peru95 (Second Division, Final Table): 1 Guardia Republicana 51 Promoted, 2 Deportivo Zuñiga 50, 3 Lawn Tennis 49 ... 10 América Cochahuayco (sem pontos na linha), 11 Municipal Chorrillos 17 Relegated, 12 Mixto Est
- PER2-002 (alta) B classificação — 1933: RSSSF peru33 (División Intermedia 1933, 'Table Absoluta'): 18 clubes, Pld W D L Pts Bonus Total, com bônus fracionário (10.50, 8.75...) e pontos 3-2-1; 1 Unión Carbone 58.50 Promoted, 2 Sportivo Melgar 54, 16-18 Unión Sa
- PER2-003 (media) B classificação — 1930: RSSSF peru30 (División Intermedia 1930, Final Table): 20 clubes, 1 Alianza Frigorifico 36 Promoted, 2 Alianza Cóndor 30, 18-20 Teniente Ruiz, Alianza Chorrillos e Peruvian Boys Relegated (colunas Pld W D L Pts, sem gols)
- PER2-004 (media) B classificação — 1997: RSSSF peru97 (Second Division (Lima)): 14 clubes; a linha 10 vem como '1O.Meteor Sport Club' (letra O) e o leitor para; 11 San Agustín, 12 Unión Supé, 13 Defensor Lima, 14 Ciclista Lima Relegated | SUGESTÃO: as 14 linhas
- PER2-005 (media) B pontos por vitória — 1993; 1994: RSSSF peru93 e peru94: a 2ª divisão de Lima ainda dava 2 pontos por vitória (Ciclista Lima 16-3-3 = 35; Unión Huaral 1994 14-4-4 = 32); 3 pontos só a partir de 1995 (Lawn Tennis 1995 14-7-1 = 49) | SUGESTÃO: pontos_vitor
- PER2-006 (alta) A vice — 2012: RSSSF peru2012 (Segunda): as linhas vêm 'Hijos de Acosvinchos awd Deportivo Coopsol [0-3]' (placar só entre colchetes); tabela publicada: 1 Pacífico 18j 36, 2 Deportivo Coopsol 18j 35, 3 Los Caimanes 33, 4 Sport Áncash 3
- PER2-007 (alta) A vice — 2011: RSSSF peru2011, tabela final: 2 Deportivo Coopsol 47, 3 Alianza Unicachi 42, 4 Sport Áncash 37 (17-2-7 = 53, -16 de punição); en.wiki Liga 2 (Peru): 2011 vice Deportivo Coopsol, 3º Alianza Unicachi | SUGESTÃO: aplicar o 
- PER2-008 (alta) B punições — 2007; 2012; 2013; 2016; 2017; 2024; 2025; 2026: RSSSF, tabelas publicadas das páginas anuais (pts = pv*V+E+ajuste); lista completa: revisao/PER2/punicoes.py (saída em SCRATCH/RC6/PER2/punicoes.txt) | SUGESTÃO: na classificação calculada, ajuste_pontos = pontos publica
- PER2-009 (alta) A vice — 2008: RSSSF peru08 (Second Level 2008): 2 Inti Gas Deportes (Ica) 27j 50 pts Promoted, 3 Sport Águila 46; nota [*] 'Olímpico Somos Perú were renamed Inti Gas Deportes and moved from Lima to Ica during the season'; en.wiki Liga
- PER2-010 (media) E clubes — 2001: RSSSF peru01: a mesma página chama o clube de 'Deportivo Yurimaguas' (rodada 1 e tabela), 'Yurimaguas' e 'Hijos de Yurimaguas', e o outro de 'Olímpico Somos Perú', 'Olímpico' e 'Olímpico San Luis'; a tabela final tem 16 
- PER2-011 (media) E clubes — 1992-1997: Wikipédia es 1993-1997 (fichas da coleta): 'Deportivo Yurimaguas' liga a [[Club Hijos de Yurimaguas]]; en.wiki Liga 2 (Peru): vices de 1994 e 1996 e 3º de 1997 = 'Hijos de Yurimaguas'; RSSSF peru91 'Hijos de Yurimaguas' 
- PER2-012 (media) C W.O. — 2011; 2013; 2024: RSSSF: 'Torino and Acosvinchos were both awarded a 0-3 loss' (peru2011), 'awarded 0-3 loss to both' (peru2013), 'awarded 0-3 for both' (peru2024) | SUGESTÃO: derrota dupla = jogo sem placar (awd, sem vencedor), derrota p
- PER2-013 (alta) B rebaixados — 1998; 2007; 2008; 2026: RSSSF: peru98 'Deportivo Zúñiga is relegated to Lima Amateur League' (texto, depois do Relegation Playoff); peru07 '-.Alfonso Ugarte (Puno) 20 2 1 17 8-48 7 Relegated' (linha sem posição); peru08 '10.Universidad Técnica 
- PER2-014 (media) B classificação — 1998; 2011: RSSSF peru98 e peru2011: tabela de 10 e de 26 jogos; o playoff de rebaixamento vem à parte. Plano de coleta 2.2: desempates fora da tabela final | SUGESTÃO: tirar a fase 'Desempate do rebaixamento' da soma da campanha, c
- PER2-015 (media) C fases e jogos — 2025: RSSSF peru2025: 'Third Place' (Vallejo x Unión Comercio), 'FINAL' (Moquegua x Cajamarca) e 'Second Place definition': ida [Nov 9] 'niv. Cesar Vallejo 0-1 Dep. Moquegua' (linha começa com 'niv.', o leitor não casa e o jog
- PER2-016 (media) C jogos — 2011: RSSSF peru2011, 'Fecha 24 - Liguillas': 'San Marcos 1-5 San Marcos' (erro da página; faltam na rodada Coopsol, Torino e U. América) | SUGESTÃO: identificar o adversário por outra fonte (Wikipédia es 'Segunda División Per
- PER2-017 (media) E clubes — 2024; 2025: RSSSF peru2025 (Liga 2, depois da tabela da 1ª fase): 'NB: UCV Moquegua changed name to Deportivo Moquegua' | SUGESTÃO: um clube só (troca de nome na mesma cidade, D-29 a 3), com o nome atual Deportivo Moquegua; fonte: h
- PER2-018 (baixa) B tabela publicada — 2024: RSSSF peru2024: 'Univ. Cesar vallejo Moquegua' = 'U.C.V. Moquegua' dos jogos; 'Univ. Cesar Vallejo (Trujillo)' está na tabela da 1ª (17º, Relegated) | SUGESTÃO: ligar ao UCV Moquegua (Deportivo Moquegua, PER2-017); fonte
- PER2-019 (baixa) C datas — 2024: RSSSF peru2024: a linha 'FC Carlos Stein awd Juan Pablo II [awarded 0-3]' é da rodada 1 e vem depois de '[Jun 25]' (data do Santos x Ayacucho adiado); transfermarkt (calendário PER2, saison 2023): 09/04/2024 | SUGESTÃO: 
- PER2-020 (baixa) C mando — 2010: RSSSF peru2010 traz 'Cobresol 1-1 Deportivo Coopsol' nos dois turnos (erro da página); transfermarkt (PER2, saison 2009): 29/08/2010 Deportivo Coopsol 1-1 Cobresol | SUGESTÃO: mando do Deportivo Coopsol em 29/08; fonte: 
- PER2-021 (baixa) A vice — 1920; 1928; 1929: RSSSF peru2champ: 1920 runner-up 'Unión Miraflors' (erro de digitação), 1928 Unión Estrella, 1929 Intelectual Raymondi; a en.wiki ('Peruvian Segunda División (1912–1925)' e 'División Intermedia (1926–1940)') dá os mesmos
- PER2-022 (baixa) D artilheiros — 2000; 2004; 2005; 2006: Autores dos gols da própria RSSSF no pacote: 2004 e 2005 Juan Luna 18 (Olímpico Somos Perú) = Wikipédia (2 fontes); 2006 Wilkin Cavero 15 (Atlético Minero; 319 de 319 gols com autor) x Wikipédia 16; 2000 Jerry Tamashiro 
- PER2-023 (baixa) D autores — 2000-2007: RSSSF (páginas anuais): minuto e dúvida do autor dentro do colchete | SUGESTÃO: 'Ricardo Caldas' com o minuto 45+; '?' e 'X or Y' como autor desconhecido; fonte: https://www.rsssf.org/tablesp/peru07.html ; mexer em: cole

## 10. Arquivos e comandos

Código em `coleta/per-2/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da 2ª divisão peruana (1912 a 2026) para |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da per-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_per2.py` | Clubes da 2ª divisão peruana (per-2): as regras daqui vêm antes das da 1ª divisão (coleta/per-1/clubes_per.py), que |
| `conferir.py` | Conferência de cada edição da per-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão peruana (per-2): o 2º nível de cada época (escopo A, aprovado pelo Guilherme em 16/12/2026), 103 |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão peruana (per-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão peruana (Segunda División, Intermedia, Segunda Profesional, Liga2) e grava o pacote em |
| `ler_rsssf.py` | Lê os jogos de cada edição da per-2: trechos da seção da 2ª divisão ("Segunda División", "Second Level") das páginas |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da per-2 (data/coleta/per-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/per-2/wikipedia/es_<chave>.txt): cópia do leitor da ven-2 (2ª divisão chilena: "Local / Resultado / Visita", data sem ano em temporada de dois |

- Fontes baixadas: `data/coleta/per-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/per-2/pacote/`; relatório: `docs/coleta/per-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/per-2/baixar_wikipedia.py
python coleta/per-2/importar.py
python coleta/per-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py per-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

