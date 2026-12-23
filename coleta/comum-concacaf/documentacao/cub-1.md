# Campeonato Cubano (`cub-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/cub-1/pacote/`, do código `coleta/cub-1/` e do relatório `docs/coleta/cub-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 107, de 1912 a 2025; 68 sem jogos.
- **Jogos:** 3729 (3607 com placar); **gols:** 8676; **gols com autor:** 3460 (40%); **cartões:** 0.
- **Clubes:** 55; **artilheiros:** 10 edições com artilheiro (11 linhas, com empates).
- **Classificação final:** 107 edições; **tabelas publicadas guardadas para conferência:** 478 linhas.
- **No banco:** sim; **último commit do pacote:** 1c8d53b2.
- **Observação da competição:** Campeonato Nacional de Fútbol de Cuba de 1912 a 2025, uma edição por título, como a lista de campeões da RSSSF (107 títulos): clubes até 1977 (quase só o campeão) e seleções das províncias de 1978 em diante. O Campeonato Cubano Profesional (1948 a 1956), liga paralela, fica de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Cuba (cub-1), uma por título, como na lista de campeões da RSSSF (tablesc/cubachamp.html,
107 títulos). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo):

- 1912 a 1977: o campeonato de clubes (quase todos de Havana); só o campeão, menos onde a página tem jogos do campeonato
  (1917, 1927, 1930, 1932, 1956, 1966 a 1970/71); "no championship" (1946, 1962, 1971) sem edição. O Campeonato Cubano
  Profesional, a liga paralela da 2ª coluna da lista de 1948 a 1956, fica de fora.
- 1978/79 a 2025: as seleções das províncias; campeão e vice da lista e, de 1980 em diante, as páginas que existem (1982 só a
  tabela; 1992 e 1996 só a final; 1997 o hexagonal final). 2019/20 e 2024 (abandonados) e 2020/21 (não disputado) sem edição.
- 2022, 2023 e 2025: Apertura e Clausura como fases da edição, com a final.
```

**Edições:** 107, uma por título, como a lista de campeões da RSSSF (`cubachamp.html`, 107 títulos). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo): os clubes de 1912 a 1977 (os anos "no championship", 1946, 1962 e 1971, sem edição) e as seleções das províncias de 1978/79 a 2025 (2019/20 e 2024 abandonados, 2020/21 não disputado, sem edição). Fica de fora o Campeonato Cubano Profesional (1948 a 1956), a liga paralela da 2ª coluna da lista.

**Clubes:** nomes e identidades no começo de `coleta/cub-1/clubes_cub.py` (Ciudad de La Habana = La Habana, a capital; a antiga província de La Habana até 2010 = Provincia de La Habana; Real Iberia; Industriales).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 27.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (80): 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1944/45, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1963, 1964, 1965, 1972, 1973, 1974, 1975, 1976, 1977, 1978/79, 1979, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988/89, 1989/90, 1990/91, 1991/92, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2000/01, 2001/02.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2008/09 (257 de 256), 2009/10 (256 de 255), 2015 (90 de 89), 2016 (90 de 89).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 8 | 7 | 14% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 10 | 4 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 10 | 2 | 50% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 10 | 3 | 33% | 0% | 0% | 0% | 0% | 0% | 50% | 0.0 |
| 1960s | 9 | 126 | 100% | 0% | 47% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 9 | 42 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 92 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 228 | 64% | 0% | 90% | 0% | 0% | 0% | 11% | 0.0 |
| 2000s | 10 | 1966 | 90% | 0% | 96% | 0% | 0% | 0% | 67% | 0.0 |
| 2010s | 9 | 883 | 99% | 0% | 97% | 1% | 0% | 0% | 15% | 0.0 |
| 2020s | 3 | 376 | 100% | 0% | 98% | 0% | 0% | 0% | 20% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1912: 4 clubes
- 1913 a 1916: 0 clubes
- 1917: 4 clubes
- 1918 a 1926: 0 clubes
- 1927: 2 clubes
- 1928 a 1929: 0 clubes
- 1930: 2 clubes
- 1931: 0 clubes
- 1932: 2 clubes
- 1933 a 1947: 0 clubes
- 1948: 6 clubes
- 1949 a 1955: 0 clubes
- 1956: 4 clubes
- 1957 a 1965: 0 clubes
- 1966: 12 clubes
- 1967 a 1969: 6 clubes
- 1970/71: 10 clubes
- 1972 a 1979: 0 clubes
- 1980: 14 clubes
- 1981: 0 clubes
- 1982: 8 clubes
- 1983 a 1991/92: 0 clubes
- 1992: 2 clubes
- 1993 a 1995: 0 clubes
- 1996: 2 clubes
- 1997 a 1998: 6 clubes
- 1999/00 a 2004/05: 16 clubes
- 2005/06 a 2006: 15 clubes
- 2007/08 a 2009/10: 16 clubes
- 2010/11 a 2012: 8 clubes
- 2013: 16 clubes
- 2014 a 2016: 10 clubes
- 2017 a 2018: 12 clubes
- 2019 a 2025: 16 clubes

**Pontos por vitória:**

- 1912 a 1996: 2
- 1997 a 2025: 3

**Nome oficial:**

- 1912 a 2025: Campeonato Nacional de Fútbol de Cuba <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1912: jogos incompletos; pontos corridos
- 1913 a 1916: sem jogos (só a tabela final)
- 1917: jogos incompletos; pontos corridos
- 1918 a 1926: sem jogos (só a tabela final)
- 1927: jogos incompletos; desempate
- 1928 a 1929: sem jogos (só a tabela final)
- 1930: jogos incompletos; pontos corridos
- 1931: sem jogos (só a tabela final)
- 1932: jogos incompletos; mata-mata
- 1933 a 1955: sem jogos (só a tabela final)
- 1956: jogos incompletos; mata-mata
- 1957 a 1965: sem jogos (só a tabela final)
- 1966: 2 grupos + pontos corridos + desempate
- 1967 a 1970/71: pontos corridos
- 1972 a 1979: sem jogos (só a tabela final)
- 1980: pontos corridos + mata-mata
- 1981 a 1991/92: sem jogos (só a tabela final)
- 1992: jogos incompletos; mata-mata
- 1993 a 1995: sem jogos (só a tabela final)
- 1996: jogos incompletos; mata-mata
- 1997 a 1998: jogos incompletos; pontos corridos + mata-mata
- 1999/00 a 2004/05: 4 grupos + pontos corridos + mata-mata
- 2005/06 a 2006: 3 grupos + pontos corridos
- 2007/08 a 2012: pontos corridos + mata-mata
- 2013: 4 grupos + pontos corridos + mata-mata
- 2014 a 2016: pontos corridos
- 2017 a 2018: 3 grupos + pontos corridos
- 2019: 2 grupos + pontos corridos + mata-mata
- 2022 a 2023: 2 grupos + mata-mata + pontos corridos + mata-mata
- 2025: 4 grupos + mata-mata + pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1956: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1966: Primeira fase (grupos, 2 grupos); Fase final (liga); Desempate do título (mata_mata, jogo_unico)
- 1980: Primeira fase (liga); Disputa do 8º lugar (mata_mata, jogo_unico)
- 1997: Fase final (liga); Final (mata_mata, ida_volta)
- 1998: Hexagonal final (liga); Final (mata_mata, ida_volta)
- 1999/00: Primeira fase (grupos, 4 grupos); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2000/01: Primeira fase (grupos, 4 grupos); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2001/02: Primeira fase (grupos, 4 grupos); Fase final (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2002/03: Primeira fase (grupos, 4 grupos); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2003: Primeira fase (grupos, 4 grupos); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2004/05: Primeira fase (grupos, 4 grupos); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2005/06: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2006: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2007/08: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2008/09: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2009/10: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010/11: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2012: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2013: Primeira fase (grupos, 4 grupos); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2017: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2018: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2019: Primeira fase (grupos, 2 grupos); Fase final (liga); Final (mata_mata, ida_volta)
- 2022: Apertura (grupos, 2 grupos); Final do Apertura (mata_mata, jogo_unico); Clausura (liga); Final do Clausura (mata_mata, ida_volta)
- 2023: Apertura (grupos, 2 grupos); Final do Apertura (mata_mata, jogo_unico); Clausura (liga); Final do Clausura (mata_mata, ida_volta)
- 2025: Apertura (grupos, 4 grupos); Repescagem (mata_mata, ida_volta); Final do Apertura (mata_mata, jogo_unico); Clausura (liga); Disputa do 3º lugar do Clausura (mata_mata, jogo_unico); Final do Clausura (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 73 edições
- RSSSF: 31 edições
- calculada: 3 edições

**Observações das edições:**

- 1912: a página da RSSSF (cuba12) tem as duas primeiras rodadas, a 3ª em parte (um jogo sem resultado conhecido) e a tabela de depois da 2ª rodada (fica fora da classificação); campeão Rovers AC ("Champions: Rovers AC"); jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1913: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada; a lista da RSSSF (nota [*1]) cita o [Pra 13], que dá o Euskeria SC como "championship leader" de 1913 (a Wikipédia es dá o Euskeria campeão); fica o campeão da lista (D-112)
- 1914: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada; a lista da RSSSF (nota [*2]) cita o [Pra 13], que dá o Euskeria SC como "championship leader" de 1914 (a Wikipédia es dá o Euskeria campeão); fica o campeão da lista (D-112)
- 1915: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1916: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada; a lista da RSSSF (nota [*3]) cita o [Pra 13], que dá o CD Hispano-América como "championship leader" de 1916 (a Wikipédia es dá o Hispano-América campeão); fica o campeão da lista (D-112)
- 1917: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1918: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada; a lista da RSSSF (nota [*4]) cita o [Pra 13], que dá o Fortuna SC como "championship leader" de 1918 (a Wikipédia es dá o Fortuna campeão); fica o campeão da lista (D-112)
- 1919: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1920: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1921: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1922: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1923: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1924: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1925: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1926: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1927: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1928: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1929: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1930: a lista da RSSSF (nota [*5]) cita o [Pra 13], que dá o Juventud Asturiana como "championship leader" de 1930; fica o campeão da lista (D-112); jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1931: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1932: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1933: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1934: só o campeão (lista da RSSSF, cubachamp.html): a página da temporada (cuba34) tem só uma tabela do Torneo de Campeones de 6 de novembro ("Reported Table", com o Olimpia em 1º), sem os jogos e sem o fim do torneio
- 1935: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1936: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1937: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1938: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1939: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1940: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1941: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1942: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1943: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1944: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1944/45: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1947: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1948: a tabela final da Federación de Fútbol de La Habana (cuba48; quatro turnos entre seis clubes); Juventud Asturiana e España empataram em 1º com 28 pontos, e o desempate de 4 de abril foi "Juventud Asturiana bt Deportivo España", sem placar; o Primer Campeonato de Futbol Nacional (profissional) da mesma página fica de fora
- 1949: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1950: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1951: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1952: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1953: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1954: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1955: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1956: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1957: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1958: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1959: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1960: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1961: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1963: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1964: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1965: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1972: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1973: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1974: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1975: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1976: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1977: só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1978/79: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1979: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1981: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1982: só a tabela final da página (cuba82), sem os jogos
- 1983: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1984: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1985: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1986: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1987: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1988/89: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1989/90: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1990/91: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1991/92: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1992: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1993: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1994: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1995: só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada
- 1996: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1997: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1998: jogos incompletos: a página da RSSSF tem só parte dos jogos (a classificação é o campeão e o vice da lista)
- 1999/00: pontuação: 3 por vitória; empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (a regra está na RSSSF cuba00) (a classificação é a tabela publicada)
- 2000/01: pontuação: 3 por vitória; empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (a regra está na RSSSF cuba00; as tabelas da cuba01 trazem os empates como vencidos/perdidos nos pênaltis) (a classificação é a tabela publicada)
- 2001/02: pontuação: 3 por vitória; empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (a regra está na RSSSF cuba00; as tabelas da cuba02 trazem os empates como vencidos/perdidos nos pênaltis) (a classificação é a tabela publicada)
- 2002/03: pontuação: 3 por vitória; empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (a regra está na RSSSF cuba00; as tabelas da cuba03 trazem os empates como vencidos/perdidos nos pênaltis) (a classificação é a tabela publicada)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Villa Clara: 14
- Real Iberia: 8
- CD Centro Gallego: 8
- Juventud Asturiana: 7
- La Habana: 7
- Pinar del Río: 7
- Deportivo San Francisco: 6
- CD Hispano-América: 5
- Granjeros: 5
- Cienfuegos: 5
- Ciego de Ávila: 5
- Industriales: 4
- Deportivo Mordazo: 3
- Habana (seleção provincial): 3
- Santiago de Cuba: 3
- Rovers AC: 2
- Deportivo Puentes Grandes: 2
- Azucareros (Cuba): 2
- CD Hatüey: 1
- La Habana FC: 1
- Olimpia SC (Cuba): 1
- Fortuna SC: 1
- Deportivo Español (Cuba): 1
- Diablos Rojos (Santiago de Cuba): 1
- Casino Español: 1
- Cerro (Cuba): 1
- Holguín: 1
- Camagüey: 1
- Artemisa: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1912 | Rovers AC | — |
| 1913 | CD Hatüey | — |
| 1914 | Rovers AC | — |
| 1915 | CD Hispano-América | — |
| 1916 | La Habana FC | — |
| 1917 | Real Iberia | CD Hispano-América |
| 1918 | Real Iberia | — |
| 1919 | CD Hispano-América | — |
| 1920 | CD Hispano-América | — |
| 1921 | CD Hispano-América | — |
| 1922 | Real Iberia | — |
| 1923 | Real Iberia | — |
| 1924 | Olimpia SC (Cuba) | — |
| 1925 | Fortuna SC | — |
| 1926 | Real Iberia | — |
| 1927 | Juventud Asturiana | Fortuna SC |
| 1928 | Real Iberia | — |
| 1929 | Real Iberia | — |
| 1930 | Deportivo Español (Cuba) | Juventud Asturiana |
| 1931 | CD Centro Gallego | Real Iberia |
| 1932 | CD Centro Gallego | Real Iberia |
| 1933 | Juventud Asturiana | Real Iberia |
| 1934 | Real Iberia | — |
| 1935 | Juventud Asturiana | — |
| 1936 | Juventud Asturiana | — |
| 1937 | CD Centro Gallego | — |
| 1938 | CD Centro Gallego | — |
| 1939 | CD Centro Gallego | — |
| 1940 | CD Centro Gallego | — |
| 1941 | Juventud Asturiana | CD Centro Gallego |
| 1942 | Deportivo Puentes Grandes | — |
| 1943 | Deportivo Puentes Grandes | — |
| 1944 | Juventud Asturiana | — |
| 1944/45 | CD Centro Gallego | — |
| 1947 | CD Centro Gallego | — |
| 1948 | Juventud Asturiana | Deportivo España (Cuba) |
| 1949 | Diablos Rojos (Santiago de Cuba) | Juventud Social Ceiba |
| 1950 | CD Hispano-América | — |
| 1951 | Deportivo San Francisco | — |
| 1952 | Deportivo San Francisco | — |
| 1953 | Deportivo San Francisco | — |
| 1954 | Deportivo San Francisco | — |
| 1955 | Deportivo San Francisco | — |
| 1956 | Casino Español | Diablos Rojos (Santiago de Cuba) |
| 1957 | Deportivo San Francisco | — |
| 1958 | Deportivo Mordazo | — |
| 1959 | Deportivo Mordazo | — |
| 1960 | Cerro (Cuba) | — |
| 1961 | Deportivo Mordazo | — |
| 1963 | Industriales | — |
| 1964 | Industriales | — |
| 1965 | Habana (seleção provincial) | — |
| 1966 | Habana (seleção provincial) | Industriales |
| 1967 | Habana (seleção provincial) | Orientales |
| 1968 | Granjeros | Orientales |
| 1969 | Granjeros | Habana (seleção provincial) |
| 1970/71 | Granjeros | Habana (seleção provincial) |
| 1972 | Industriales | — |
| 1973 | Industriales | — |
| 1974 | Azucareros (Cuba) | — |
| 1975 | Granjeros | — |
| 1976 | Azucareros (Cuba) | — |
| 1977 | Granjeros | — |
| 1978/79 | La Habana | Villa Clara |
| 1979 | La Habana | Villa Clara |
| 1980 | Villa Clara | La Habana |
| 1981 | Villa Clara | Pinar del Río |
| 1982 | Villa Clara | Cienfuegos |
| 1983 | Villa Clara | Pinar del Río |
| 1984 | La Habana | Cienfuegos |
| 1985 | Cienfuegos | Villa Clara |
| 1986 | Villa Clara | FAR |
| 1987 | Pinar del Río | Villa Clara |
| 1988/89 | Pinar del Río | FAR |
| 1989/90 | Pinar del Río | FAR |
| 1990/91 | Cienfuegos | Villa Clara |
| 1991/92 | Pinar del Río | Ciego de Ávila |
| 1992 | Villa Clara | Pinar del Río |
| 1993 | Ciego de Ávila | Santiago de Cuba |
| 1994 | La Habana | Santiago de Cuba |
| 1995 | Pinar del Río | Ciego de Ávila |
| 1996 | Villa Clara | Cienfuegos |
| 1997 | Villa Clara | Pinar del Río |
| 1998 | La Habana | Villa Clara |
| 1999/00 | Pinar del Río | La Habana |
| 2000/01 | La Habana | Villa Clara |
| 2001/02 | Ciego de Ávila | Granma |
| 2002/03 | Villa Clara | La Habana |
| 2003 | Ciego de Ávila | Villa Clara |
| 2004/05 | Villa Clara | Pinar del Río |
| 2005/06 | Holguín | La Habana |
| 2006 | Pinar del Río | Villa Clara |
| 2007/08 | Cienfuegos | La Habana |
| 2008/09 | Cienfuegos | Villa Clara |
| 2009/10 | Ciego de Ávila | Camagüey |
| 2010/11 | Villa Clara | Guantánamo |
| 2012 | Villa Clara | Camagüey |
| 2013 | Villa Clara | Pinar del Río |
| 2014 | Ciego de Ávila | Villa Clara |
| 2015 | Camagüey | Cienfuegos |
| 2016 | Villa Clara | Guantánamo |
| 2017 | Santiago de Cuba | Camagüey |
| 2018 | Santiago de Cuba | Ciego de Ávila |
| 2019 | Santiago de Cuba | La Habana |
| 2022 | Artemisa | Santiago de Cuba |
| 2023 | Cienfuegos | Holguín |
| 2025 | La Habana | Santiago de Cuba |

**Rebaixados marcados na classificação:** 23 em 8 edições (só onde a tabela publicada marca a queda); quem mais caiu: Holguín (3), Sancti Spíritus (3), Matanzas (3), Santiago de Cuba (2), Ciego de Ávila (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1999/00: Pinar del Río +5
- 1999/00: La Habana +2
- 1999/00: Camagüey +8
- 1999/00: Holguín +4
- 1999/00: Villa Clara +1
- 1999/00: Ciego de Ávila +6
- 1999/00: Santiago de Cuba +1
- 1999/00: Matanzas +1
- 1999/00: Sancti Spíritus +3
- 1999/00: Cienfuegos +2
- 1999/00: Las Tunas +1
- 1999/00: Industriales (1999) +1
- 1999/00: Provincia de La Habana +2
- 1999/00: Granma +2
- 1999/00: Isla de la Juventud +1
- 2000/01: La Habana +6
- 2000/01: Villa Clara +6
- 2000/01: Santiago de Cuba +4
- 2000/01: Holguín +11
- 2000/01: Cienfuegos +5
- 2000/01: Ciego de Ávila +4
- 2000/01: Industriales (1999) +5
- 2000/01: Sancti Spíritus +4
- 2000/01: Pinar del Río +1
- 2000/01: Camagüey +5
- 2000/01: Granma +2
- 2000/01: Guantánamo +1
- 2000/01: Las Tunas +1
- 2000/01: Isla de la Juventud +1
- 2001/02: Ciego de Ávila +5
- 2001/02: Granma +2
- 2001/02: Villa Clara +3
- 2001/02: Santiago de Cuba +9
- 2001/02: La Habana +4
- 2001/02: Holguín +6
- 2001/02: Pinar del Río +2
- 2001/02: Sancti Spíritus +6
- 2001/02: Cienfuegos +6
- 2001/02: Camagüey +1
- 2001/02: Las Tunas +3
- 2001/02: Matanzas +1
- 2001/02: Provincia de La Habana +2
- 2002/03: La Habana +3
- 2002/03: Cienfuegos +2
- 2002/03: Pinar del Río +1
- 2002/03: Camagüey +5
- 2002/03: Ciego de Ávila +4
- 2002/03: Holguín +2
- 2002/03: Sancti Spíritus +4
- 2002/03: Matanzas +1
- 2002/03: Guantánamo +2
- 2002/03: Las Tunas +2
- 2002/03: Santiago de Cuba +1
- 2002/03: Industriales (1999) +2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cub-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **cuba09 · 49:** «quarterfinals» → «quarterfinals (end of note)»: 2ª linha de nota lida como título de fase
- **cuba2010 · 57:** «quarterfinals» → «quarterfinals (end of note)»: 2ª linha de nota lida como título de fase
- **cuba2010 · 649:** «quarterfinals» → «quarterfinals (end of note)»: 2ª linha de nota lida como título de fase
- **cuba2010 · 672:** «quarterfinals» → «quarterfinals (end of note)»: 2ª linha de nota lida como título de fase
- **cuba03 · 500:** «record of 48-38 (adding» → «record of 48 to 38 (adding»: nota lida como jogo
- **cuba03 · 501:** «obtains 86-15» → «obtains 86 to 15»: nota lida como jogo
- **cuba02 · 415:** «Third Place Match» → «Third Place Match [date unknown]»: jogos sem data
- **cuba03a · 56:** «Other known results rounds 4-5» → «Other known results rounds 4-5 [date unknown]»: jogos sem data

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 6)

- **1980 · cuba80:175:** [wo_m] desempate do 8º lugar: "Guantánamo w/o Santiago" (W.O. do Guantánamo)
- **2001/02 · cuba02:74:** [wo_m] "awarded to HOL (GTM?)": pontos para o Holguín (a página põe a dúvida "GTM?" ao lado)
- **2001/02 · cuba02:83:** [wo_m] "awarded to SSP, GRM showed late": pontos para o Sancti Spíritus
- **2001/02 · cuba02:134:** [wo_v] "awarded to CFG, LHA dns": pontos para o Cienfuegos
- **2001/02 · cuba02:149:** [wo_v] "awarded to CFG; IJV did not organise transportation": pontos para o Cienfuegos
- **2001/02 · cuba02:257:** [wo_m] "awarded to IND, VCL dns": pontos para o Industriales

### Tabelas da página que não são da edição (`TABELAS_FORA`, 31)

- **1912 · cuba12:39:** tabela de depois da 2ª rodada (a 3ª rodada vem depois; CUB1-018)
- **2003 · cuba03a:157:** tabela do grupo A da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- **2003 · cuba03a:163:** tabela do grupo B da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- **2003 · cuba03a:169:** tabela do grupo C da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- **2003 · cuba03a:175:** tabela do grupo D da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- **2003 · cuba03a:177:** tabela do grupo D da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- **1999/00 · cuba00:36:** grupo C: faltam jogos na página
- **1999/00 · cuba00:43:** grupo D: faltam jogos na página
- **1999/00 · cuba00:410:** tabela repetida do grupo D: faltam jogos na página
- **1999/00 · cuba00:251:** tabela repetida do grupo C: faltam jogos na página
- **1999/00 · cuba00:258:** tabela repetida do grupo D: faltam jogos na página
- **2000/01 · cuba01:249:** tabela repetida da 2ª fase: faltam jogos na página
- **2000/01 · cuba01:44:** grupo A da 1ª fase: a página só tem alguns resultados
- **2000/01 · cuba01:51:** grupo B da 1ª fase: a página só tem alguns resultados
- **2000/01 · cuba01:58:** grupo C da 1ª fase: a página só tem alguns resultados
- **2000/01 · cuba01:65:** grupo D da 1ª fase: a página só tem alguns resultados
- **2000/01 · cuba01:81:** 2ª fase: faltam jogos na página
- **2001/02 · cuba02:18:** grupo A da 1ª fase: faltam jogos na página
- **2001/02 · cuba02:25:** grupo B: faltam jogos
- **2001/02 · cuba02:32:** grupo C: faltam jogos
- **2001/02 · cuba02:39:** grupo D: faltam jogos
- **2001/02 · cuba02:225:** 2ª fase: faltam jogos na página
- **2002/03 · cuba03:241:** 2ª fase: faltam jogos na página
- **2002/03 · cuba03:258:** tabela repetida da 2ª fase
- **2001/02 · cuba02:193:** tabela repetida do grupo A
- **2001/02 · cuba02:200:** tabela repetida do grupo B
- **2001/02 · cuba02:207:** tabela repetida do grupo C
- **2001/02 · cuba02:214:** tabela repetida do grupo D
- **2001/02 · cuba02:390:** tabela repetida da 2ª fase
- **2002/03 · cuba03:442:** tabela repetida da 2ª fase
- **2002/03 · cuba03:459:** tabela repetida da 2ª fase

### Divergências entre fontes já explicadas (`EXPLICACOES`, 29)

- **1917:** a página só tem dois jogos da 1ª rodada e a tabela final; campeão Real Iberia (Iberia FBC na lista)
- **1927:** Juventud Asturiana e Fortuna empataram em 1º; os quatro jogos de desempate (o 3º anulado depois de protesto)
- **1930:** o Campeonato Nacional 1930 da página: Deportivo Español (campeão de Oriente) bt Juventud Asturiana (campeão de La Habana); vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **1932:** o desempate do Campeonato de La Habana: Centro Gallego 3-1 Iberia
- **1956:** o título de 1956 da lista (Casino Español) é o Torneo Nacional de la Confederación de Balompié de dezembro de 1955 (semifinais e final); o Campeonato Cubano Profesional de 1956, na mesma página, fica de fora
- **1966:** as datas vêm no começo do jogo na página ("20-Nov-66 Matanzas 6-3 Vegueros")
- **1967:** as datas vêm no começo do jogo na página ("8-Oct-67 Habana 0-0 Oriente")
- **1980:** a tabela final põe Guantánamo e Santiago de Cuba em "=8." (12 pontos); o desempate do 8º lugar foi "Guantánamo w/o Santiago": 8º Guantánamo, 9º Santiago de Cuba (CUB1-001)
- **1980:** os 6 de baixo (9º a 14º) foram para a Segunda División de 1981, quando a liga passou de 14 para 8: rebaixados (D-113, CUB1-002)
- **1982:** só a tabela final da página (a lista dá também o vice e o 3º), na ordem da página
- **1982:** o Matanzas (7º) perdeu o "Promotion/Relegation Playoff" para o Santiago de Cuba: rebaixado (CUB1-002)
- **1997:** a página tem só parte dos jogos do hexagonal final, a tabela com os pontos e a final: a classificação é a tabela (só os pontos), com o campeão e o vice da lista; 3 pontos por vitória (o Villa Clara tem 26 pontos; CUB1-008)
- **1998:** a página tem as tabelas da 1ª fase (só os pontos, sem os jogos), o hexagonal final ("Hexagonal", pontos corridos, 15 rodadas; parte dos resultados) e a final: a classificação é a tabela do hexagonal, com o campeão e o vice da lista; 3 pontos por vitória (Villa Clara 11-3-1 = 36; CUB1-008)
- **1999/00:** empates decididos nos pênaltis com ponto extra (3-2-1-0); a página não tem todos os jogos: as tabelas dos grupos C e D ficam fora da conferência
- **1999/00:** classificação: soma das tabelas publicadas (grupos da 1ª fase e Octogonal) mais os jogos das semifinais, do 3º lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)
- **2000/01:** da 1ª fase a página só tem alguns resultados: as tabelas dos grupos ficam fora da conferência; empates nos pênaltis (3-2-1-0)
- **2000/01:** classificação: soma das tabelas publicadas (grupos da 1ª fase e 2ª fase) mais os jogos das semifinais, do 3º lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)
- **2001/02:** empates nos pênaltis (3-2-1-0); faltam jogos na página: as tabelas ficam fora da conferência
- **2001/02:** classificação: soma das tabelas publicadas (grupos da 1ª fase e 2ª fase) mais os jogos das semifinais, do 3º lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)
- **2002/03:** empates nos pênaltis (3-2-1-0); faltam jogos da 2ª fase: a tabela fica fora da conferência
- **2002/03:** uma nota com "48-38" e "86-15" (os gols do Ciudad La Habana) era lida como jogo: consertada
- **2002/03:** 3º Cienfuegos e 4º Pinar del Río, pela lista e pela página ("Cienfuegos finished third, presumably after defeating Pinar del Río"; CUB1-004)
- **2003:** da 1ª fase a página só tem parte dos resultados e as tabelas dos grupos quase só com os pontos: ficam fora da conferência; a tabela da 2ª fase fecha com os jogos (a nota de duas linhas do Matanzas x Cienfuegos, "awarded 0-3", estava indo para o Ciego de Ávila 3-0 Santiago de Cuba de baixo; CUB1-006)
- **2003:** classificação: a tabela da 2ª fase mais os jogos das semifinais e da final; os 6 eliminados na 1ª fase, pela tabela do grupo (a maioria só com os pontos) (CUB1-005)
- **2004/05:** a nota de duas linhas do Ciego de Ávila x Las Tunas ("awarded 0-3 due to incidents; abandoned at 0-2 in 80'") estava indo para o Sancti Spíritus 1-1 Santiago de Cuba de baixo, que ficava anulado: consertado, as tabelas fecham (CUB1-006)
- **2009/10:** a 2ª linha de três notas ("quarterfinals") parecia o título das quartas: consertada
- **2009/10:** rebaixados os 8 de baixo da tabela geral ("Ascenso") e o Santiago de Cuba, que perdeu a repescagem de dezembro de 2010; o Cienfuegos, rebaixado, voltou por ela (CUB1-002)
- **2025:** Apertura (4 grupos), Play-In (repescagem dos 2ºs colocados para o Clausura), Clausura (6 clubes), disputa do 3º lugar e final: o Clausura fica acima do Apertura na classificação (CUB1-003)
- **2008/09:** a 2ª linha de uma nota ("quarterfinals") parecia o título das quartas: consertada

### Identidade dos clubes

Regras em `coleta/cub-1/clubes_cub.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes (e das seleções das províncias) da 1ª divisão de Cuba: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesc/cubachamp.html, em data/coleta/cub-1/rsssf/), a contagem de títulos dela e as tabelas das páginas:
- até 1977, clubes: Iberia FBC = Iberia Foot Ball Club = Real Iberia (a RSSSF: "Real Iberia [includes Iberia Foot Ball
  Club]"); CD Hispano-América = Hispano América = "Hispano" (1948); CD Centro Gallego = Deportivo Centro Gallego;
- separados por falta de prova de continuidade (decisões do Guilherme de 16/12/2026, opção A; D-29 a e o caso Pas Hamedan):
  D-109 (CUB1-014): o La Habana FC (campeão de 1916) e a "La Habana" / "Habana" de 1965 a 1970/71, seleção da província
  (cuba67: "Centrales, Occidentales and Orientales all were regional selections"; os clubes privados acabaram em 1961), que
  passa a "Habana (seleção provincial)" (a RSSSF conta os dois juntos, "La Habana (includes La Habana FC) (until 1978)", sem
  prova); D-110 (CUB1-015): o Azucareros de 2004/05, 2º time da província de Villa Clara, criado para a vaga do Guantánamo
  (cuba03a: "replaced by Azucareros (2nd team from Villa Clara province)"), passa a "Azucareros (2004)", e o campeão de 1974
  e 1976 fica "Azucareros (Cuba)"; D-111 (CUB1-016): o Industriales dos anos 1960 e 1970 (campeão de 1963, 1964, 1972 e
  1973) fica "Industriales", e o Industriales (La Habana) de 1999/00 a 2009/10 passa a "Industriales (1999)", até uma 2ª
  fonte (só a Wikipédia en, sem fonte, liga os dois);
- clubes que só aparecem nas páginas de 1912, 1948 e 1949 (CUB1-011, CUB1-018): Euskeria SC (1912), Deportivo España e
  Universidad de La Habana (1948; o "Deportivo España" de Havana não é o Deportivo Español de Santiago de Cuba), Juventud
  Social Ceiba (vice de 1949);
- de 1978 em diante, as províncias, com todas as grafias das páginas ("Ciego de Avila", "Ciego de A", "Isla de la Juv",
  "Sancti Sp", "Pinar Río", "Villa Vlara"...) e a cidade da tabela entre parênteses ("Villa Clara (Zulueta)"); a seleção da
  capital: Ciudad de La Habana (1978 a 2010) = La Habana (2011 em diante, depois da divisão da antiga província), como a
  RSSSF conta ("(Ciudad de) La Habana"); a antiga província de La Habana ("La Habana", "Provincia La Habana", "Prov. La
  Habana", até 2010) é a Provincia de La Habana; Artemisa e Mayabeque (2011 em diante) saíram dela;
- separados: Granjeros (Camagüey) e Camagüey; Azucareros e Villa Clara; os times das regiões dos anos 1960 (Occidentales,
  Centrales, Orientales, Oriente, Las Villas, Mineros, Henequeneros, Vegueros) e as províncias de 1978 em diante, menos
  Pinar del Río, Matanzas e Camagüey, que têm o mesmo nome nas duas épocas;
- homônimo de clube do banco leva o país: Olimpia SC, Deportivo Español, Cerro, Racing, Azucareros e Deportivo España
  (Cuba) (o Deportivo España da Venezuela já está no banco).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (68) e com parte dos jogos (10):** até 1977 quase só o campeão (1917, 1927, 1930, 1932, 1956 e 1966 a 1970/71 com jogos); de 1978/79 a 1995 o campeão e o vice da lista, menos 1980, 1982 (só a tabela), 1992 e 1996 (só a final).
- **Edições sem jogos** (68): 1913, 1914, 1915, 1916, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1928, 1929, 1931, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1944/45, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1957, 1958, 1959, 1960, 1961, 1963, 1964, 1965, 1972, 1973, 1974, 1975, 1976, 1977, 1978/79, 1979, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988/89, 1989/90, 1990/91, 1991/92, 1993, 1994, 1995.
- **Décadas com menos da metade dos gols com autor:** 1910s, 1920s, 1930s, 1960s, 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1910s, 1920s, 1930s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Até 1977 quase só o campeão (os jogos de 1917, 1927, 1930, 1932, 1956 e 1966 a 1970/71); de 1978/79 a 1995 o campeão e o vice da lista (1980 com a página; 1982 só a tabela; 1992 e 1996 só a final). Fonte que resolveria: Granma / Juventud Rebelde da época ou a AFC (Asociación de Fútbol de Cuba).
- 1999/00 a 2004/05: as páginas não têm todos os jogos; as tabelas que não fecham ficam fora da conferência.
- 1999/00 a 2002/03: empates decididos nos pênaltis com ponto extra (ajuste de pontos). 2 pontos por vitória até 1998.
- Identidades: Ciudad de La Habana = La Habana (a capital) e a antiga província de La Habana (até 2010) = Provincia de La Habana, como a RSSSF conta. O Campeonato Cubano Profesional (1948 a 1956) fica de fora.
- A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-cub-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/cub-1.md`):

- CUB1-001 (alta) B classificação — 1980: A Final Table da cuba80 (linhas 21-22) põe os dois em '=8.' (12 pts) e o desempate do 8º lugar foi 'Guantánamo w/o Santiago' (linha 173); o leitor comum (rsssf_concacaf.linha_tabela, _LINHA_TAB) não lê a posição '=8.' | 
- CUB1-002 (alta) B rebaixados — 1980; 1982; 2009/10: 1980: 'top eight teams to comprise the Primera División 1981; bottom six teams the Segunda División' (cuba80, l.175-176): Santiago de Cuba (9º depois do W.O.), Holguín, Sancti Spíritus, Matanzas, Ciego de Ávila e Granma.
- CUB1-003 (alta) B classificação (D-02, NIVEL_FASE) — 2025: Guantánamo 0-0 Villa Clara (3-2 pen) na Third Place Match de 14/12/2025 (cuba2025, l.408) e a lista dá 3º Guantánamo; Ciego de Ávila e Artemisa perderam o Play-In (l.336-350) e não jogaram o Clausura. Causa: o NIVEL_FASE
- CUB1-004 (alta) B classificação (3º lugar) — 2002/03: 'Cienfuegos finished third, presumably after defeating Pinar del Río' (cuba03, l.502) e a lista de campeões dá 3º Cienfuegos | SUGESTÃO: 3º Cienfuegos, 4º Pinar del Río, com a nota da página; fonte: https://www.rsssf.org
- CUB1-005 (alta) B classificação (jogos incompletos e pênaltis) — 1999/00; 2000/01; 2001/02; 2003: A página publica as tabelas completas de cada grupo e da 2ª fase no formato 'V E1/E2 D' (empate ganho nos pênaltis = 2 pts, perdido = 1): 2000/01 (cuba01, l.40-89): Granma 19, Guantánamo 11, Las Tunas 10, Isla 7, Matanza
- CUB1-006 (media) C jogos (nota em duas colunas, GUY1-003) — 2003; 2004/05: Na página a continuação da nota fica na linha do jogo de baixo: cuba03a l.333-334 'Matanzas awd Cienfuegos [abandoned at 3-2 in 86;' / 'Ciego de Ávila 3-0 Santiago de Cuba   awarded 0-3]'; cuba04 l.211-212 'Ciego de Ávil
- CUB1-007 (media) C jogos decididos fora de campo sem vencedor — 1980; 2001/02; 2003: As notas dizem o vencedor: 'Guantánamo w/o Santiago' (cuba80 l.173), 'awarded to HOL', 'awarded to SSP, GRM showed late', 'awarded to CFG, LHA dns', 'awarded to CFG; IJV did not organise', 'awarded to IND, VCL dns' (cuba
- CUB1-008 (media) B pontos por vitória — 1998: A tabela do hexagonal (cuba98, l.41-46 e 127-133) é de 3 pontos por vitória: Villa Clara 11-3-1 = 36, Ciudad de La Habana 7-4-4 = 25, Camagüey 6-2-7 = 20, Santiago 6-1-8 = 19, Cienfuegos 17, Pinar 11; o 'ajuste' é só o n
- CUB1-009 (media) B grupos — 1999/00 a 2004/05; 2007/08 a 2009/10; 2013; 2017; 2018; 2019; 2022; 2023; 2025: As páginas dividem a 1ª fase em grupos: 'Grupo A'...'Grupo D' (cuba00), 'Group A (West)' (cuba04), 'Zona Occidental - Llave A' (cuba08, cuba09), 'Grupo A'-'D' (cuba2010), 'Llave A' (cuba2013, 2017, 2018), 'Grupo Occident
- CUB1-010 (media) B nomes e tipos de fase — 1998; 1999/00; 2000/01; 2013; 2025: cuba98 l.37 'Hexagonal (apparently also known as "semifinal")'; cuba00 l.427 'Third Place Matches'; cuba2013; cuba2025 l.336-350 | SUGESTÃO: 1998 'Hexagonal final' (liga, pontos corridos); 'Disputa do 3º lugar' à parte e
- CUB1-011 (media) A vices — 1912; 1925; 1931; 1933; 1941; 1948; 1949: As páginas que a coleta baixou dão o vice: 1931 'Top Overall Ranking: 1.Centro Gallego 35, 2.Iberia 34' (cuba31); 1933 '2.Iberia' (cuba33); 1941 '2.Centro Gallego [4 points behind]' (cuba41); 1948 'Championship Playoff: 
- CUB1-012 (media) A 3º lugar e semifinalistas — 1956; 1978/79 a 1997: A lista de campeões tem a coluna 'Third' em todas (ex.: 1978/79 Las Tunas, 1984 Villa Clara, 1993 Pinar del Río); cuba78, 79, 81, 83 e 85 dão o 'Top Final Ranking' com o 3º; cuba97 dá a 'Table of the Final Tournament' co
- CUB1-013 (media) D artilheiros — 2005/06; 2006; 2007/08; 2008/09; 2009/10; 2012: A página da temporada e as Wikipédias dão: 2006 Alexei Zuaznabar (Guantánamo) 15 (cuba07 l.493, es, en); 2007/08 Geovanni Ayala (Las Tunas) 22 (cuba08 l.758, en; a es diz 21); 2009/10 Sander Fernández 29 (cuba2010 l.739,
- CUB1-014 (media) E identidade — 1916; 1965 a 1970/71: cuba67 l.50: 'Centrales, Occidentales and Orientales all were regional selections' (Habana, Oriente e Las Villas eram as províncias); os clubes privados acabaram em 1961 (o campeonato de 1962 não houve). A RSSSF conta ju
- CUB1-015 (media) E identidade — 2004/05: cuba03a l.185-186: 'Guantánamo relegated or excluded for 2004 and replaced by Azucareros (2nd team from Villa Clara province)': time criado em 2004 para a vaga. Nenhuma fonte o liga ao time dos anos 1960-70. D-29 a (2): 
- CUB1-016 (media) E identidade — 1963 a 1977; 1999/00 a 2009/10: Só o nome e a cidade são iguais; a RSSSF não liga os dois (cuba00 l.49: 'apart from Industriales all teams are provincial selections'); a Wikipédia en (FC Industriales, artigo com 'one source') dá os 4 títulos ao time de
- CUB1-017 (baixa) A campeões (2ª fonte diferente) — 1913; 1914; 1916; 1918; 1930: A Wikipédia es dá Euskeria SC (1913 e 1914), CD Hispano-América (1916) e Fortuna SC (1918): são os 'championship leader' do [Pra 13] que a própria lista da RSSSF cita nas notas [*1] a [*4] ([*5]: Juventud Asturiana em 19
- CUB1-018 (baixa) A edições 'sem jogos' que têm dados — 1912; 1934; 1948: cuba12: 1912 com 2 rodadas, 5 jogos e a tabela (Hatüey 3, Rovers 2, Hispano-América 2, Euskeria 1) antes da 3ª rodada; cuba34: tabela de 06/11 do 'Torneo de Campeones' (Olimpia 18 em 1º; o campeão é o Real Iberia: tabela
- CUB1-019 (baixa) D autor de gol falso — 1999/00: cuba00 l.184: '[Grupo C vs Grupo D]' é subtítulo da rodada, não autor | SUGESTÃO: sem autor; fonte: https://www.rsssf.org/tablesc/cuba00.html; mexer em: coleta/cub-1/autores.py (ignorar '[Grupo X vs Grupo Y]')
- CUB1-020 (baixa) F textos da ficha e do pacote — 2008/09; 2009/10; 2015; 2016; 1999/00 a 2002/03: Mesmo defeito do DOM1-015 e do GUY1-013 em documentar.py; o banco local já tem a cub-1 (107 edições, 3.724 jogos) e o pacote está no 1c8d53b2 | SUGESTÃO: 'jogos a mais que o esperado'; regerar a ficha depois da carga; ci

## 10. Arquivos e comandos

Código em `coleta/cub-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Cuba para data/coleta/cub-1/rsssf/: a lista de campeões |
| `clubes_cub.py` | Identidade dos clubes (e das seleções das províncias) da 1ª divisão de Cuba: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Cuba (cub-1), uma por título, como na lista de campeões da RSSSF (tablesc/cubachamp.html, |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Cuba, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Cuba e grava o pacote em data/coleta/cub-1/pacote/ e o relatório em docs/coleta/cub-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Cuba nas páginas da RSSSF (data/coleta/cub-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Cuba não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/cub-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-cub-1/`.
- Pacote: `data/coleta/cub-1/pacote/`; relatório: `docs/coleta/cub-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cub-1/baixar_rsssf.py
python coleta/cub-1/importar.py
python coleta/cub-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py cub-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

