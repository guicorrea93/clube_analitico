# Chatham Cup (`nzl-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/nzl-copa/pacote/`, do código `coleta/nzl-copa/` e do relatório `docs/coleta/nzl-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 98, de 1923 a 2026; 0 sem jogos.
- **Jogos:** 8361 (8296 com placar); **gols:** 36714; **gols com autor:** 4801 (13%); **cartões:** 0.
- **Clubes:** 666; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 98 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** sim; **último commit do pacote:** 00955628.
- **Observação da competição:** Copa nacional da Nova Zelândia, de 1923 a 2026 (sem 1937, 1941-1944 e 2020; a de 2021 teve a final em março de 2022). De 1923 a 1964, os jogos que a Wikipédia traz (eliminatórias regionais incompletas; das quartas, ou das finais das ilhas, em diante quase completos); de 1965 a 2026, todas as fases (Ultimate NZ Soccer, conferido com a RSSSF e a Wikipédia). 1952 com dois campeões (taça dividida, D-162).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da Chatham Cup (nzl-copa), a copa nacional da Nova Zelândia, de 1923 a 2026. Escopo aprovado pelo Guilherme em
16/12/2026, depois de pesquisa a fundo:
- todas as edições, salvo as que não houve: 1937 (poucos inscritos), 1941-1944 (guerra) e 2020 (covid); a de 2021 teve a
  final em março de 2022 e fica como "2021";
- todas as fases que as fontes têm, das eliminatórias regionais à final;
- 1952: taça dividida entre North Shore United e Western: dois campeões, sem vice (D-162, 23/12/2026, como a D-07; antes
  a edição ficava sem campeão);
- jogo desempatado nos escanteios ou no cara ou coroa: empate, com quem passou na observação; os jogos repetidos e as finais
  de ida e volta (1986-1988) são jogos separados.
Coleta em três partes, cada uma com o seu commit: 1923-1964 (fonte principal: Wikipédia), 1965-1997 e 1998-2026 (fonte
principal: Ultimate NZ Soccer, com data, estádio e autores da RSSSF e da Wikipédia). Parte 1 no GitHub em 16/12 (e5a7c3af);
parte 2 (1965-1997) no GitHub em 16/12 (89b2c888); parte 3 (1998-2026) pronta em 16/12. As finais de ida e volta
(1986-1988) entram como os dois jogos (o Ultimate NZ Soccer dá o agregado numa linha só, que sai); a final de 2026 vem da
Wikipédia e da página de finais do Ultimate NZ Soccer (a página do ano dele traz outra, errada).
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (8; motivo no relatório, na edição): 1923, 1925, 1930, 1931, 1934, 1935, 1936, 1964.
- **Edições sem tabela para conferir** (90): 1924, 1926, 1927, 1928, 1929, 1932, 1933, 1938, 1939, 1940, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023, 2024, 2025, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 7 | 194 | 100% | 0% | 0% | 99% | 92% | 8% | 82% | 0.0 |
| 1930s | 9 | 93 | 100% | 0% | 0% | 100% | 92% | 6% | 84% | 0.0 |
| 1940s | 6 | 74 | 97% | 0% | 0% | 95% | 66% | 4% | 41% | 0.0 |
| 1950s | 10 | 74 | 99% | 0% | 0% | 97% | 62% | 4% | 34% | 0.0 |
| 1960s | 10 | 612 | 24% | 0% | 0% | 18% | 5% | 1% | 14% | 0.0 |
| 1970s | 10 | 1199 | 1% | 0% | 0% | 1% | 0% | 0% | 1% | 0.0 |
| 1980s | 10 | 1372 | 1% | 0% | 0% | 1% | 0% | 0% | 1% | 0.0 |
| 1990s | 10 | 1409 | 1% | 0% | 0% | 1% | 0% | 0% | 1% | 0.0 |
| 2000s | 10 | 1306 | 9% | 0% | 0% | 2% | 0% | 0% | 7% | 0.0 |
| 2010s | 10 | 1278 | 67% | 0% | 0% | 62% | 0% | 0% | 16% | 0.0 |
| 2020s | 6 | 750 | 98% | 0% | 0% | 98% | 81% | 1% | 44% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1923: 19 clubes
- 1924: 25 clubes
- 1925: 35 clubes
- 1926: 32 clubes
- 1927: 31 clubes
- 1928: 25 clubes
- 1929: 27 clubes
- 1930 a 1931: 8 clubes
- 1932: 13 clubes
- 1933: 34 clubes
- 1934: 4 clubes
- 1935 a 1938: 8 clubes
- 1939: 4 clubes
- 1940: 28 clubes
- 1945 a 1946: 8 clubes
- 1947: 6 clubes
- 1948: 5 clubes
- 1949: 19 clubes
- 1950 a 1951: 8 clubes
- 1952: 9 clubes
- 1953 a 1955: 8 clubes
- 1956: 10 clubes
- 1957: 8 clubes
- 1958: 9 clubes
- 1959 a 1960: 8 clubes
- 1961: 37 clubes
- 1962: 25 clubes
- 1963: 24 clubes
- 1964: 57 clubes
- 1965: 102 clubes
- 1966: 92 clubes
- 1967: 95 clubes
- 1968: 90 clubes
- 1969: 89 clubes
- 1970: 104 clubes
- 1971: 95 clubes
- 1972: 96 clubes
- 1973: 103 clubes
- 1974: 115 clubes
- 1975: 123 clubes
- 1976: 146 clubes
- 1977: 143 clubes
- 1978: 145 clubes
- 1979: 132 clubes
- 1980: 137 clubes
- 1981: 124 clubes
- 1982: 125 clubes
- 1983: 139 clubes
- 1984: 127 clubes
- 1985: 141 clubes
- 1986: 143 clubes
- 1987: 141 clubes
- 1988: 147 clubes
- 1989: 153 clubes
- 1990: 147 clubes
- 1991: 173 clubes
- 1992: 142 clubes
- 1993: 153 clubes
- 1994: 142 clubes
- 1995: 141 clubes
- 1996: 127 clubes
- 1997: 135 clubes
- 1998: 131 clubes
- 1999: 132 clubes
- 2000: 127 clubes
- 2001 a 2002: 136 clubes
- 2003: 131 clubes
- 2004: 133 clubes
- 2005: 129 clubes
- 2006: 137 clubes
- 2007: 123 clubes
- 2008: 132 clubes
- 2009: 130 clubes
- 2010: 134 clubes
- 2011: 120 clubes
- 2012: 124 clubes
- 2013: 132 clubes
- 2014: 126 clubes
- 2015: 125 clubes
- 2016: 132 clubes
- 2017: 127 clubes
- 2018: 137 clubes
- 2019: 133 clubes
- 2021: 127 clubes
- 2022: 129 clubes
- 2023: 130 clubes
- 2024: 128 clubes
- 2025: 122 clubes
- 2026: 121 clubes

**Pontos por vitória:**

- 1923 a 2026: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 1923 a 2026: Chatham Cup <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1923 a 2026: mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1923: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1924: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1926: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1928: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1929: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1930: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1931: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1932: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1933: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1934: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1935: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1936: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1938: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1939: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1940: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1945: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1946: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1947: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1948: Fase regional (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1949: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1950: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1951: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1952: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1953: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1954: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1955: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1956: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1957: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1958: Fase regional (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1959: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1960: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1961: Fase regional (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1962: 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1963: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); Fase de 32 (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1964: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1965: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1966: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1967: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1968: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1969: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1970: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); 6ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1971: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1972: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1973: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1974: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1975: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1976: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1977: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1978: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1979: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1980: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1981: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1982: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1983: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1984: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1985: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1986: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1987: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1988: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1989: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1990: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1991: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1992: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1993: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1994: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1997: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1998: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011: Fase preliminar (mata_mata, jogo_unico); 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2026: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); 3ª fase (mata_mata, jogo_unico); 4ª fase (mata_mata, jogo_unico); 5ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 98 edições

**Observações das edições:**

- 1923: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1924: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1925: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1926: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1927: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1928: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1929: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1930: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1931: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1932: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1933: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1934: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1935: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1936: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1938: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1939: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1940: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1945: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1946: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1947: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1948: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1949: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1950: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1951: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1952: título dividido entre North Shore United e Western (1-1 depois da prorrogação, que contava gols e escanteios; empatado também nos escanteios: "it was decided that the trophy would be shared"); dois campeões, sem vice (D-162); jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1953: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1954: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1955: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1956: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1957: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1958: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1959: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1960: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1961: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1962: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1963: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1964: jogos das fases regionais incompletos (só os que a Wikipédia tem)
- 1965: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1966: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1967: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1968: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1969: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1970: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1971: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1972: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1973: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1974: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1975: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1976: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1977: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1978: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1979: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1980: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1981: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1982: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1983: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1984: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1985: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1986: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1987: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1988: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1989: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1990: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1991: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1992: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1993: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1994: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1995: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1996: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1997: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1998: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 1999: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2000: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2001: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2002: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2003: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2004: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2005: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2006: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2007: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2008: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2009: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2010: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2011: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2012: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2013: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2014: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2015: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2016: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2017: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2018: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2019: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2021: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2022: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2023: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2024: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2025: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem
- 2026: todas as fases pelo Ultimate NZ Soccer; a data, o estádio e os autores só nos jogos que a Wikipédia tem

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Christchurch United: 7
- Mount Wellington: 7
- Eastern Suburbs: 6
- North Shore United: 6
- Napier City Rovers: 5
- Central United: 5
- Waterside: 4
- Miramar Rangers: 4
- Petone: 3
- Manurewa: 3
- Western Suburbs: 3
- Western AFC: 3
- Waitakere City: 3
- Wellington Olympic: 3
- Cashmere Technical: 3
- Ponsonby: 2
- Wellington Marist: 2
- Seatoun: 2
- Northern AFC: 2
- Birkenhead United: 2
- Seacliff: 1
- Auckland Harbour Board: 1
- Wellington YMCA: 1
- Sunnyside: 1
- Tramways (Auckland): 1
- Auckland Thistle: 1
- Christchurch Technical: 1
- Eden: 1
- Onehunga: 1
- Stop Out: 1
- Hamilton Technical Old Boys: 1
- Mount Roskill: 1
- Blockhouse Bay: 1
- Nelson United: 1
- Dunedin City: 1
- Gisborne City: 1
- Waikato United: 1
- Dunedin Technical: 1
- East Coast Bays: 1
- Wairarapa United: 1
- Onehunga Sports: 1
- Auckland City: 1
- Fencibles United: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1923 | Seacliff | Wellington YMCA |
| 1924 | Auckland Harbour Board | Seacliff |
| 1925 | Wellington YMCA | Seacliff |
| 1926 | Sunnyside | North Shore United |
| 1927 | Ponsonby | Northern AFC |
| 1928 | Petone | Northern AFC |
| 1929 | Tramways (Auckland) | Seacliff |
| 1930 | Petone | Western AFC |
| 1931 | Manurewa | Nomads United |
| 1932 | Wellington Marist | Millerton All Blacks |
| 1933 | Ponsonby | Millerton All Blacks |
| 1934 | Auckland Thistle | Christchurch Thistle |
| 1935 | Western Suburbs | Western AFC |
| 1936 | Western AFC | Auckland Thistle |
| 1938 | Waterside | Mosgiel |
| 1939 | Waterside | Western AFC |
| 1940 | Waterside | Mosgiel |
| 1945 | Western AFC | Wellington Marist |
| 1946 | Wellington Marist | Christchurch Technical |
| 1947 | Waterside | Christchurch Technical |
| 1948 | Christchurch Technical | Waterside |
| 1949 | Petone | Northern AFC |
| 1950 | Eden | Christchurch Technical |
| 1951 | Eastern Suburbs | Northern AFC |
| 1952 | North Shore United | — |
| 1953 | Eastern Suburbs | Northern AFC |
| 1954 | Onehunga | Western AFC |
| 1955 | Western AFC | Eastern Suburbs |
| 1956 | Stop Out | Shamrock (Christchurch) |
| 1957 | Seatoun | Christchurch Technical |
| 1958 | Seatoun | Christchurch City AFC |
| 1959 | Northern AFC | North Shore United |
| 1960 | North Shore United | Christchurch Technical |
| 1961 | Northern AFC | North Shore United |
| 1962 | Hamilton Technical Old Boys | Northern AFC |
| 1963 | North Shore United | Nomads United |
| 1964 | Mount Roskill | Dunedin Technical |
| 1965 | Eastern Suburbs | St Kilda |
| 1966 | Miramar Rangers | Western AFC |
| 1967 | North Shore United | Christchurch City AFC |
| 1968 | Eastern Suburbs | Christchurch Technical |
| 1969 | Eastern Suburbs | New Brighton |
| 1970 | Blockhouse Bay | Western Suburbs |
| 1971 | Western Suburbs | Wellington City |
| 1972 | Christchurch United | Mount Wellington |
| 1973 | Mount Wellington | North Shore United |
| 1974 | Christchurch United | Wellington United |
| 1975 | Christchurch United | Blockhouse Bay |
| 1976 | Christchurch United | Eastern Suburbs |
| 1977 | Nelson United | Mount Wellington |
| 1978 | Manurewa | Nelson United |
| 1979 | North Shore United | Mount Wellington |
| 1980 | Mount Wellington | Dunedin City |
| 1981 | Dunedin City | Mount Wellington |
| 1982 | Mount Wellington | Miramar Rangers |
| 1983 | Mount Wellington | Gisborne City |
| 1984 | Manurewa | Gisborne City |
| 1985 | Napier City Rovers | North Shore United |
| 1986 | North Shore United | Mount Maunganui |
| 1987 | Gisborne City | Christchurch United |
| 1988 | Waikato United | Christchurch United |
| 1989 | Christchurch United | Rotorua City |
| 1990 | Mount Wellington | Christchurch United |
| 1991 | Christchurch United | Wellington United |
| 1992 | Miramar Rangers | Waikato United |
| 1993 | Napier City Rovers | Christchurch Rangers |
| 1994 | Waitakere City | Wellington Olympic |
| 1995 | Waitakere City | North Shore United |
| 1996 | Waitakere City | Mount Wellington |
| 1997 | Central United | Napier City Rovers |
| 1998 | Central United | Dunedin Technical |
| 1999 | Dunedin Technical | Waitakere City |
| 2000 | Napier City Rovers | Central United |
| 2001 | Mount Wellington | Central United |
| 2002 | Napier City Rovers | Tauranga City |
| 2003 | Mount Wellington | Melville United |
| 2004 | Miramar Rangers | Waitakere City |
| 2005 | Central United | Marist Palmerston North |
| 2006 | Western Suburbs | Eastern Suburbs |
| 2007 | Central United | Western Suburbs |
| 2008 | East Coast Bays | Dunedin Technical |
| 2009 | Wellington Olympic | Three Kings United |
| 2010 | Miramar Rangers | Bay Olympic |
| 2011 | Wairarapa United | Napier City Rovers |
| 2012 | Central United | Lower Hutt City |
| 2013 | Cashmere Technical | Waitakere City |
| 2014 | Cashmere Technical | Central United |
| 2015 | Eastern Suburbs | Napier City Rovers |
| 2016 | Birkenhead United | Waitakere City |
| 2017 | Onehunga Sports | Central United |
| 2018 | Birkenhead United | Western Suburbs |
| 2019 | Napier City Rovers | Melville United |
| 2021 | Cashmere Technical | Miramar Rangers |
| 2022 | Auckland City | Eastern Suburbs |
| 2023 | Christchurch United | Melville United |
| 2024 | Wellington Olympic | Auckland City |
| 2025 | Wellington Olympic | Auckland United |
| 2026 | Fencibles United | Cashmere Technical |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nzl-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 63)

- **wikipedia:1925:491:** ({'especial': 'wo_v'}, '"RSA won by default": W.O. a favor do Palmerston North RSA')
- **wikipedia:1925:571:** ({'especial': 'wo_v'}, '"RSA won by default": W.O. a favor do Palmerston North RSA')
- **wikipedia:1928:384:** ({'especial': 'wo_v'}, '"Thistle withdrawn by N.Z.F.A", "Ponsonby win by default": W.O. a favor do Ponsonby (o Auckland Thistle foi tirado da copa pela federação)')
- **wikipedia:1929:237:** ({'especial': 'wo_m'}, 'W.O. sem o vencedor na página: o Gisborne Thistle jogou as quartas de final')
- **wikipedia:1933:131:** ({'especial': 'anulado', 'nota': ''}, '"Match result void after protest by Swifts": resultado anulado depois do protesto do Swifts (o jogo foi jogado de novo); não conta')
- **wikipedia:1949:148:** ({'grupo': 'Wellington', 'nota': 'jogo repetido (de novo 1-1)'}, 'a RSSSF dá dois empates em 1-1 entre Petone e Waterside na eliminatória de Wellington e o Petone passando nos escanteios (1-0) no segundo; a Wikipédia só tem um dos jogos')
- **wikipedia:1952:75:** ({'fase': 'Quartas de final', 'grupo': ''}, 'a página põe todos os jogos em "Results", sem a fase; o Mangakino (Bay of Plenty) contra o North Shore (Auckland) uma semana antes da final da ilha Norte é o jogo entre as zonas (quartas de final); a página dá o Mangakino como representante da federação da Bay of Plenty')
- **wikipedia:1963:384:** ({'gm': 3, 'nota': ''}, 'a Wikipédia dá 4-1, mas lista só 3 autores do North Shore; o Ultimate NZ Soccer e a RSSSF dão 3-1')
- **unzs:1966:3:1:** ({'mandante': 'Western Suburbs (Wanganui)'}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)")
- **unzs:1966:17:5:** ({'visitante': 'Western Suburbs (Wanganui)'}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)")
- **unzs:1967:38:5:** ({'mandante': 'Western Suburbs (Wanganui)'}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)")
- **unzs:1967:48:1:** ({'mandante': 'Western Suburbs (Wanganui)'}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)")
- **unzs:1967:53:5:** ({'visitante': 'Western Suburbs (Wanganui)'}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)")
- **unzs:1968:36:5:** ({'mandante': 'Western Suburbs (Wanganui)'}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)")
- **unzs:1968:42:1:** ({'visitante': 'Western Suburbs (Wanganui)'}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)")
- **unzs:1968:50:1:** ({'visitante': 'Western Suburbs (Wanganui)'}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)")
- **unzs:1969:13:5:** ({'visitante': "Shamrock (Hawke's Bay)"}, 'o Shamrock de Napier (RSSSF nz69: "Napier Shamrock", na liga de Hawke\'s Bay), não o de Christchurch, que joga em Canterbury no mesmo ano')
- **unzs:2023:21:1:** ({'mandante': 'Central SC (Blenheim)'}, 'o "Central" do Ultimate NZ Soccer é o Central SC da RSSSF (o jogo é no A&P Showgrounds de Blenheim), não o Central United de Auckland')
- **unzs:1979:15:1:** ({'mandante': 'Porirua City'}, 'RSSSF nz79: "Porirua City 1-13 Victoria University" (o Porirua United segue na copa: o Ultimate NZ Soccer trocou os nomes)')
- **unzs:1987:30:1:** ({'gm': None, 'gv': None, 'especial': 'vit_m'}, 'RSSSF nz87: "Massey University bt Red Sox" (o Massey joga a 3ª fase); o Ultimate NZ Soccer dá 1-2')
- **wikipedia:1947:97:** ({'prorrogacao': True}, 'RSSSF nzcuphist: "2-1 *aet"; a Wikipédia: "The only goal of extra time came through Waterside\'s Toby Janes" (NZLC-012)')
- **wikipedia:1962:124:** ({'nota': 'o St Kilda passou nos escanteios'}, 'Wikipédia: "* Won on corners by St. Kilda" (NZLC-018)')
- **wikipedia:1962:360:** ({'nota': 'o Nelson Rangers passou nos escanteios'}, 'Wikipédia: "*Won on corners by Nelson" (NZLC-018)')
- **wikipedia:1976:638:** ({'nota': 'empate; houve jogo repetido'}, 'a semifinal Blockhouse Bay 2-2 Christchurch United foi repetida (0-1) (NZLC-018)')
- **unzs:1976:77:1:** ({'nota': 'jogo repetido'}, 'o jogo repetido da semifinal, depois do 2-2 (NZLC-018)')
- **unzs:2023:45:5:** ({'nota': 'em campo, 2-2 e 8-9 nos pênaltis para o Papakura City, desclassificado depois'}, 'a Wikipédia e a RSSSF dão "w/o" a favor do West Auckland; o Ultimate NZ Soccer, 3-0 (NZLC-003)')
- **unzs:1986:78:1:** None
- **unzs:1987:79:1:** None
- **unzs:1988:80:1:** None
- **wikipedia:2014:676:** ({'mandante': 'FC Nelson'}, 'a Wikipédia dá "Nelson Suburbs", mas a lista de participantes da própria página dá o FC Nelson, e o Ultimate NZ Soccer e a RSSSF dão FC Nelson 0-3 Richmond Athletic (o FC Nelson e o Nelson Suburbs são dois clubes: correção de 23/12/2026)')
- **wikipedia:1965:407:** ({'especial': 'anulado', 'nota': ''}, 'o primeiro jogo (3-2 para o Nelson Suburbs) foi anulado e jogado de novo (4-2), como diz o Ultimate NZ Soccer ("replayed after Nelson won first game 3-2")')
- **rsssf:nz66:554:** ({'mandante': 'Dunedin Technical', 'visitante': 'Otago University'}, '"Technical OB 2-0 University" na eliminatória de Otago é o King Edward Tech. OB (Dunedin Technical) contra o Otago University, como no Ultimate NZ Soccer')
- **rsssf:nz77:90:** ({'mandante': 'Tauranga City'}, 'a RSSSF dá "Takapuna"; o Ultimate NZ Soccer dá Tauranga City 1-5 Rotorua City, na eliminatória do Norte')
- **rsssf:nz79:121:** ({'especial': 'wo_m', 'fase_certa': '2ª fase', 'nota': 'placar em campo 1-3; o Ellerslie foi desclassificado'}, '"Ellerslie disqualified": passou o Cornwall (que joga a 3ª fase no Ultimate NZ Soccer, que não tem este jogo)')
- **rsssf:nz79:136:** ({'especial': 'wo_v', 'fase_certa': '2ª fase', 'nota': 'placar em campo 2-0; o Petone foi desclassificado'}, '"Petone disqualified": passou o Seatoun (3ª fase no Ultimate NZ Soccer, que não tem este jogo)')
- **rsssf:nz79:176:** ({'especial': 'wo_m', 'fase_certa': '3ª fase', 'nota': 'placar em campo 2-3; o Wellington City foi desclassificado'}, '"City disqualified": passou o Porirua United (4ª fase no Ultimate NZ Soccer, que não tem este jogo)')
- **rsssf:nz79:181:** ({'especial': 'wo_v', 'fase_certa': '3ª fase', 'nota': 'placar em campo 4-2 depois da prorrogação; o Halswell United foi desclassificado'}, '"Halswell disqualified": passou o Christchurch Technical (4ª fase no Ultimate NZ Soccer, que não tem este jogo)')
- **wikipedia:1979:63:** None
- **wikipedia:1979:183:** None
- **rsssf:nz79:216:** ({'visitante': 'Manawatu United'}, 'a RSSSF dá "Manurewa"; o Ultimate NZ Soccer dá Wellington Diamond United 4-3 Manawatu United (o Manurewa joga outro jogo na mesma fase)')
- **rsssf:nz82:163:** ({'mandante': 'North Wellington'}, 'o "Northern" da eliminatória Central é o North Wellington do Ultimate NZ Soccer (North Wellington 1-0 Island Bay United)')
- **rsssf:nz82:191:** ({'especial': 'wo_m', 'fase_certa': '4ª fase', 'nota': 'placar em campo 1-1 depois da prorrogação, 7-8 nos pênaltis; resultado invertido pela federação (o Gisborne City usou jogador irregular)'}, '"Result reversed after NZFA upheld Stop Out protests": passou o Stop Out (5ª fase no Ultimate NZ Soccer, que não tem este jogo)')
- **wikipedia:1982:400:** None
- **rsssf:nz83:152:** ({'visitante': 'Woolston'}, 'o "Wellington WMC" da eliminatória do Sul é o Woolston WMC (Ultimate NZ Soccer: New Brighton 2-3 Woolston WMC)')
- **rsssf:nz84:135:** ({'especial': 'wo_m', 'fase_certa': '2ª fase', 'nota': 'placar em campo 1-4; o Dunedin Technical foi desclassificado (jogador irregular)'}, '"Technical disqualified for playing an ineligible player": passou o Green Island (3ª fase no Ultimate NZ Soccer, que não tem este jogo)')
- **rsssf:nz85:142:** ({'especial': 'wo_v', 'fase_certa': '2ª fase', 'nota': 'placar em campo 2-1; o Island Bay United foi desclassificado (jogador irregular)'}, '"Island Bay disqualified for playing an ineligible player": passou o Tawa (3ª fase no Ultimate NZ Soccer, que não tem este jogo)')
- **wikipedia:1991:99:** ({'mandante': 'Roslyn-Wakari'}, 'a Wikipédia dá "Dunedin City"; o Ultimate NZ Soccer dá Roslyn-Wakari 1-0 Halswell United')
- **wikipedia:1991:439:** ({'mandante': 'Roslyn-Wakari'}, 'a Wikipédia dá "Dunedin City"; o Ultimate NZ Soccer dá Roslyn-Wakari 0-2 Green Island')
- **wikipedia:1991:291:** ({'visitante': "St Patrick's Athletic"}, "a Wikipédia dá o St Patrick's College; o Ultimate NZ Soccer, que tem os dois clubes em 1991, dá o St Patrick's Athletic")
- **wikipedia:1995:280:** ({'especial': 'wo_m'}, 'W.O. sem o vencedor na página: o Otahuhu United jogou a 4ª fase')
- **rsssf:nz77:66:** None
- **rsssf:nz80:125:** ({'gm': 2, 'gv': 2, 'prorrogacao': True}, 'a RSSSF dá 7-6, a soma do 2-2 com os pênaltis (5-4, como no Ultimate NZ Soccer)')
- **wikipedia:1988:336:** None
- **rsssf:nz99:558:** None
- **unzs:2014:47:1:** ({'visitante': 'Hamilton Wanderers', 'nome_v': 'Hamilton Wanderers', 'gm': 3, 'gv': 3, 'pen_m': 5, 'pen_v': 4, 'especial': 'wo_v', 'nota': 'o Mangere United ganhou nos pênaltis (3-3, 5-4), mas usou jogador irregular; passou o Hamilton Wanderers'}, 'a nota grudou no nome ("Hamilton Wanderers Mangere won tie 5-4 on pens after 3-3 draw, but fielded ineligible player") e o placar é o dado (0-3*); a RSSSF dá o mesmo (3-3, 5-4, Mangere desclassificado)')
- **rsssf:nz2014:267:** ({'visitante': 'Hamilton Wanderers', 'mandante': 'Mangere United'}, 'o mesmo jogo do Ultimate NZ Soccer')
- **wikipedia:2017:115:** ({'visitante': 'Bohemian Celtic'}, 'a Wikipédia dá o Uni-Mount Bohemian Celtic; o Ultimate NZ Soccer dá Warkworth 2-0 Bohemian Celtic, e o Uni-Mount Bohemian joga a 2ª e a 3ª fase')
- **unzs:2026:80:1:** None
- **unzs:2013:12:1:** ({'especial': 'awd', 'gm': None, 'gv': None, 'nota': 'os dois foram desclassificados (jogadores sem registro): nenhum passou; em campo, 4-1 (derrota para os dois; revisão de 23/12, NZLC-016)'}, 'o Ultimate NZ Soccer marca só a desclassificação do University of Canterbury, mas o FC Twenty 11 também não joga a fase seguinte; a RSSSF: "both sides used unregistered players and were disqualified"')
- **rsssf:nz2023:269:** ({'visitante': 'Uni-Mount Bohemian'}, 'a RSSSF dá "Bohemian Celtic"; o Ultimate NZ Soccer dá Otumoetai 4-2 Uni-Mount Bohemian (o Bohemian Celtic perdeu de 0-9 para o Tauranga City na mesma fase)')
- **rsssf:nz2023:334:** ({'visitante': 'FC Western'}, 'o "Western" da RSSSF é o FC Western (Ultimate NZ Soccer: Petone 3-0 FC Western)')
- **wikipedia:2026:311:** ({'visitante': 'Blenheim Rangers'}, 'o "Rangers" da Wikipédia é o Blenheim Rangers (Ultimate NZ Soccer: Golden Bay 0-5 Blenheim Rangers)')
- **wikipedia:2026:960:** ({'visitante': 'Blenheim Rangers'}, 'o "Rangers" da Wikipédia é o Blenheim Rangers (o mesmo de Golden Bay 0-5 Blenheim Rangers)')

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 5)

- **1949:** Petone 7-1 Wellington Marist (Fase regional, ) 
- **1949:** Petone 1-1 Waterside (Fase regional, ) 
- **1961:** Western AFC 4-1 Christchurch City AFC (Fase regional, ) 
- **1961:** Nomads United 5-2 Shamrock (Christchurch) (Fase regional, ) 
- **1952:** Western AFC 6-2 Roslyn-Wakari (Semifinal, ) 

### Divergências entre fontes já explicadas (`EXPLICACOES`, 8)

- **1923:** final da ilha Norte: Wellington YMCA 2-0 Huntly pela Wikipédia; 4-1 contra o Huntly Thistle pelo Ultimate NZ Soccer (a RSSSF só diz que o YMCA venceu); final da ilha Sul: Seacliff 7-0 Oamaru Rangers pela Wikipédia, "bye" do Seacliff pelo Ultimate NZ Soccer e pela RSSSF ("Seacliff played no matches before the final")
- **1925:** final da ilha Sul: Seacliff 2-0 Nomads pela Wikipédia; 2-1 pelo Ultimate NZ Soccer
- **1930:** final da ilha Sul: Western 2-0 Port Chalmers pela Wikipédia; 2-1 pelo Ultimate NZ Soccer
- **1931:** final da ilha Norte: Tramurewa 2-0 Petone pela Wikipédia; 2-1 pelo Ultimate NZ Soccer
- **1934:** final da ilha Sul: Christchurch Thistle 3-0 Dobson pela Wikipédia; 1-0 contra o Northern pelo Ultimate NZ Soccer (a RSSSF dá o Northern como representante de Otago, sem o jogo)
- **1935:** final da ilha Sul: 0-0 e, no jogo repetido, Western 2-1 Millerton All Blacks pela Wikipédia; 8-1 no jogo repetido pelo Ultimate NZ Soccer
- **1936:** final da ilha Sul: Western 2-1 Millerton All Blacks pela Wikipédia; W.O. do Maori Hill (2-0) pelo Ultimate NZ Soccer (a RSSSF dá o Maori Hill como representante de Otago, sem o jogo)
- **1964:** final da ilha Sul: Dunedin Technical 4-1 Nelson Rangers pela Wikipédia; o Ultimate NZ Soccer põe o Christchurch Technical, mas a final dele mesmo e a RSSSF dão o Dunedin Technical ("Tech Old Boys (Dunedin)") como finalista

### Identidade dos clubes

Regras em `coleta/nzl-copa/clubes_copa.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Chatham Cup (nzl-copa): cada grafia das fontes (Wikipédia, RSSSF, Ultimate NZ Soccer) vira um
clube, com cidade e região (a província da federação).

Critério (o mesmo da nzl-1, coleta/nzl-1/clubes_nzl.py): o mesmo clube com outro nome é um clube só; fusão ou clube novo é
outro clube; na dúvida, clubes separados. Os clubes que estão na nzl-1 ficam com o nome de lá. O artigo para onde a
Wikipédia liga o nome NÃO decide a identidade: muitas vezes é o clube que nasceu de uma fusão anos depois ("Tramways" ->
Manurewa AFC, "Ponsonby" -> Mount Albert-Ponsonby, "Swifts" -> Waterside Karori, "Hospital" -> Western Suburbs FC); fica
só como pista, em nomes_fonte.

Decisões (1923-1964):
- trocas de nome (um clube): King Edward TCOB = Dunedin Technical; Christchurch Technical Old Boys = Technical Old Boys
  (de Christchurch) = Christchurch Technical; Remuera Thistle (1930, 1934, 1936) = Auckland Thistle; Institute Old Boys =
  Wellington Institute; Metro College = Metro FC; Petone Settlers = Petone; Rotowaro Tigers = Rotowaro; Wanganui New
  Settlers = Wanganui Settlers; Wanganui Athletic = Whanganui Athletic; Brigadiers = Invercargill Boys Brigade Old Boys
  = Invercargill Brigadiers; Navy = Royal Navy (Auckland); Pukemiro Junction Athletic = Pukemiro Junction;
- separados: Tramways e Manurewa (o Tramurewa, a fusão dos dois, 1931-1932, é o Manurewa: D-164 B, 23/12/2026); Ponsonby e
  Mt Albert-Ponsonby (fusão de 1970); Swifts (= Karori Swifts) e Waterside Karori (a fusão de 1988); Courier Rangers (Auckland, Northern League) e
  Christchurch Rangers (Southern League: jogam a mesma copa nos mesmos anos; pela regra da nzl-1, corrigida em 22/12/2026); Brooklyn e Institute Old Boys;
  Pukemiro e Pukemiro Junction; Millerton All Blacks e Millerton Thistle; Oamaru e Oamaru Rangers; Cobden e
  Cobden-Greymouth; Belmont e North Shore United; Waterside (Wellington) e o Waterside de Christchurch (que é o Woolston: "FORMED 1944 as Waterside ... Name changed to
  Woolston Working Men's Club in 1969", Ultimate NZ Soccer, DBSouthern/id77, com os jogos de 1965-1968; juntado em
  23/12/2026, por ordem do Guilherme); Huntly e Huntly Thistle
  (jogam um contra o outro em 1928; o finalista da ilha Norte de 1923 é o Huntly pela Wikipédia, que cita os jornais, e
  o Huntly Thistle pelo Ultimate NZ Soccer);
- o Christchurch City dos anos 1950-1960 é "Christchurch City AFC" (o "Christchurch City" da nzl-1 é a fusão de 2000);
- nomes genéricos com a cidade: "Northern" é o Northern AFC de Dunedin ("Northern (Wellington)" é outro); "Technical Old
  Boys" é o de Christchurch, salvo o de Hamilton (campeão de 1962: "Hamilton Technical Old Boys") e os de Wellington e
  Wanganui; "Rovers" (1961) é o de Invercargill; "Rangers (Auckland)", "Celtic (Auckland)", "Corinthians (Auckland)";
- homônimos de clubes de outros países ganham a cidade: "Scottish Wanderers (Wellington)" e "Tramways (Auckland)"
  (há os do Brasil), "Shamrock (Christchurch)" (há o de Trinidad e Tobago);
- partes 2 e 3 (1965 em diante): a base é o Ultimate NZ Soccer; o nome que nenhuma regra resolve vira um clube automático
  (limpo: sem a nota grudada, sem o erro de digitação, abreviações por extenso, "Mt." -> "Mount"; clubes_copa.AUTO), sem
  cidade nem região; os da nzl-1 com o nome de lá (_nzl.clube); o link da Wikipédia só junta o nome curto com o artigo
  ("[[Central United|Central]]"); "Johnsonville" da RSSSF = North Wellington; "Old Boys" = Invercargill Old Boys;
  "Celtic" dos anos 1960 = Celtic (Christchurch); homônimos de outros países com a região ("Malvern (Canterbury)",
  "Northern United (Northland)", "Western United (Auckland)");
- correções de 23/12/2026 (ordem do Guilherme): FC Nelson (fusão de 2011) e Nelson Suburbs são dois clubes (jogam entre
  si; o jogo de 2014 com o FC Nelson está como "Nelson Suburbs" na Wikipédia, erro dela); Christchurch City de 2000-2001
  = o da nzl-1 (fusão), não o Christchurch City AFC; Queenstown = Queenstown Rovers; o Red Sox de 1998-2004 = Red Sox
  Riverside (fusão de 1998; o Red Sox Manawatu é de 2005); Woolston WMC (2002-2006) = Woolston, pela regra da nzl-1;
- times B e reservas são clubes separados (Wellington YMCA B, Nomads B, Hamilton AFC B, Christchurch Technical B);
- decisões do Guilherme de 23/12/2026 (parecer da revisão, pela recomendação):
  - D-161: o Diamond (1893; Diamond até 1967, Wellington Diamond United em 1968) é o Wellington United da nzl-1, também nos
    anos 1920; o Wellington United de 1964-1967 (ex-Zealandia), que jogava ao mesmo tempo, fica à parte, como
    "Wellington United (1964-1967)";
  - D-163: o Hospital (Mental Hospital AFC, campeão de 1935) é o Western Suburbs (troca de nome em 1956);
  - D-164 B: o Tramurewa é o Manurewa (troca de nome em 1959); o Tramways fica à parte;
  - D-160: o New Plymouth Old Boys (1940) é o New Plymouth Rangers (o nome desde a fusão com o New Plymouth United no fim
    de 1992), com o nome da nzl-1; o AFC Waikato (1986-1987) é o Waikato United (revisão de 23/12, NZL2-007);
  - D-165: o FC Nelson (fusão de 2011) continua o Nelson United, com o nome da nzl-1 ("Nelson United"), como o Woolston e o
    Wellington United;
- homônimos de outra região, com a região no nome (revisão de 23/12, NZLC-002): "Western Suburbs (Wanganui)" (1966-1968, o
  Ultimate NZ Soccer escreve o de Wellington com "(Well.)"), "Shamrock (Hawke's Bay)" (1965 e 1969), "Eastern Suburbs
  (Whangarei)" ("(Wi)", 1999), "Western (Taranaki)" (2008-2009) e "Central SC (Blenheim)" (o "Central SC" da RSSSF e o
  "Central (Blenheim)" do Ultimate NZ Soccer: o mesmo clube, que recebe o Nelson Suburbs no A&P Showgrounds de Blenheim em
  2023).

Uso: clube(nome, ano, alvo=None) -> nome de exibição (ou None). alvo = artigo do link da Wikipédia (desfaz "Northern").
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1920s, 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Completa: 98 edições, de 1923 a 2026 (sem 1937, 1941-1944 e 2020), em três partes.
- 1923-1964: as eliminatórias regionais quase todas faltam (só as que a Wikipédia traz); finais das ilhas com placar diferente entre a Wikipédia e o Ultimate NZ Soccer em 8 anos (vale a Wikipédia, que cita os jornais).
- 1965-2026: todas as fases pelo Ultimate NZ Soccer, conferido com a RSSSF e a Wikipédia; 52 placares divergentes (regra: duas fontes; sem isso a RSSSF; sem ela a Wikipédia; e o vencedor que joga a fase seguinte); data, estádio e autores só nos jogos que a Wikipédia tem (quase nunca antes de 2009).
- 1952 sem campeão (taça dividida, D-31). 435 clubes sem cidade nem região (os automáticos, que só jogam a copa). Clubes que a Wikipédia liga a um clube atual (fusão ou troca de nome) ficaram separados quando não há prova.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/nzl-copa.md`):

- RC5-141 (media) B clube (identidade) — 1971: RSSSF nz71 (linha 222 do texto): 'Seatoun 3-2 Waterside' (o vencedor do Waterside 6-2 Adriatic da linha 218); a Wikipédia en (1971 Chatham Cup) liga 'Waterside' ao artigo do Waterside Karori (pela regra da coleta, o link
- NZLC-001 (alta) E clubes (dois clubes juntados) — 1965; 1966; 1967: RSSSF nz65 (Round 2: "Wellington Diamond 3-2 Seatoun" e "Johnson Villa 4-1 Wellington United"; o Diamond vai à semifinal), nz66 ("Waterside 3-2 Wellington Diamond"; "Wellington United 4-1 Wainuiomata"; "Seatoun 5-1 Welli
- NZLC-002 (media) E clubes (homônimos de outras regiões juntados) — 1966-1968; 1969; 1999; 2008; 2009; 2019; 2023; 2025: Ultimate NZ Soccer distingue "Western Suburbs (Well.)" (1966-1968), "Eastern Suburbs (Wi)" x "(Ak)" (1999), "Western (Taranaki)" (2008-2009), "Central (Blenheim)" (2025); RSSSF: nz66 seção Wanganui ("Western Suburbs 3-2 
- NZLC-003 (media) C jogos (W.O. gravado como vitória 2-0) — 1965-2023 (16 edições): RSSSF nz65 ... nz2023 (lista com a linha de cada um em revisao/NZLC/wo_como_placar.txt); RSSSF nz05: "Roslyn Wakari wbd Queenstown recorded as a 2-0 win" (o 2-0 é o registro do W.O.); Wikipédia "2023 Chatham Cup": score 
- NZLC-004 (media) C jogos (W.O. invertido) — 1978: RSSSF nz78: "Mt Wellington 1-0 Courier Rangers [replay after Courier Rangers played an ineligible player in a game they won 1-0]"; Ultimate NZ Soccer 1978: "Mt. Wellington | result of replay after Courier fielded ineligi
- NZLC-005 (media) C jogos (vencedor que não bate com a fase seguinte) — 1979; 1987; 1989; 2000; 1964; 1972; 1999: RSSSF nz79: "Porirua City 1-13 Victoria University"; RSSSF nz87: "Massey University bt Red Sox" (o UNZS dá 1-2) | SUGESTÃO: 1979-0012 mandante "Porirua City" (clube à parte); 1987-0056 vitória do Massey sem placar conhec
- NZLC-006 (media) E clubes (nome automático duplicado: nota grudada ou grafia) — 1998; 2004; 2005; 2014; 2022: Ultimate NZ Soccer 2005 ("Western Suburbs | 0-2 | Petone | Wests won 3-0 but fielded an ineligible player"), 2022 ("Marist Palmerston North | 0-3* | Island Bay United | Marist won 4-3 but fielded ineligible player"); RSS
- NZLC-007 (alta) C fases (jogo regional na Final) — 1929: Wikipédia "1929 Chatham Cup": o jogo é o 1º football box de "Results / Auckland Qualifiers" (logo depois do título "The 1929 final"); seção "Electric Soccer": "The first round fixture between Auckland Thistle and YMCA (A
- NZLC-008 (alta) A títulos (título dividido) — 1952: Todas as fontes dão o título dividido, não uma edição sem campeão: Wikipédia en "Chatham Cup" ("North Shore United and Western (title shared)"), fr ("titre partagé"), de (1952 nos títulos do North Shore, com nota), RSSSF
- NZLC-009 (media) E clubes (troca de nome) — 1923-1940 (campeão 1935): Wikipédia en "Western Suburbs FC": "founded 1906, as Mental Hospital AFC"; "established in 1906 as Mental Hospital AFC ... winning the Chatham Cup in 1935 ... In 1956 the name of the club changed to Western Suburbs"; a l
- NZLC-010 (media) E clubes (fusão que assume a história) — 1929; 1931; 1932: Wikipédia en "Manurewa AFC": "formed by the merger of Tramways (1929 Chatham Cup winner) and another club named Manurewa. The merged entity initially used the portmanteau name of Tramurewa, during which time the club won
- NZLC-011 (media) E clubes (fusão que assume a história) — 1968-2026 (campeão 1977): Wikipédia en "FC Nelson": "founded in 2011 through the amalgamation of Nelson United (founded 1968), Nelson Metro, Nelson City and Tahuna Juniors ... They were winners of the 1977 Chatham Cup"; a lista de vencedores da W
- NZLC-012 (baixa) C finais (prorrogação) — 1947: RSSSF nzcuphist: "1947 Waterside (Wellington) 2-1 Tech Old Boys (Christchurch) *aet"; Wikipédia fr "2-1 a.p."; "1947 Chatham Cup": "The only goal of extra time came through Waterside's Toby Janes" | SUGESTÃO: observação 
- NZLC-013 (media) C datas (ano errado) — 2023: Wikipédia "2023 Chatham Cup" traz "29 July 2022" (erro da página: a 5ª fase é de 08-09/07/2023 e as semifinais de 19/08/2023) | SUGESTÃO: 2023-07-29; mexer em: coleta/nzl-copa/wikipedia_cc.py (_data: data fora do ano da 
- NZLC-014 (baixa) C datas (finais e jogos sem a data que a fonte tem) — 1992; 1997; 2015; 2022; 2023; 2024: Wikipédia 2022 ({{Start date|2022|9|11}}), 2023 ({{Start date|2023|9|10}}), "2024 Chatham Cup final" ({{Start date|2024|9|7}}), 1992 ("27 Sept. 1992"); RSSSF nz2015: final "[Sep 20]"; nz2022 "Final [Sep 11]" | SUGESTÃO: 
- NZLC-015 (baixa) D autores (cartão lido como gol) — 2023 (e 1986, 2007): Wikipédia "2023 Chatham Cup": goals1 com "*di Palma {{yel|22}}" (só cartão) e "*M. Hearn {{goal|74}}, {{yel|90}}"; RSSSF nz86 1st leg "North Shore United 0-1 Mt Maunganui [Ferris 22]" | SUGESTÃO: no box com {{goal}}, só 
- NZLC-016 (baixa) C jogos (decidido fora de campo sem "awd") — 2005; 2008; 2013; 2015; 2019; 2021; 2022 (e as desclassificações): Plano de coleta, "Jogos especiais / Decidido fora de campo": "resultado_especial awd. Os gols são o placar oficial; ficam vazios na derrota para os dois"; RSSSF nz2013 "both sides used unregistered players and were disqu
- NZLC-017 (baixa) C jogos (grupo herdado nas fases nacionais) — 1971; 1979-2007: RSSSF nz79, nz86, nz71: os títulos regionais param antes das fases nacionais | SUGESTÃO: grupo vazio fora das eliminatórias regionais (ou só quando o UNZS também dá a região); mexer em: coleta/nzl-copa/ler_moderno.py (re
- NZLC-018 (baixa) C jogos (empate sem quem passou) — 1962; 1976: Wikipédia "1962 Chatham Cup": "* Won on corners by St. Kilda" e "*Won on corners by Nelson" (nota em linha à parte do box) | SUGESTÃO: observações "o St Kilda passou nos escanteios", "o Nelson Rangers passou nos escantei

## 10. Arquivos e comandos

Código em `coleta/nzl-copa/`:

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da Nova Zelândia com a Chatham Cup para data/coleta/nzl-copa/rsssf/: a lista de finais |
| `baixar_unzs.py` | Baixa as páginas da Chatham Cup do Ultimate New Zealand Soccer (ultimatenzsoccer.com, de Jeremy Ruane) para |
| `baixar_wikipedia.py` | Baixa o wikitexto das páginas da Wikipédia em inglês da Chatham Cup para data/coleta/nzl-copa/wikipedia/: a página geral |
| `clubes_copa.py` | Identidade dos clubes da Chatham Cup (nzl-copa): cada grafia das fontes (Wikipédia, RSSSF, Ultimate NZ Soccer) vira um |
| `conferir.py` | Confere a final e as semifinais (as finais das ilhas, até 1969) de cada edição com as outras fontes: |
| `edicoes.py` | Edições da Chatham Cup (nzl-copa), a copa nacional da Nova Zelândia, de 1923 a 2026. Escopo aprovado pelo Guilherme em |
| `explicacoes.py` | Correções e decisões da coleta da Chatham Cup (nzl-copa), sempre com o motivo. |
| `importar.py` | Junta as fontes da Chatham Cup e grava o pacote em data/coleta/nzl-copa/pacote/ e o relatório em docs/coleta/nzl-copa.md. |
| `ler.py` | Jogos de cada edição da Chatham Cup, das fontes juntas. |
| `ler_moderno.py` | Jogos da Chatham Cup de 1965 em diante (partes 2 e 3): as três fontes juntas. |
| `unzs.py` | Leitor das páginas do Ultimate New Zealand Soccer (data/coleta/nzl-copa/unzs/, baixadas por baixar_unzs.py). |
| `wikipedia_cc.py` | Jogos das páginas da Wikipédia em inglês da Chatham Cup (data/coleta/nzl-copa/wikipedia/<ano>.wiki), um por |

- Fontes baixadas: `data/coleta/nzl-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/nzl-copa/pacote/`; relatório: `docs/coleta/nzl-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nzl-copa/baixar_rsssf.py
python coleta/nzl-copa/baixar_unzs.py
python coleta/nzl-copa/baixar_wikipedia.py
python coleta/nzl-copa/importar.py
python coleta/nzl-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py nzl-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

